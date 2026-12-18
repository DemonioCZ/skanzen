import os
HEAD='''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Skanzen Strážnice</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="lista"><div class="wrap">
 <span class="dnes" id="dnes">Otevírací doba</span>
 <nav class="ikony-lista" aria-label="Praktické informace">
  <a href="navsteva.html#restaurace" title="Restaurace" aria-label="Restaurace"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v8M4.5 3v5a2.5 2.5 0 0 0 5 0V3M7 11v10M17 21V3c-2.5 1-4 3.5-4 7v3h4"/></svg></a>
  <a href="navsteva.html#bezbarierovost" title="Bezbariérovost" aria-label="Bezbariérovost"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="4" r="1.6"/><path d="M11 7v6h6l2 5M11 10h5"/><path d="M8 11.5a5 5 0 1 0 7.5 6"/></svg></a>
  <a href="navsteva.html#kontakt" title="Kontakt" aria-label="Kontakt"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a>
  <div class="jazyk"><button type="button" aria-haspopup="true" aria-expanded="false" aria-label="Jazyk: čeština" onclick="const o=this.getAttribute('aria-expanded')=='true';this.setAttribute('aria-expanded',!o)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.5 5.5 3.5 9s-1 6.5-3.5 9c-2.5-2.5-3.5-5.5-3.5-9S9.5 5.5 12 3"/></svg><b>CZ</b><svg class="sipka" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>
   <ul><li><a href="#" aria-current="true">Čeština</a></li><li><a href="#">English</a></li><li><a href="#">Deutsch</a></li><li><a href="#">Polski</a></li></ul></div>
 </nav>
</div></div>
<header class="hlavicka">
 <div class="wrap">
  <a class="logo" href="index.html" aria-label="Skanzen Strážnice – úvod"><img src="img/logo.png" alt="Skanzen Strážnice"></a>
  <nav aria-label="Hlavní menu">
   <ul class="menu" id="menu">
    <li><a href="skanzen.html">O skanzenu</a></li>
    <li><a href="areal.html">Areál</a></li>
    <li><a href="akce.html">Akce</a></li>
    <li><a href="zazitky.html">Zážitky</a></li>
    <li><a href="skoly.html">Pro školy</a></li>
    <li><a href="navsteva.html#oteviraci-doba">Otevírací doba a ceník</a></li>
    <li class="jen-mobil oddel"><a href="navsteva.html#restaurace">Restaurace</a></li>
    <li class="jen-mobil"><a href="navsteva.html#bezbarierovost">Bezbariérovost</a></li>
    <li class="jen-mobil"><a href="navsteva.html#kontakt">Kontakt</a></li>
    <li class="jen-mobil"><a href="#">CZ · EN · DE · PL</a></li>
   </ul>
  </nav>
  <button class="menu-btn" aria-label="Otevřít menu" aria-controls="menu" onclick="document.getElementById('menu').classList.toggle('otevrene')"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
 </div>
</header>
<main>
'''
FOOT='''</main>
<footer class="paticka">
 <div class="wrap">
  <div>
   <img src="img/logo-white.png" alt="Skanzen Strážnice" style="height:64px;width:auto">
   <p style="margin:14px 0 0">Muzeum vesnice jihovýchodní Moravy<br>Zámek 672, 696 62 Strážnice<br>tel. 608 837 644<br><a href="mailto:skanzen@nulk.cz" style="display:inline">skanzen@nulk.cz</a></p>
   <a class="btn btn-bila navigovat" href="https://www.google.com/maps/search/?api=1&amp;query=Muzeum+vesnice+jihov%C3%BDchodn%C3%AD+Moravy%2C+Bzeneck%C3%A1+1510%2C+Str%C3%A1%C5%BEnice" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l18-8-8 18-2-8z"/></svg>Navigovat do skanzenu</a>
   <div class="zrizovatel"><img src="img/nulk.png" alt="Národní ústav lidové kultury – zřizovatel"></div>
  </div>
  <div><h4>Návštěva</h4><a href="navsteva.html#oteviraci-doba">Otevírací doba</a><a href="navsteva.html#cenik">Ceník</a><a href="navsteva.html#bezbarierovost">Bezbariérovost</a><a href="navsteva.html#restaurace">Restaurace</a><a href="navsteva.html#kontakt">Kontakt</a></div>
  <div><h4>Program</h4><a href="akce.html">Akce</a><a href="zazitky.html">Zážitky</a><a href="skoly.html">Pro školy</a><a href="#">Novinky</a><a href="#">Fotogalerie</a></div>
  <div><h4>Skanzen</h4><a href="skanzen.html#o-skanzenu">O skanzenu</a><a href="skanzen.html#historie">Historie</a><a href="skanzen.html#vystavy">Výstavy a expozice</a><a href="areal.html">Areál</a></div>
  <div class="spodek"><span>© Národní ústav lidové kultury</span><span>CZ · EN · DE · PL</span></div>
 </div>
</footer>
<div class="ukazka">Grafický návrh – ukázková data</div>
<script>
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('videt');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.odhal').forEach(el=>io.observe(el));
const klid=matchMedia('(prefers-reduced-motion: reduce)').matches;
function prubeh(el){const r=el.getBoundingClientRect();return Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)))}
function scroll(){document.querySelectorAll('.hero-obal').forEach(e=>e.style.setProperty('--p',prubeh(e).toFixed(3)));
document.querySelectorAll('.rust').forEach(e=>e.style.setProperty('--r',Math.min(1,prubeh(e)*1.6).toFixed(3)))}
if(!klid){addEventListener('scroll',()=>requestAnimationFrame(scroll),{passive:true});scroll()}
const pocitej=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target,cil=+el.dataset.cislo,t0=performance.now(),d=klid?0:1600;
(function k(t){const x=Math.min(1,(t-t0)/(d||1));const v=Math.round(cil*(1-Math.pow(1-x,3)));el.textContent=el.dataset.rok!==undefined?v:v.toLocaleString('cs');if(x<1)requestAnimationFrame(k)})(t0);pocitej.unobserve(el)}),{threshold:.6});
document.querySelectorAll('[data-cislo]').forEach(el=>pocitej.observe(el));
document.querySelectorAll('[data-odpocet]').forEach(el=>{const d=Math.max(0,Math.ceil((new Date(el.dataset.odpocet)-new Date())/864e5));el.textContent=d});

(function(){const d=new Date(),m=d.getMonth()+1,w=d.getDay();let t,od=null,v=null;
if(m>=11||m<=3)t='Dnes zavřeno · sezona začíná v dubnu';
else if(m==4){if(w==0||w==6){od='9–17';v='16'}else t='Dnes zavřeno · v dubnu jen o víkendech'}
else if(w==1)t='Dnes zavřeno · v pondělí zavřeno';
else if(m==7||m==8||w==0||w==6){od='9–17';v='16'}else{od='9–16';v='15'}
if(od)t='Dnes otevřeno '+od+' h';
document.querySelectorAll('[data-dnes-hodnota]').forEach(el=>{el.textContent=od?'Otevřeno '+od+' h':'Zavřeno';el.closest('a').classList.toggle('otevreno',!!od)});document.querySelectorAll('[data-dnes-pozn]').forEach(el=>el.textContent=od?'poslední vstup '+v+' h':t.split(' · ')[1]||'');
document.querySelectorAll('#dnes,[data-dnes]').forEach(el=>{el.innerHTML='<i class="tecka'+(od?' ano':'')+'"></i>'+t+(od&&el.dataset.dnes!==undefined?' · poslední vstup '+v+' h':'')})})();
const tady=location.pathname.split('/').pop()||'index.html';document.querySelectorAll('.menu a').forEach(a=>{if(a.getAttribute('href')===tady)a.setAttribute('aria-current','page')});
const kotvy=document.querySelectorAll('.kotvy-pol a'),kbar=document.querySelector('.kotvy'),mat=document.querySelector('.matice');
if(kbar&&mat){new IntersectionObserver(es=>es.forEach(e=>kbar.classList.toggle('videt',!e.isIntersecting&&e.boundingClientRect.top<innerHeight)),{rootMargin:'-'+(parseInt(getComputedStyle(document.documentElement).getPropertyValue('--hl'))||96)+'px 0px 0px 0px'}).observe(mat);
 const pr=kbar.querySelector('.kotvy-prep');pr.addEventListener('click',()=>{const o=pr.getAttribute('aria-expanded')==='true';pr.setAttribute('aria-expanded',!o);kbar.classList.toggle('rozbaleno',!o)});
 kotvy.forEach(a=>a.addEventListener('click',()=>{pr.setAttribute('aria-expanded','false');kbar.classList.remove('rozbaleno')}))}
if(kotvy.length){const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){kotvy.forEach(a=>a.classList.toggle('aktivni',a.hash==='#'+e.target.id));const ak=document.querySelector('.kotvy-pol a.aktivni');if(ak)kbar.querySelector('.kotvy-prep b').textContent=ak.textContent}}),{rootMargin:'-45% 0px -50% 0px'});
kotvy.forEach(a=>{const c=document.querySelector(a.hash);if(c)spy.observe(c)})}
document.addEventListener('click',e=>{const j=document.querySelector('.jazyk button');if(j&&!e.target.closest('.jazyk'))j.setAttribute('aria-expanded','false')});
/* otevírací doba: časová osa */
(function(){const ob=document.querySelectorAll('.osa-obd');if(!ob.length)return;const vyber=k=>{ob.forEach(b=>b.setAttribute('aria-selected',b.dataset.obd===k));document.querySelectorAll('.osa-panel').forEach(p=>p.hidden=p.dataset.obd!==k)};
const m=new Date().getMonth()+1;let ted=[...ob].find(b=>b.dataset.mesice.split(',').includes(String(m)));ted.classList.add('ted');ted.querySelector('b').insertAdjacentHTML('beforeend','<small>teď</small>');vyber(ted.dataset.obd);const dd=new Date().getDay(),ri=dd===0?7:dd;document.querySelectorAll('.osa-panel .tabulka tr:nth-child('+(ri+1)+')').forEach(r=>{r.classList.add('dnes-radek');r.cells[0].insertAdjacentHTML('beforeend',' <small class="dnes-stitek">dnes</small>')});ob.forEach(b=>b.addEventListener('click',()=>vyber(b.dataset.obd)))})();
/* Navigovat: mobil = navigační aplikace, PC = mapa s vlaječkou */
(function(){const cil='Muzeum vesnice jihovýchodní Moravy, Bzenecká 1510, Strážnice',q=encodeURIComponent(cil),ua=navigator.userAgent;
document.querySelectorAll('.navigovat').forEach(a=>{if(/iPhone|iPad|iPod/.test(ua))a.href='https://maps.apple.com/?daddr='+q;else if(/Android/.test(ua))a.href='geo:0,0?q='+q;else return;a.removeAttribute('target')})})();
</script>
</body>
</html>
'''
def page(fn,title,desc,body,base=''):
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','nahled',fn);os.makedirs(os.path.dirname(p),exist_ok=True)
    h=HEAD.format(title=title,desc=desc)
    if base:h=h.replace('<head>','<head>\n<base href="'+base+'">',1)
    open(p,'w').write(h+body+FOOT)
import sys; exec(open(sys.argv[1]).read())
