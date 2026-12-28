/* Human check (generated into every embed that has a form). Questions only; answers are checked on the server. */
(() => {
  const QS = [{"id": "q1", "q": "Texas ____ Fleet"}, {"id": "q2", "q": "Texas Pro ____"}, {"id": "q3", "q": "____ Pro Fleet"}, {"id": "q4", "q": "What is 3 + 4? (type the number)"}, {"id": "q5", "q": "What is 6 + 5? (type the number)"}, {"id": "q6", "q": "What is 2 × 8? (type the number)"}, {"id": "q7", "q": "What color is a school bus?"}, {"id": "q8", "q": "How many wheels does a car usually have?"}, {"id": "q9", "q": "The opposite of buy is ____"}, {"id": "q10", "q": "Which is a vehicle: truck, banana or pillow?"}, {"id": "q11", "q": "Type the first letter of the alphabet"}, {"id": "q12", "q": "What is 10 - 4? (type the number)"}];
  const t0 = Date.now();
  const forms = [];
  const pick = prev => { let q; do { q = QS[Math.floor(Math.random() * QS.length)]; } while (QS.length > 1 && prev && q.id === prev); return q; };
  const norm = s => String(s || '').trim();
  function mount(form, where, n) {
    const f = document.createElement('div'); f.className = 'f f--full hc';
    const lid = 'hc-' + n;
    f.innerHTML = '<label for="' + lid + '">Human check <em class="hc-q"></em></label><input id="' + lid + '" name="hc_answer" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="40"><span class="err"></span>'
      + '<div aria-hidden="true" style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden"><label>Website <input type="text" name="hc_hp" tabindex="-1" autocomplete="off"></label></div>';
    if (where.parentNode) where.parentNode.insertBefore(f, where); else form.appendChild(f);
    const rec = { form, box: f, input: f.querySelector('input[name=hc_answer]'), hp: f.querySelector('input[name=hc_hp]'), qEl: f.querySelector('.hc-q'), err: f.querySelector('.err'), q: null };
    rec.refresh = () => { rec.q = pick(rec.q && rec.q.id); rec.qEl.textContent = '(' + rec.q.q + ')'; rec.input.value = ''; };
    rec.refresh(); forms.push(rec);
  }
  function init() {
    let n = 0;
    document.querySelectorAll('[data-form] form').forEach(form => {
      const foot = form.querySelector('.form__foot');
      mount(form, foot || form.querySelector('[type=submit]') || form, ++n);
    });
    const ix = document.getElementById('ix-form');
    if (ix) { const s3 = ix.querySelector('[data-step="3"]'); if (s3) mount(ix, s3.querySelector('p.small') || s3.lastChild, ++n); }
  }
  const find = form => forms.find(r => r.form === form);
  window.__hc = form => { const r = find(form); return r ? { id: r.q.id, a: norm(r.input.value), t: Date.now() - t0, hp: norm(r.hp.value) } : null; };
  // block submit until the answer box is filled in (only when it is on screen)
  document.addEventListener('submit', e => {
    const r = find(e.target); if (!r || !r.box.offsetParent) return;
    if (!norm(r.input.value)) { e.preventDefault(); e.stopImmediatePropagation(); r.box.classList.add('is-bad'); r.err.textContent = 'Please answer the human check.'; r.input.focus(); }
    else { r.box.classList.remove('is-bad'); r.err.textContent = ''; }
  }, true);
  // server said the answer was wrong: new question, clear message
  addEventListener('message', e => {
    const m = e.data || {};
    if ((m.type === 'lp-lead-ack' || m.type === 'lp-intake-ack') && m.ok === false && (m.error === 'human' || /human check/i.test(String(m.error || '')))) {
      const id = String(m.id || ''); const r = forms.find(x => id.startsWith('intake') ? x.form.id === 'ix-form' : id && x.form.closest('[data-form]') && id.startsWith(x.form.closest('[data-form]').dataset.form)) || forms[0];
      if (!r) return; r.refresh(); r.box.classList.add('is-bad'); r.err.textContent = 'That answer didn’t match. Try the new question.';
      const fail = r.form.querySelector('.fail'); if (fail) fail.textContent = 'The human check answer didn’t match. Please try the new question.';
      r.input.focus();
    }
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
