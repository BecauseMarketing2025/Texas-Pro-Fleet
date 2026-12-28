/* =====================================================================
   backend/leadSubmit.web.js  ·  Texas Pro Fleet · form submissions (schedule a call, fleet forecast)
   ---------------------------------------------------------------------
   Public method: submitLead(msg)   (Permissions.Anyone)
   Called by the Home, site-page and Industries page code when a visitor sends a form.
   Order: allowed form name → size-capped, trimmed fields → honeypot / human check → rate limits → insert into Leads.
   The insert runs with backend permissions, so the Leads collection can be locked to
   "Admin only" for insert (visitors can then ONLY reach it through this checked method).
   Returns { ok } or { ok:false, error } where error is 'human' (wrong answer, try again), 'rate' or 'invalid'.
   Rate limits: 5 per email per hour, 120 per hour site-wide.
   ===================================================================== */
import { Permissions, webMethod } from 'wix-web-module';
import wixData from 'wix-data';
import { checkHuman } from 'backend/humanCheck';

const LEADS = 'Leads';
const OPTS = { suppressAuth: true };
const FORMS = ['strategy_call', 'equity_forecast'];
const PER_EMAIL_HOUR = 5;
const PER_SITE_HOUR = 120;
const EMAIL = /^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,}$/;

const txt = (/** @type {any} */ s, /** @type {number} */ n) => String(s == null ? '' : s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, n);

async function run(/** @type {any} */ msg) {
  msg = msg && typeof msg === 'object' ? msg : {};
  const d = msg.data && typeof msg.data === 'object' ? msg.data : {};
  const form = txt(msg.form, 40);
  if (!FORMS.includes(form)) return { ok: false, error: 'invalid' };

  const human = checkHuman(msg.hc);
  if (human === 'bot') return { ok: true };                       // honeypot: pretend success, save nothing
  if (human !== 'ok') return { ok: false, error: 'human' };

  const email = txt(d.email, 254).toLowerCase();
  const name = txt(d.name, 100), phone = txt(d.phone, 40);
  if (!name || !phone || !EMAIL.test(email)) return { ok: false, error: 'invalid' };

  const since = new Date(Date.now() - 3600000);
  const mine = await wixData.query(LEADS).eq('email', email).ge('submittedAt', since).count(OPTS);
  if (mine >= PER_EMAIL_HOUR) return { ok: false, error: 'rate' };
  const site = await wixData.query(LEADS).ge('submittedAt', since).count(OPTS);
  if (site >= PER_SITE_HOUR) return { ok: false, error: 'rate' };

  let utm = '{}';
  try { utm = JSON.stringify(msg.utm && typeof msg.utm === 'object' ? msg.utm : {}).slice(0, 500); } catch (e) { /* ignore */ }
  await wixData.insert(LEADS, {
    form, name, company: txt(d.company, 120), phone, email,
    vehicleCount: txt(d.vehicle_count, 40), timing: txt(d.timing, 60), changing: txt(d.changing, 1200),
    preference: txt(d.preference, 40), vehicle: txt(d.vehicle, 120), mileage: txt(d.mileage, 20),
    annualMiles: txt(d.annual_miles, 20), payoff: txt(d.payoff, 20),
    page: txt(msg.page, 80) || 'home', utm, submittedAt: new Date()
  }, OPTS);
  return { ok: true };
}

export const submitLead = webMethod(Permissions.Anyone, async (/** @type {any} */ msg) => {
  try { return await run(msg); }
  catch (e) { console.error('submitLead failed', e); return { ok: false, error: 'server' }; }
});
