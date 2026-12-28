"""How it works: a presenter-style walkthrough of the Fleet Evaluation & Strategy Report program.
Luke can click through it on a call; the six steps double as the storyboard for the explainer video.
Pure HTML/CSS/JS (no scroll dependence: embeds are full-height iframes, so the walkthrough is click/keyboard driven)."""

STEPS = [
 dict(k='Step 1', t='Tell us about one vehicle', s='About two minutes. Estimates are fine.',
      p='Start with your largest or most urgent vehicle: the year, make and model, current mileage, miles per year and a rough payoff. No VIN lookup, no paperwork, and no minimum fleet size.',
      b=['Estimates are fine', 'One vehicle or a whole fleet', 'No obligation'],
      v='''<div class="hv hv-form"><div class="hv__bar"><b>Request your fleet forecast</b><em>Example</em></div>
        <div class="hv__f"><small>Vehicle</small><span class="ty" style="--n:22">2022 GMC Sierra 1500</span></div>
        <div class="hv__r"><div class="hv__f"><small>Mileage</small><span class="ty" style="--n:6;--d:1s">45,000</span></div><div class="hv__f"><small>Miles / year</small><span class="ty" style="--n:5;--d:1.5s">25,000</span></div><div class="hv__f"><small>Payoff</small><span class="ty" style="--n:7;--d:2s">$38,000</span></div></div>
        <div class="hv__btn">Request my fleet forecast</div></div>'''),
 dict(k='Step 2', t='We build your Fleet Forecast', s='A 2&ndash;3 page snapshot, free.',
      p='We estimate what each vehicle is worth against what is owed, how the miles are building up and where warranty coverage ends. The Fleet Forecast is complimentary.',
      b=['Estimated equity', 'Mileage and warranty exposure', 'Early replacement opportunities'],
      v='''<div class="hv hv-snap"><div class="hv__bar"><b>Fleet snapshot</b><em>Hypothetical example</em></div>
        <div class="hv__k"><span><small>Vehicles</small><b>12</b></span><span><small>Est. value</small><b>$720K</b></span><span><small>Balances</small><b>$605K</b></span><span><small>Net equity</small><b class="up">+$115K</b></span></div>
        <div class="hv__bars"><i style="--w:86%"></i><i style="--w:64%"></i><i style="--w:48%"></i><i style="--w:72%"></i></div>
        <p class="hv__fine">Figures are illustrative, not valuations or guaranteed forecasts.</p></div>'''),
 dict(k='Step 3', t='We walk you through it by phone', s='Three prioritized next steps.',
      p='A short call, not a sales pitch. We explain what the numbers mean for your business and agree on the three things worth doing first.',
      b=['Plain-English walkthrough', 'Three prioritized next steps', 'Your questions answered'],
      v='''<div class="hv hv-call"><div class="hv__bar"><b>Strategy call</b><em>By phone</em></div>
        <div class="hv__ph"><i></i><div><b>713.715.4653</b><small>A short call about your next vehicle decision</small></div></div>
        <ol class="hv__n"><li><b>1</b>Replace the 2022 Sierra while equity is positive</li><li><b>2</b>Monitor the F-150 as warranty ends</li><li><b>3</b>Add one van for the new route</li></ol></div>'''),
 dict(k='Step 4', t='Go deeper with the full report', s='Fleet Evaluation & Strategy Report.',
      p='When you want every vehicle planned, add the rest of your fleet. The full report covers each vehicle in depth and looks 12, 24 and 36 months ahead.',
      b=['Vehicle-by-vehicle equity', '12, 24 and 36-month forecasts', 'True cost per mile and warranty exposure'],
      v='''<div class="hv hv-tbl"><div class="hv__bar"><b>Vehicles</b><em>Hypothetical example</em></div>
        <div class="hv__t"><span>Vehicle</span><span>Equity</span><span>12 mo</span></div>
        <div class="hv__t"><span>2024 Chevrolet Silverado</span><b class="up">+$6,000</b><i>+$2,500</i></div>
        <div class="hv__t"><span>2023 Ford F-150</span><b class="dn">&minus;$5,000</b><i>&minus;$7,100</i></div>
        <div class="hv__t"><span>2022 GMC Sierra</span><b class="up">+$8,000</b><i>+$4,200</i></div>
        <div class="hv__t"><span>2025 Chevrolet Tahoe</span><b class="dn">&minus;$3,000</b><i>&minus;$4,800</i></div></div>'''),
 dict(k='Step 5', t='Every vehicle gets a clear call', s='Keep, Monitor, Replace or Add.',
      p='Each vehicle is ranked so you know where to spend and where to wait. The plan puts replacements in the right order, before equity turns against you.',
      b=['Priorities, not guesses', 'Capital planned over 36 months', 'A 36-month action calendar'],
      v='''<div class="hv hv-calls"><div class="hv__bar"><b>Your fleet at a glance</b><em>Hypothetical example</em></div>
        <div class="hv__c"><div class="c c--k"><b>7</b><span>Keep</span></div><div class="c c--m"><b>3</b><span>Monitor</span></div><div class="c c--r"><b>2</b><span>Replace</span></div><div class="c c--a"><b>2</b><span>Add</span></div></div>
        <div class="hv__cal"><i style="--l:4%;--w:22%"></i><i style="--l:30%;--w:30%"></i><i style="--l:64%;--w:28%"></i></div><p class="hv__fine">36-month replacement calendar</p></div>'''),
 dict(k='Step 6', t='Act on the plan, with a team behind you', s='Lease or buy at fleet pricing.',
      p='When a vehicle is due, we source it through nine company-owned dealerships and a nationwide dealer network, and structure the lease or purchase around how you use it. Your report stays private, behind a PIN or in your My Fleet portal.',
      b=['Any make or model', 'Lease vs. buy, side by side', 'Private link with a PIN, or My Fleet'],
      v='''<div class="hv hv-act"><div class="hv__bar"><b>My Fleet</b><em>Private to you</em></div>
        <div class="hv__row"><span class="dot"></span><div><b>Sierra 1500 Denali</b><small>Replacement quote ready</small></div><em>Replace</em></div>
        <div class="hv__row"><span class="dot dot--m"></span><div><b>F-150 XLT</b><small>Warranty ends in 4 months</small></div><em class="m">Monitor</em></div>
        <div class="hv__row"><span class="dot dot--k"></span><div><b>Silverado 2500</b><small>On plan</small></div><em class="k">Keep</em></div>
        <div class="hv__btn">Open the full report</div></div>'''),
]

CSS = r'''
.hw{padding:clamp(56px,9vh,110px) 0}
.hw__top{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:20px;margin-bottom:clamp(26px,4vw,48px)}
.hw__stage{display:grid;grid-template-columns:minmax(220px,3fr) minmax(0,9fr);gap:clamp(18px,3vw,44px);align-items:start}
.hw__nav{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.hw__nav button{width:100%;display:flex;align-items:center;gap:14px;text-align:left;padding:14px 16px;border-radius:16px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);color:#C9D2D9;font:inherit;font-size:.95rem;line-height:1.25;cursor:pointer;transition:background .25s,border-color .25s,color .25s,transform .25s}
.hw__nav button:hover{background:rgba(255,255,255,.09);color:#fff}
.hw__nav button b{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-size:.82rem;background:rgba(255,255,255,.1);color:#fff;transition:background .25s,color .25s}
.hw__nav button[aria-current=step]{background:#fff;color:var(--navy);border-color:#fff;transform:translateX(4px)}
.hw__nav button[aria-current=step] b{background:var(--amber);color:#0E1B25}
.hw__nav button:focus-visible,.hw__ctl button:focus-visible{outline:2px solid var(--amber-2);outline-offset:3px}
.hw__panel{background:#fff;color:var(--navy);border-radius:26px;padding:clamp(22px,3vw,44px);box-shadow:0 50px 90px -50px rgba(0,0,0,.6);min-height:430px;position:relative;overflow:hidden}
.hw__s{display:none;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:clamp(20px,3.4vw,52px);align-items:center}
.hw__s.is-on{display:grid}
.hw__s .k{color:var(--amber-deep)}
.hw__s h3{font-family:var(--wide);font-weight:500;font-size:clamp(1.55rem,2.6vw,2.3rem);line-height:1.05;letter-spacing:-.03em;font-variation-settings:"wdth" 108;margin:12px 0 6px}
.hw__s .sub{color:var(--amber-deep);font-weight:600;font-size:1rem;margin:0 0 14px}
.hw__s p.t{color:#3E4A55;line-height:1.6;font-size:1.02rem;margin:0 0 18px;max-width:52ch}
.hw__s ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.hw__s li{display:flex;gap:10px;align-items:center;font-weight:500;font-size:.98rem}
.hw__s li::before{content:"";flex:none;width:9px;height:9px;transform:rotate(45deg);background:var(--amber)}
.hw__s.is-on .hw__txt>*{animation:hwIn .6s var(--ease) both}
.hw__s.is-on .hw__txt>*:nth-child(2){animation-delay:.06s}.hw__s.is-on .hw__txt>*:nth-child(3){animation-delay:.12s}.hw__s.is-on .hw__txt>*:nth-child(4){animation-delay:.18s}.hw__s.is-on .hw__txt>*:nth-child(5){animation-delay:.24s}
@keyframes hwIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes hwPop{from{opacity:0;transform:translateY(18px) scale(.97)}to{opacity:1;transform:none}}
.hw__s.is-on .hv{animation:hwPop .7s var(--ease) both}
.hw__ctl{display:flex;align-items:center;gap:14px;margin-top:clamp(18px,2.4vw,28px);flex-wrap:wrap}
.hw__ctl button{min-height:48px;padding:0 22px;border-radius:999px;border:1px solid rgba(255,255,255,.25);background:transparent;color:#fff;font:inherit;font-weight:600;cursor:pointer;transition:background .25s,color .25s}
.hw__ctl button:hover{background:#fff;color:var(--navy)}
.hw__ctl .hw__next{background:var(--amber);border-color:var(--amber);color:#0E1B25}.hw__ctl .hw__next:hover{background:var(--amber-2);color:#0E1B25}
.hw__prog{flex:1;min-width:140px;height:4px;border-radius:4px;background:rgba(255,255,255,.18);overflow:hidden}.hw__prog i{display:block;height:100%;width:0;background:var(--amber-2);transition:width .5s var(--ease)}
.hw__cnt{font-size:.85rem;color:#C9D2D9;letter-spacing:.08em;text-transform:uppercase}
/* mock cards */
.hv{background:var(--ivory);border:1px solid var(--stone);border-radius:20px;padding:18px;box-shadow:0 30px 50px -36px rgba(20,39,53,.45);font-size:.9rem}
.hv__bar{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:14px}.hv__bar b{font-size:.98rem}
.hv__bar em{font-style:normal;font-size:.66rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--amber-deep);background:#F1E6D1;border-radius:99px;padding:5px 10px;white-space:nowrap}
.hv__f{background:#fff;border:1px solid var(--stone);border-radius:12px;padding:9px 12px;margin-bottom:10px;min-height:52px}.hv__f small{display:block;color:var(--slate);font-size:.7rem;margin-bottom:2px}
.hv__r{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.hv__r .hv__f{margin-bottom:10px}
.ty{display:inline-block;overflow:hidden;white-space:nowrap;width:0;border-right:2px solid var(--amber);font-weight:600}
.is-on .ty{animation:hwType .9s steps(var(--n),end) var(--d,.3s) forwards,hwCaret .7s step-end 3 var(--d,.3s)}
@keyframes hwType{to{width:calc(var(--n)*1ch + 1ch);border-color:transparent}}@keyframes hwCaret{50%{border-color:transparent}}
.hv__btn{margin-top:6px;background:var(--amber);color:#0E1B25;font-weight:700;text-align:center;border-radius:999px;padding:13px}
.hv__k{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.hv__k span{background:#fff;border:1px solid var(--stone);border-radius:12px;padding:10px}.hv__k small{display:block;color:var(--slate);font-size:.68rem}.hv__k b{font-size:1.1rem}
.up{color:#2F6B45}.dn{color:#A5452E}
.hv__bars{display:grid;gap:8px;margin:14px 0 8px}.hv__bars i{display:block;height:10px;border-radius:6px;background:var(--stone);position:relative;overflow:hidden}
.hv__bars i::after{content:"";position:absolute;inset:0;width:0;background:linear-gradient(90deg,var(--amber),var(--amber-2));border-radius:6px}
.is-on .hv__bars i::after{animation:hwBar 1s var(--ease) .3s forwards}.is-on .hv__bars i:nth-child(2)::after{animation-delay:.45s}.is-on .hv__bars i:nth-child(3)::after{animation-delay:.6s}.is-on .hv__bars i:nth-child(4)::after{animation-delay:.75s}
@keyframes hwBar{to{width:var(--w)}}
.hv__fine{margin:8px 0 0;color:var(--slate);font-size:.74rem}
.hv__ph{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--stone);border-radius:14px;padding:12px 14px}.hv__ph i{flex:none;width:40px;height:40px;border-radius:50%;background:var(--navy);position:relative}
.hv__ph i::after{content:"";position:absolute;inset:11px;border-radius:50%;border:2px solid var(--amber-2);animation:hwRing 1.6s ease-out infinite}@keyframes hwRing{from{transform:scale(.6);opacity:1}to{transform:scale(1.7);opacity:0}}
.hv__ph b{display:block;font-size:1.1rem}.hv__ph small{color:var(--slate)}
.hv__n{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:8px}.hv__n li{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--stone);border-radius:12px;padding:10px 12px;opacity:0}
.is-on .hv__n li{animation:hwIn .5s var(--ease) forwards}.is-on .hv__n li:nth-child(1){animation-delay:.5s}.is-on .hv__n li:nth-child(2){animation-delay:.9s}.is-on .hv__n li:nth-child(3){animation-delay:1.3s}
.hv__n li b{flex:none;width:24px;height:24px;border-radius:50%;background:var(--amber);color:#0E1B25;display:grid;place-items:center;font-size:.78rem}
.hv__t{display:grid;grid-template-columns:minmax(0,1fr) 76px 76px;gap:8px;padding:9px 4px;border-bottom:1px solid var(--stone);align-items:center}.hv__t:first-of-type{color:var(--slate);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase}
.hv__t span{min-width:0}.hv__t i{font-style:normal;text-align:right;color:var(--slate)}.hv__t b{text-align:right}
.is-on .hv__t:not(:first-of-type){animation:hwIn .5s var(--ease) both}.is-on .hv__t:nth-of-type(3){animation-delay:.25s}.is-on .hv__t:nth-of-type(4){animation-delay:.4s}.is-on .hv__t:nth-of-type(5){animation-delay:.55s}.is-on .hv__t:nth-of-type(6){animation-delay:.7s}
.hv__c{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.c{border-radius:14px;padding:14px 8px;text-align:center}.c b{display:block;font-size:1.9rem;line-height:1}.c span{font-size:.78rem;font-weight:600}
.c--k{background:#E3EFE6;color:#2F6B45}.c--m{background:#F7EBCF;color:#8E6626}.c--r{background:#F4DDD6;color:#A5452E}.c--a{background:#DCE7F0;color:#24425A}
.is-on .c{animation:hwPop .6s var(--ease) both}.is-on .c:nth-child(2){animation-delay:.12s}.is-on .c:nth-child(3){animation-delay:.24s}.is-on .c:nth-child(4){animation-delay:.36s}
.hv__cal{position:relative;height:34px;border-radius:10px;background:var(--stone);margin-top:14px;overflow:hidden}.hv__cal i{position:absolute;top:6px;bottom:6px;left:var(--l);width:0;border-radius:7px;background:var(--amber)}.hv__cal i:nth-child(2){background:var(--navy-3)}.hv__cal i:nth-child(3){background:var(--amber-2)}
.is-on .hv__cal i{animation:hwCal .9s var(--ease) .4s forwards}.is-on .hv__cal i:nth-child(2){animation-delay:.6s}.is-on .hv__cal i:nth-child(3){animation-delay:.8s}@keyframes hwCal{to{width:var(--w)}}
.hv__row{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--stone);border-radius:12px;padding:10px 12px;margin-bottom:8px}.hv__row>div{flex:1;min-width:0}.hv__row b{display:block}.hv__row small{color:var(--slate)}
.hv__row em{font-style:normal;font-size:.72rem;font-weight:700;border-radius:99px;padding:5px 10px;background:#F4DDD6;color:#A5452E}.hv__row em.m{background:#F7EBCF;color:#8E6626}.hv__row em.k{background:#E3EFE6;color:#2F6B45}
.dot{flex:none;width:10px;height:10px;border-radius:50%;background:#A5452E}.dot--m{background:#B8873B}.dot--k{background:#2F6B45}
/* path + proof */
.path{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,2vw,26px);counter-reset:p;margin-top:clamp(28px,4vw,48px)}
.path li{list-style:none;counter-increment:p;background:var(--paper);border:1px solid var(--stone);border-radius:20px;padding:24px;position:relative}
.path li::before{content:counter(p);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--navy);color:#fff;font-weight:600;margin-bottom:14px}
.path b{display:block;font-size:1.08rem;margin-bottom:6px}.path span{color:#3E4A55;line-height:1.5;font-size:.96rem}
.assure{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(14px,2vw,26px);margin-top:clamp(26px,4vw,44px)}
.assure div{border-top:2px solid var(--amber);padding-top:16px}.assure b{display:block;font-size:1.05rem;margin-bottom:6px}.assure p{margin:0;color:#3E4A55;line-height:1.5;font-size:.95rem}
@media(max-width:980px){.hw__stage{grid-template-columns:1fr}.hw__nav{display:flex;overflow-x:auto;gap:8px;padding-bottom:4px;scrollbar-width:none}.hw__nav::-webkit-scrollbar{display:none}.hw__nav li{flex:none}.hw__nav button{width:auto;white-space:nowrap;padding:10px 14px}.hw__nav button span{display:none}.hw__nav button[aria-current=step] span{display:inline}.hw__nav button[aria-current=step]{transform:none}.path{grid-template-columns:1fr 1fr}.assure{grid-template-columns:1fr 1fr}}
@media(max-width:760px){.hw__s{grid-template-columns:1fr}.hw__panel{padding:20px 16px;min-height:0}.hv__k{grid-template-columns:repeat(2,1fr)}.hv__c{grid-template-columns:repeat(2,1fr)}.hv__t{grid-template-columns:minmax(0,1fr) 62px 62px;font-size:.82rem}.path,.assure{grid-template-columns:1fr}.hw__ctl .hw__play{display:none}}
@media(prefers-reduced-motion:reduce){.hw__s.is-on .hw__txt>*,.hw__s.is-on .hv,.is-on .c,.is-on .hv__t,.is-on .hv__n li{animation:none!important;opacity:1}.is-on .ty{animation:none!important;width:auto;border-color:transparent}.is-on .hv__bars i::after{animation:none!important;width:var(--w)}.is-on .hv__cal i{animation:none!important;width:var(--w)}.hv__ph i::after{animation:none}}
'''

JS = r'''
(() => {
  const root = document.getElementById('present'); if (!root) return;
  const slides = [...root.querySelectorAll('.hw__s')], btns = [...root.querySelectorAll('.hw__nav button')];
  const prog = root.querySelector('.hw__prog i'), cnt = root.querySelector('.hw__cnt'), play = root.querySelector('.hw__play');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let i = 0, timer = null;
  const toParentEv = (event, detail) => { try { if (window.self !== window.top) parent.postMessage({ type: 'lp-event', event, detail: Object.assign({ page: 'how-it-works' }, detail || {}) }, '*'); } catch (e) {} };
  function go(n, user) {
    i = (n + slides.length) % slides.length;
    slides.forEach((s, k) => { const on = k === i; s.classList.toggle('is-on', on); s.hidden = !on; });
    btns.forEach((b, k) => { if (k === i) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
    prog.style.width = ((i + 1) / slides.length * 100) + '%'; cnt.textContent = 'Step ' + (i + 1) + ' of ' + slides.length;
    if (user) { stop(); toParentEv('how_step', { step: i + 1 }); }
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; } play.textContent = 'Auto-play'; play.setAttribute('aria-pressed', 'false'); }
  function start() { stop(); play.textContent = 'Pause'; play.setAttribute('aria-pressed', 'true'); timer = setInterval(() => { if (i >= slides.length - 1) { stop(); return; } go(i + 1, false); }, 8000); toParentEv('how_autoplay'); }
  btns.forEach((b, k) => b.addEventListener('click', () => go(k, true)));
  root.querySelector('.hw__next').addEventListener('click', () => go(i + 1, true));
  root.querySelector('.hw__prev').addEventListener('click', () => go(i - 1, true));
  play.addEventListener('click', () => timer ? stop() : start());
  root.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown' && e.target.closest('.hw__nav') ) { e.preventDefault(); go(i + 1, true); } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp' && e.target.closest('.hw__nav')) { e.preventDefault(); go(i - 1, true); } });
  document.addEventListener('keydown', e => { if (e.target.closest && e.target.closest('input,textarea,select,[contenteditable]')) return; if (e.key === 'ArrowRight') go(i + 1, true); else if (e.key === 'ArrowLeft') go(i - 1, true); });
  go(0, false);
})();
'''

def page(ns):
    WIX, faqs_html, related, REP_FAQ = ns['WIX'], ns['faqs_html'], ns['related'], ns['REP_FAQ']
    nav = ''.join(f'<li><button type="button" aria-label="Step {n+1}: {s["t"]}"><b>{n+1}</b><span>{s["t"]}</span></button></li>' for n, s in enumerate(STEPS))
    slides = ''.join(
        f'<article class="hw__s" aria-live="polite" hidden><div class="hw__txt"><p class="k">{s["k"]} of 6</p><h3>{s["t"]}</h3><p class="sub">{s["s"]}</p><p class="t">{s["p"]}</p><ul>{"".join(f"<li>{x}</li>" for x in s["b"])}</ul></div>{s["v"]}</article>'
        for s in STEPS)
    glance = ''.join(f'<li class="rv"><b>{s["t"]}</b><span>{s["s"]}</span></li>' for s in STEPS)
    body = f'''
<section class="sec sup on-dark hw" id="present"><div class="wrap">
  <div class="hw__top"><div><p class="k rv">The program, step by step</p><h2 class="h2 rv">From one vehicle to a <em>36-month plan</em>.</h2></div>
  <p class="lede rv" style="max-width:44ch">Click through the six steps, use the arrow keys, or press Auto-play.</p></div>
  <div class="hw__stage">
    <ol class="hw__nav" role="list">{nav}</ol>
    <div><div class="hw__panel">{slides}</div>
      <div class="hw__ctl"><button type="button" class="hw__prev">&larr; Back</button><button type="button" class="hw__next">Next step &rarr;</button><button type="button" class="hw__play" aria-pressed="false">Auto-play</button><span class="hw__prog" aria-hidden="true"><i></i></span><span class="hw__cnt" aria-live="polite">Step 1 of 6</span></div></div>
  </div>
</div></section>

<section class="sec" id="path"><div class="wrap">
  <header class="sec__head"><div><p class="k rv">The whole path</p><h2 class="h2 rv">Six steps, <em>no surprises</em>.</h2></div>
  <p class="lede rv">Start with a free snapshot. Go deeper only when it makes sense for your business.</p></header>
  <ol class="path" style="padding:0">{glance}</ol>
  <div class="assure">
    <div class="rv"><b>Free to start</b><p>The Fleet Forecast is complimentary, with no obligation.</p></div>
    <div class="rv"><b>Estimates welcome</b><p>You don&rsquo;t need perfect numbers to begin.</p></div>
    <div class="rv"><b>Reviewed before you see it</b><p>Every report is reviewed by Luke before it is shared with you.</p></div>
    <div class="rv"><b>Private by design</b><p>Shared by private link with a PIN, or in your My Fleet portal.</p></div>
  </div>
</div></section>

<!--FORECAST-->

<section class="sec sup on-dark" id="sample"><div class="wrap split2">
  <div><p class="k rv">Interactive sample</p><h2 class="h2 rv">See a <em>finished report</em>.</h2>
  <p class="lede rv" style="margin-top:16px">Explore a full sample for a fictional 12-vehicle roofing company. Sort the fleet, run the forecast scenarios and compare keeping a truck against replacing it.</p>
  <div class="actions rv" style="margin-top:26px"><a class="btn btn--gold" href="#sample" data-report>Open the sample report <i class="btn__d"></i></a></div></div>
  <button class="pvcard rv" type="button" data-report aria-label="Open the interactive sample report">
    <span class="pvcard__top"><b>Lone Star Roofing Co. &middot; Fleet report</b><em>Sample</em></span>
    <span class="pvcard__k"><span><small>Vehicles</small><b>12</b></span><span><small>Fleet value</small><b>$720K</b></span><span><small>Balances</small><b>$605K</b></span><span><small>Net equity</small><b class="up">+$115K</b></span></span>
    <span class="pvcard__mix"><i style="flex:7" class="pv-k"></i><i style="flex:3" class="pv-m"></i><i style="flex:2" class="pv-r"></i><i style="flex:2" class="pv-a"></i></span>
    <span class="pvcard__leg"><span>Keep 7</span><span>Monitor 3</span><span>Replace 2</span><span>Add 2</span></span>
    <span class="pvcard__go">Open the interactive report &rarr;</span>
  </button>
</div></section>

<section class="sec" id="faq"><div class="wrap faqw">
  <div><p class="k rv">Questions</p><h2 class="h2 rv">The program, <em>answered</em>.</h2></div>
  <div class="acc">{faqs_html(REP_FAQ)}</div>
</div></section>
''' + related(['reports', 'strategy', 'leasing', 'contact'])
    return dict(
        key='how-it-works', path='/how-it-works', file='page-how-it-works.html', nav='How It Works',
        title='How the Fleet Evaluation & Strategy Report Works | Texas Pro Fleet',
        desc='See how Texas Pro Fleet works: a free Fleet Forecast, a phone walkthrough, then a full report with keep, monitor, replace or add calls for every vehicle.',
        h1='How your fleet plan <em>comes together</em>.', k='How it works',
        lede='A free Fleet Forecast from one vehicle, a walkthrough by phone, and a full Fleet Evaluation &amp; Strategy Report when you are ready. Here is every step.',
        img=WIX('d12b1c_f08267691f9f4b85ac2652634e9881b5~mv2.png'), img_alt='Fleet Evaluation and Strategy Report on a tablet',
        chips=[('The walkthrough', '#present'), ('The whole path', '#path'), ('Free forecast', '#forecast'), ('Sample report', '#sample')],
        hero_cta=('Start the walkthrough', '#present'),
        service='Fleet evaluation and strategy reports', faqs=REP_FAQ, sample=True, forecast=True,
        body=body, css=CSS, js=JS,
        cta_h='Rather talk it <em>through</em>?', cta_p='Schedule a short call and we&rsquo;ll walk through your vehicles together.')
