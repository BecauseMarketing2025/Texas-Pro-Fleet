"""How it works: a full-viewport, presentation-style deck for the Fleet Evaluation & Strategy Report program.
Luke clicks (or uses arrow keys / swipe) through a title slide, six steps and a closing slide; the same story is the
storyboard for the explainer video. Standalone page: no site header/footer, 100% of the viewport per slide."""

import videomodal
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

MOCK = r'''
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
'''

DECK_CSS = r"""
*{box-sizing:border-box;margin:0}
:root{--navy:#142735;--navy-2:#1B3344;--navy-3:#24425A;--ivory:#F7F5EF;--sand:#EFEBE1;--stone:#E3DDD0;--slate:#55606B;--amber:#B8873B;--amber-2:#D6AD68;--amber-deep:#8E6626;--ease:cubic-bezier(.2,.7,.2,1);--wide:"Archivo",system-ui,-apple-system,"Segoe UI",sans-serif}
html,body{height:100%;overflow:hidden;background:var(--navy);color:#fff;font-family:"Archivo",system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
.deck{position:fixed;inset:0;height:100vh;height:100dvh;width:100vw;overflow:hidden;background:radial-gradient(1200px 700px at 85% 10%,rgba(184,135,59,.22),transparent 60%),radial-gradient(900px 600px at 0% 100%,rgba(36,66,90,.9),transparent 60%),var(--navy)}
.top{position:absolute;z-index:5;left:0;right:0;top:0;display:flex;align-items:center;justify-content:space-between;padding:clamp(14px,2.2vh,26px) clamp(18px,3.4vw,52px)}
.top img{height:clamp(28px,4.4vh,44px);display:block}
.top__r{display:flex;gap:10px;align-items:center}
.ib{min-height:42px;min-width:42px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.06);color:#fff;font:inherit;font-weight:600;font-size:.86rem;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:8px;text-decoration:none;transition:background .25s,color .25s}
.ib:hover{background:#fff;color:var(--navy)}
.ib:focus-visible,.nav button:focus-visible,.dots button:focus-visible,.btn:focus-visible{outline:2px solid var(--amber-2);outline-offset:3px}
.slide{position:absolute;inset:0;display:grid;align-items:center;padding:clamp(76px,11vh,120px) clamp(22px,6vw,110px) clamp(84px,12vh,120px);opacity:0;visibility:hidden;transform:translateX(40px);transition:opacity .55s var(--ease),transform .55s var(--ease),visibility 0s .55s}
.slide.is-prev{transform:translateX(-40px)}
.slide.is-on{opacity:1;visibility:visible;transform:none;transition:opacity .55s var(--ease),transform .55s var(--ease)}
.split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(28px,6vw,110px);align-items:center;width:100%;max-width:1500px;margin:0 auto}
.k{display:inline-flex;align-items:center;gap:12px;font-size:clamp(.78rem,1.3vh + .3vw,.98rem);font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--amber-2)}
.k::before{content:"";width:10px;height:10px;transform:rotate(45deg);background:var(--amber)}
.num{font-family:var(--wide);font-weight:300;font-size:clamp(5rem,20vh,11rem);line-height:.8;letter-spacing:-.06em;color:rgba(255,255,255,.07);font-variation-settings:"wdth" 120;margin-bottom:.12em}
h1,h2{font-family:var(--wide);font-weight:500;letter-spacing:-.04em;line-height:1;font-variation-settings:"wdth" 110}
h1{font-size:clamp(2.6rem,min(7.4vw,12vh),6.6rem)}h2{font-size:clamp(2rem,min(4.4vw,8vh),4rem);margin:14px 0 10px}
h1 em,h2 em{font-style:normal;color:var(--amber-2)}
.sub{color:var(--amber-2);font-weight:600;font-size:clamp(1.05rem,2.4vh,1.4rem);margin-bottom:16px}
.t{color:#C9D2D9;line-height:1.55;font-size:clamp(1rem,2.4vh,1.35rem);max-width:46ch;margin-bottom:clamp(14px,3vh,28px)}
ul.b{list-style:none;padding:0;display:grid;gap:clamp(8px,1.6vh,14px)}ul.b li{display:flex;gap:12px;align-items:center;font-weight:500;font-size:clamp(1rem,2.3vh,1.3rem)}ul.b li::before{content:"";flex:none;width:10px;height:10px;transform:rotate(45deg);background:var(--amber)}
.vis{display:grid;place-items:center;min-width:0}
.vis .hv{width:100%;max-width:640px;font-size:clamp(.92rem,2.3vh,1.2rem);padding:clamp(16px,3vh,28px);border-radius:26px;color:var(--navy)}
.vis .hv__bar b{font-size:1.05em}
.hv__bars i{height:calc(.9em + 2px)}.hv__f{min-height:3.4em}.c b{font-size:2.4em}
.lede{color:#C9D2D9;font-size:clamp(1.1rem,2.8vh,1.6rem);line-height:1.5;max-width:40ch;margin-top:clamp(16px,3vh,30px)}
.bgi{position:absolute;inset:0;z-index:0;background-size:cover;background-position:center;opacity:.34;filter:saturate(.85)}
.bgi::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,39,53,.96) 0%,rgba(20,39,53,.78) 48%,rgba(20,39,53,.42) 100%),linear-gradient(0deg,var(--navy) 0%,rgba(20,39,53,0) 30%)}
.bgi--c::after{background:radial-gradient(ellipse at center,rgba(20,39,53,.7),rgba(20,39,53,.95))}
.slide>*:not(.bgi){position:relative;z-index:1}
.chips3{display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(18px,4vh,40px)}.chips3 span{border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.07);border-radius:999px;padding:12px 20px;font-weight:600;font-size:clamp(.92rem,2.1vh,1.12rem)}
.big{font-family:var(--wide);font-weight:500;letter-spacing:-.045em;line-height:.98;font-variation-settings:"wdth" 112;font-size:clamp(2.4rem,min(7vw,13vh),6.4rem);max-width:15ch}
.big em{font-style:normal;color:var(--amber-2)}
.pain{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(10px,2vh,18px);margin-top:clamp(16px,3vh,32px);max-width:1000px}
.pain div{border-left:3px solid var(--amber);padding:4px 0 4px 16px;font-size:clamp(.92rem,2.1vh,1.15rem);line-height:1.35;color:#E6ECF0}.pain b{display:block;color:#fff;margin-bottom:2px}
.cost{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(10px,2vh,18px);margin-top:clamp(16px,3vh,30px)}
.cost div{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:clamp(12px,2.4vh,22px)}.cost b{display:block;font-size:clamp(1.05rem,2.5vh,1.4rem);margin-bottom:4px}.cost span{color:#C9D2D9;font-size:clamp(.9rem,2vh,1.1rem);line-height:1.4}
.why{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(12px,2.4vh,22px);margin-top:clamp(16px,3.4vh,34px)}
.why div{background:#fff;color:var(--navy);border-radius:20px;padding:clamp(14px,2.8vh,26px)}.why b{display:block;font-size:clamp(1.05rem,2.6vh,1.45rem);margin-bottom:6px}.why span{color:#3E4A55;font-size:clamp(.92rem,2.1vh,1.12rem);line-height:1.45}.why i{display:block;font-style:normal;color:var(--amber-deep);font-weight:700;font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;margin-bottom:8px}
.note{margin-top:clamp(12px,2.4vh,22px);color:#9FB0BC;font-size:.84rem}
@media(max-width:860px){.pain,.cost,.why{grid-template-columns:1fr}.big{max-width:none}}
.hint{margin-top:clamp(22px,5vh,48px);color:#9FB0BC;font-size:.9rem;letter-spacing:.06em}
.hint kbd{font:inherit;border:1px solid rgba(255,255,255,.3);border-radius:6px;padding:2px 8px;margin:0 3px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:12px;min-height:56px;padding:0 30px;border-radius:999px;border:0;font:inherit;font-weight:700;font-size:1.02rem;text-decoration:none;cursor:pointer;background:var(--amber);color:#0E1B25;transition:background .25s,transform .25s}
.btn:hover{background:var(--amber-2);transform:translateY(-2px)}.btn--ghost{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.35)}.btn--ghost:hover{background:#fff;color:var(--navy)}
.acts{display:flex;flex-wrap:wrap;gap:14px;margin-top:clamp(20px,4vh,38px)}
.path{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(10px,1.6vw,20px);margin-top:clamp(18px,4vh,40px);list-style:none;padding:0;counter-reset:p}
.path li{counter-increment:p;border-top:2px solid var(--amber);padding-top:12px;font-size:clamp(.9rem,2vh,1.1rem);color:#DCE3E8}.path li::before{content:counter(p,decimal-leading-zero);display:block;color:var(--amber-2);font-weight:700;font-size:.8rem;letter-spacing:.14em;margin-bottom:4px}
.end{text-align:center;display:grid;justify-items:center;max-width:900px;margin:0 auto}
.end .lede{margin-left:auto;margin-right:auto}.end .acts{justify-content:center}
.bar{position:absolute;z-index:5;left:0;right:0;bottom:0;display:flex;align-items:center;gap:clamp(12px,2vw,28px);padding:clamp(12px,2.2vh,24px) clamp(18px,3.4vw,52px)}
.prog{flex:1;height:4px;background:rgba(255,255,255,.16);border-radius:4px;overflow:hidden}.prog i{display:block;height:100%;width:0;background:var(--amber-2);transition:width .55s var(--ease)}
.dots{display:flex;gap:8px}.dots button{width:12px;height:12px;padding:0;border-radius:50%;border:1px solid rgba(255,255,255,.45);background:transparent;cursor:pointer;transition:background .25s,transform .25s}.dots button[aria-current=step]{background:var(--amber-2);border-color:var(--amber-2);transform:scale(1.25)}
.cnt{font-size:.82rem;letter-spacing:.14em;text-transform:uppercase;color:#9FB0BC;min-width:5.2em;text-align:right}
.nav{display:flex;gap:8px}.nav button{width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.06);color:#fff;font:inherit;font-size:1.2rem;cursor:pointer;transition:background .25s,color .25s}.nav button:hover{background:#fff;color:var(--navy)}.nav button:disabled{opacity:.3;pointer-events:none}
.slide.is-on .anim>*{animation:dIn .7s var(--ease) both}.slide.is-on .anim>*:nth-child(2){animation-delay:.07s}.slide.is-on .anim>*:nth-child(3){animation-delay:.14s}.slide.is-on .anim>*:nth-child(4){animation-delay:.21s}.slide.is-on .anim>*:nth-child(5){animation-delay:.28s}.slide.is-on .anim>*:nth-child(6){animation-delay:.35s}
@keyframes dIn{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes hwIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}@keyframes hwPop{from{opacity:0;transform:translateY(18px) scale(.97)}to{opacity:1;transform:none}}
.slide.is-on .hv{animation:hwPop .8s var(--ease) .15s both}
@media(max-width:860px){.split{grid-template-columns:1fr;gap:18px;align-content:center}.slide{padding:68px 18px 118px;align-items:start;overflow:auto}.bar{background:linear-gradient(0deg,var(--navy) 62%,rgba(20,39,53,0));padding-top:28px}.num{display:none}.t{margin-bottom:12px}.vis .hv{max-width:none;font-size:.88rem;padding:14px}.dots{display:none}.hv__k,.hv__c{grid-template-columns:repeat(2,1fr)}.hv__t{grid-template-columns:minmax(0,1fr) 62px 62px}.path{grid-template-columns:1fr}.top .ib span{display:none}}
@media(max-height:560px) and (min-width:861px){.vis .hv{font-size:.8rem}.t{font-size:.95rem}.num{display:none}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.is-on .ty{width:auto;border-color:transparent}.is-on .hv__bars i::after,.is-on .hv__cal i{width:var(--w)}.is-on .hv__n li{opacity:1}}
"""

DECK_JS = r"""
(() => {
  const slides=[...document.querySelectorAll('.slide')], dots=[...document.querySelectorAll('.dots button')];
  const prog=document.querySelector('.prog i'), cnt=document.querySelector('.cnt'), prev=document.getElementById('prev'), next=document.getElementById('next');
  const inFrame=window.self!==window.top; let i=0;
  const toParent=m=>{try{if(inFrame)parent.postMessage(m,'*')}catch(e){}};
  const track=(event,detail)=>toParent({type:'lp-event',event,detail:Object.assign({page:'how-it-works'},detail||{})});
  function show(n,user){
    n=Math.max(0,Math.min(slides.length-1,n)); if(n===i&&slides[i].classList.contains('is-on'))return;
    slides.forEach((s,k)=>{s.classList.toggle('is-on',k===n);s.classList.toggle('is-prev',k<n);s.setAttribute('aria-hidden',k===n?'false':'true');s.inert=k!==n});
    dots.forEach((d,k)=>k===n?d.setAttribute('aria-current','step'):d.removeAttribute('aria-current'));
    i=n; prog.style.width=((i+1)/slides.length*100)+'%'; cnt.textContent=(i+1)+' / '+slides.length;
    prev.disabled=i===0; next.disabled=i===slides.length-1; if(user)track('how_slide',{slide:i+1});
  }
  next.onclick=()=>show(i+1,true); prev.onclick=()=>show(i-1,true); dots.forEach((d,k)=>d.onclick=()=>show(k,true));
  document.addEventListener('keydown',e=>{
    if(e.metaKey||e.ctrlKey||e.altKey)return;
    if(['ArrowRight','ArrowDown','PageDown',' ','Enter'].includes(e.key)&&!(e.target.closest&&e.target.closest('a,button')&&(e.key===' '||e.key==='Enter'))){e.preventDefault();show(i+1,true)}
    else if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){e.preventDefault();show(i-1,true)}
    else if(e.key==='Home')show(0,true); else if(e.key==='End')show(slides.length-1,true);
    else if(e.key==='f'||e.key==='F')fs();
  });
  let x0=null,y0=null; document.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
  document.addEventListener('touchend',e=>{if(x0==null)return;const dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.3)show(i+(dx<0?1:-1),true)},{passive:true});
  let wl=0; document.addEventListener('wheel',e=>{const now=Date.now(); if(now-wl<900||Math.abs(e.deltaY)<30)return; if(e.target.closest&&e.target.closest('.slide')&&e.target.closest('.slide').scrollHeight>e.target.closest('.slide').clientHeight+4)return; wl=now; show(i+(e.deltaY>0?1:-1),true)},{passive:true});
  function fs(){const d=document.documentElement;try{document.fullscreenElement?document.exitFullscreen():(d.requestFullscreen&&d.requestFullscreen())}catch(e){}}
  const fb=document.getElementById('fs'); if(fb){ if(!document.documentElement.requestFullscreen) fb.hidden=true; else fb.onclick=fs; }
  document.addEventListener('click',e=>{const a=e.target.closest('a[data-nav]'); if(!a)return; e.preventDefault(); const h=a.getAttribute('href'); track('cta_click',{label:a.dataset.cta||h}); const [pq,hash]=h.split('#'); const dest=hash?pq+'?go='+encodeURIComponent(hash):pq; if(inFrame)toParent({type:'lp-nav',path:dest}); else location.href=dest;});
  toParent({type:'site-hello',page:'how-it-works'});
  show(0,false); document.body.focus();
})();
"""

def U(pid):
    return f'https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&q=75&w=1920'

def bg(url, cls=''):
    return f'<div class="bgi {cls}" style="background-image:url({url})" aria-hidden="true"></div>'

def page(ns):
    WIX = ns['WIX']
    LOGO_IMG = 'https://static.wixstatic.com/media/d12b1c_3196120b0a99477eab868fbb16df7440~mv2.png/v1/fit/w_800,h_260,al_c,q_90/d12b1c_3196120b0a99477eab868fbb16df7440~mv2.png'
    slides, dots = [], []
    title = ('<section class="slide" aria-label="Introduction">'+bg(WIX('d12b1c_f08267691f9f4b85ac2652634e9881b5~mv2.png')+'/v1/fill/w_1920,h_1080,al_c,q_75/bg.jpg','bgi--c')+'<div class="end"><div class="anim"><p class="k">Texas Pro Fleet</p>'
             '<h1 style="margin-top:20px">Your fleet, <em>planned</em><br>36 months ahead.</h1>'
             '<p class="lede">How the Fleet Evaluation &amp; Strategy Report works, in six steps.</p>'
             '<p class="hint">Use <kbd>&rarr;</kbd> <kbd>&larr;</kbd> or swipe &nbsp;&middot;&nbsp; <kbd>F</kbd> for full screen</p>'
             '<div class="acts"><button class="btn" type="button" onclick="document.getElementById(\'next\').click()">Start <span aria-hidden="true">&rarr;</span></button><button class="btn btn--ghost" type="button" data-video="how-it-works">Watch the 2-min video <span aria-hidden="true">&#9654;</span></button></div></div></div></section>')
    slides.append(title)
    slides.append('<section class="slide" aria-label="The problem">'+bg(U('1547269257-ee55681ca2cd'))+'<div class="anim" style="max-width:1300px;margin:0 auto;width:100%"><p class="k">Why &middot; The problem</p>'
                  '<h2 class="big" style="margin-top:18px;font-size:clamp(2.2rem,min(5.2vw,9.6vh),5.2rem);max-width:19ch">Most fleets are replaced <em>when something breaks</em>, not when the numbers say so.</h2>'
                  '<div class="pain"><div><b>No one is watching the numbers</b>What each vehicle is worth, what is owed and when warranty ends live in different places, if they are tracked at all.</div>'
                  '<div><b>Decisions get made in a hurry</b>A repair bill or a new job forces a purchase on someone else&rsquo;s timeline.</div>'
                  '<div><b>Equity quietly disappears</b>Vehicles are kept past the point where they are worth more than they cost to hold.</div>'
                  '<div><b>Dealers sell, they don&rsquo;t plan</b>Most conversations are about one vehicle today, not your whole fleet over three years.</div></div></div></section>')
    slides.append('<section class="slide" aria-label="What it costs">'+bg(U('1587813369290-091c9d432daf'))+'<div class="split"><div class="anim"><p class="k">Why &middot; The cost of waiting</p>'
                  '<h2 class="big" style="font-size:clamp(2.2rem,min(5.6vw,11vh),5rem)">What guessing <em>can cost</em> you.</h2>'
                  '<p class="t" style="margin-top:18px">None of these show up on a single invoice. They show up as money you did not have when you needed it.</p>'
                  '<ul class="b"><li>Equity lost by holding a vehicle too long</li><li>Repair bills just after warranty ends</li><li>Capital needed all at once, on short notice</li><li>Downtime when a work truck fails on the job</li></ul></div>'
                  '<div class="vis"><div class="hv"><div class="hv__bar"><b>One truck, two timelines</b><em>Hypothetical example</em></div>'
                  '<div class="hv__t"><span>Plan it</span><span>Equity</span><span></span></div>'
                  '<div class="hv__t"><span>Replace at month 12</span><b class="up">+$8,000</b><i></i></div>'
                  '<div class="hv__t"><span>Hold 24 more months</span><b class="dn">+$1,000</b><i></i></div>'
                  '<div class="hv__t"><span>Repair bills after warranty</span><b class="dn">&minus;$3,500</b><i></i></div>'
                  '<div class="hv__t"><span>Gap on one vehicle</span><b class="dn">~$10,500</b><i></i></div>'
                  '<p class="hv__fine">Illustrative numbers only. Actual values, balances and repair costs vary by vehicle. Multiply by every vehicle in your fleet.</p></div></div></div></section>')
    slides.append('<section class="slide" aria-label="Our solution">'+bg(WIX('d12b1c_42b01c71b45d4d118ce3c7332ee3573e~mv2.png')+'/v1/fill/w_1920,h_1080,al_c,q_75/bg.jpg')+'<div class="anim" style="max-width:1300px;margin:0 auto;width:100%"><p class="k">What &middot; Our solution</p>'
                  '<h2 class="big" style="margin-top:18px;font-size:clamp(2.2rem,min(5.4vw,10vh),5.4rem);max-width:19ch">So we built a way to <em>maximize</em> your vehicles&rsquo; value and <em>minimize</em> your risk.</h2>'
                  '<p class="lede">It&rsquo;s called the Fleet Evaluation &amp; Strategy Report: a clear plan for every vehicle you run.</p>'
                  '<div class="chips3"><span>Know what every vehicle is worth</span><span>See problems before they cost you</span><span>Decide on a plan, not a hunch</span></div>'
                  '<p class="hint" style="margin-top:clamp(18px,4vh,36px)">Next: how it works, in six steps.</p></div></section>')
    for n, s in enumerate(STEPS, 1):
        li = ''.join(f'<li>{x}</li>' for x in s['b'])
        slides.append(f'<section class="slide" aria-label="Step {n}: {s["t"]}"><div class="split"><div class="anim"><div class="num" aria-hidden="true">0{n}</div><p class="k">How &middot; {s["k"]} of 6</p><h2>{s["t"]}</h2><p class="sub">{s["s"]}</p><p class="t">{s["p"]}</p><ul class="b">{li}</ul></div><div class="vis">{s["v"]}</div></div></section>')
    slides.append('<section class="slide" aria-label="Why Texas Pro Fleet">'+bg(U('1521790797524-b2497295b8a0'))+'<div class="anim" style="max-width:1300px;margin:0 auto;width:100%"><p class="k">Why Texas Pro Fleet</p>'
                  '<h2 class="big" style="font-size:clamp(2.2rem,min(5.4vw,10vh),4.8rem);max-width:20ch">The plan comes first. <em>The sale comes second.</em></h2>'
                  '<div class="why"><div><i>Strategy first</i><b>A plan before a purchase</b><span>The Fleet Forecast is free, and the full report tells you what to do whether or not you buy from us.</span></div>'
                  '<div><i>Buying power</i><b>Nine dealerships and a nationwide network</b><span>Company-owned dealerships plus hundreds of dealers in our fleet network, so any make or model is sourced at fleet pricing.</span></div>'
                  '<div><i>Built for Texas business</i><b>We work with business owners</b><span>Years of helping business owners with the right financial tools, from leasing structure to buying and selling a company.</span></div>'
                  '<div><i>A person, not a portal</i><b>Reviewed before you see it</b><span>Every report is reviewed by our team of experts, then shared privately by PIN-protected link or in your My Fleet portal.</span></div></div></div></section>')
    path = ''.join(f'<li>{s["t"]}</li>' for s in STEPS)
    slides.append('<section class="slide" aria-label="Get started">'+bg(U('1746311528667-1038fe0c8c46'),'bgi--c')+'<div class="end"><div class="anim"><p class="k">Ready when you are</p>'
                  '<h2 style="font-size:clamp(2.2rem,min(6vw,10vh),5rem)">Start with <em>one vehicle</em>.</h2>'
                  '<p class="lede">The Fleet Forecast is free, takes about two minutes and carries no obligation.</p>'
                  f'<ol class="path" style="text-align:left">{path}</ol>'
                  '<div class="acts"><a class="btn" href="/fleet-reports#forecast" data-nav data-cta="how_forecast">Get my free Fleet Forecast <span aria-hidden="true">&rarr;</span></a>'
                  '<a class="btn btn--ghost" href="/contact" data-nav data-cta="how_call">Schedule a call</a>'
                  '<a class="btn btn--ghost" href="/fleet-reports#sample" data-nav data-cta="how_sample">See a sample report</a></div></div></div></section>')
    for k in range(len(slides)):
        dots.append(f'<button type="button" aria-label="Go to slide {k+1}"></button>')
    desc = 'See how Texas Pro Fleet works: a free Fleet Forecast, a phone walkthrough, then a full report with keep, monitor, replace or add calls for every vehicle.'
    ttl = 'How the Fleet Evaluation & Strategy Report Works | Texas Pro Fleet'
    raw = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{ttl}</title>
<meta name="description" content="{desc}">
<!--
  TEXAS PRO FLEET . TexasProFleet.com . How it works (presentation deck) . /how-it-works
  Wix Studio: an HTML embed with the ID html1, sized to the full viewport (100vw x 100vh). Paste page-code-site.js into this page's code.
  Messages to the page: site-hello, lp-nav {{ path }}, lp-event.
-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,300..800;1,100,400&display=swap" rel="stylesheet">
<style>{DECK_CSS}{MOCK}</style>
</head>
<body tabindex="-1">
<main class="deck" id="deck">
<div class="top"><a href="/" data-nav aria-label="Texas Pro Fleet home"><img src="{LOGO_IMG}" alt="Texas Pro Fleet"></a>
<div class="top__r"><button class="ib" id="fs" type="button" aria-label="Toggle full screen">&#x26F6;<span>Full screen</span></button><a class="ib" href="/" data-nav aria-label="Exit to site">&times;<span>Exit</span></a></div></div>
{''.join(slides)}
<div class="bar"><div class="nav"><button id="prev" type="button" aria-label="Previous slide">&larr;</button><button id="next" type="button" aria-label="Next slide">&rarr;</button></div>
<div class="prog" aria-hidden="true"><i></i></div><div class="dots">{''.join(dots)}</div><div class="cnt" aria-live="polite">1 / {len(slides)}</div></div>
</main>
{videomodal.block('how-it-works')}
<script>{DECK_JS}</script>
</body>
</html>
"""
    return dict(
        key='how-it-works', path='/how-it-works', file='page-how-it-works.html', nav='How It Works',
        title=ttl, desc=desc, h1='How it works', k='How it works', lede='', raw=raw,
        img=WIX('d12b1c_f08267691f9f4b85ac2652634e9881b5~mv2.png'),
        img_alt='Fleet Evaluation and Strategy Report', service='Fleet evaluation and strategy reports', faqs=[], body='')
