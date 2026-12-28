# Shared explainer-video modal: any element with [data-video] opens it. Video lives in docs/media (built from /media).
VIDEO_SRC = 'media/texas-pro-fleet-explainer.mp4'
VIDEO_POSTER = 'media/texas-pro-fleet-explainer-poster.jpg'

CSS = '''
.tpfv{position:fixed;inset:0;z-index:2147483000;display:none;align-items:center;justify-content:center;padding:clamp(12px,3vw,40px);background:rgba(10,20,28,.92);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.tpfv.on{display:flex}
.tpfv__box{position:relative;width:min(100%,calc((100vh - 150px)*16/9),1180px);margin-top:34px;max-height:100%}
.tpfv__v{display:block;width:100%;aspect-ratio:16/9;background:#142735;border-radius:14px;box-shadow:0 40px 90px -30px rgba(0,0,0,.8)}
.tpfv__x{position:absolute;right:0;top:-46px;display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 16px;border:0;border-radius:999px;background:#F7F5EF;color:#142735;font:600 .9rem/1 Archivo,system-ui,sans-serif;cursor:pointer}
.tpfv__x:focus-visible{outline:3px solid #D6AD68;outline-offset:2px}
.tpfv__t{margin:12px 2px 0;color:#C9D2D9;font:500 .9rem/1.4 Archivo,system-ui,sans-serif}
@media(max-width:600px){.tpfv__x{top:-44px}}
.tpfv-btn{display:inline-flex;align-items:center;gap:10px;cursor:pointer;font:inherit}
.tpfv-btn i{width:26px;height:26px;border-radius:50%;background:#B8873B;position:relative;flex:none}
.tpfv-btn i::after{content:"";position:absolute;left:10px;top:7px;border-left:9px solid #142735;border-top:6px solid transparent;border-bottom:6px solid transparent}
'''
HTML = f'''<div class="tpfv" id="tpfv" role="dialog" aria-modal="true" aria-label="Texas Pro Fleet explainer video" hidden>
  <div class="tpfv__box"><button type="button" class="tpfv__x" data-vclose>Close &times;</button>
  <video class="tpfv__v" id="tpfv-v" controls playsinline preload="none" poster="{VIDEO_POSTER}"><source src="{VIDEO_SRC}" type="video/mp4"></video>
  <p class="tpfv__t">How the Fleet Evaluation &amp; Strategy Report works &middot; 2 min 12 sec &middot; captions on</p></div>
</div>'''
JS = '''
(function(){var m=document.getElementById('tpfv');if(!m)return;var v=document.getElementById('tpfv-v'),last=null;
function open(src){last=document.activeElement;m.hidden=false;m.classList.add('on');try{v.currentTime=0;var p=v.play();if(p&&p.catch)p.catch(function(){})}catch(e){}
try{parent.postMessage({type:'lp-event',event:'video_open',detail:{page:'%PAGE%',src:src||''}},'*')}catch(e){}
var b=m.querySelector('[data-vclose]');if(b)b.focus()}
function close(){try{v.pause()}catch(e){}m.classList.remove('on');m.hidden=true;if(last&&last.focus)try{last.focus()}catch(e){}}
document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-video]');if(t){e.preventDefault();open(t.getAttribute('data-video'));return}
if(e.target.closest&&e.target.closest('[data-vclose]')||e.target===m)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.classList.contains('on')){e.stopPropagation();close()}},true);
['wheel','touchstart','touchmove','touchend','pointerdown'].forEach(function(t){m.addEventListener(t,function(e){e.stopPropagation()},{passive:true})});
document.addEventListener('keydown',function(e){if(m.classList.contains('on')&&e.key!=='Escape'&&e.key!=='Tab')e.stopPropagation()},true);
v.addEventListener('ended',function(){try{parent.postMessage({type:'lp-event',event:'video_complete',detail:{page:'%PAGE%'}},'*')}catch(e){}})})();
'''
def js(page): return JS.replace('%PAGE%', page)
def block(page): return f'<style>{CSS}</style>{HTML}<script>{js(page)}</script>'

# Inline section for content pages (sits between the hero and the first body section)
def section(page):
    return '''<section class="sec sec--tight tpfv-sec" id="video" aria-labelledby="video-h"><div class="wrap">
  <header class="sec__head"><div><p class="k rv">Watch</p><h2 class="h2 rv" id="video-h">See how it works in <em>two minutes</em>.</h2></div></header>
  <div class="tpfv-card rv"><video controls playsinline preload="none" poster="@P" aria-label="Texas Pro Fleet explainer video"><source src="@S" type="video/mp4"></video></div>
  <p class="tpfv-note rv">Captions are burned in, so it works with the sound off.</p>
</div></section>
<style>.tpfv-card{max-width:1080px;margin:clamp(20px,3vw,36px) auto 0;border-radius:18px;overflow:hidden;background:#142735;box-shadow:0 40px 80px -40px rgba(20,39,53,.55)}.tpfv-card video{display:block;width:100%;aspect-ratio:16/9}.tpfv-note{max-width:1080px;margin:12px auto 0;font-size:.9rem;color:var(--muted,#5b6770)}</style>'''.replace('@P',VIDEO_POSTER).replace('@S',VIDEO_SRC)
