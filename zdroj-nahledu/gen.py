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
 <nav aria-label="Praktické informace"><a href="navsteva.html#oteviraci-doba">Otevírací doba</a><a href="navsteva.html#cenik">Ceník</a><a href="navsteva.html#restaurace">Restaurace</a><a href="navsteva.html#bezbarierovost">Bezbariérovost</a><a href="navsteva.html#kontakt">Kontakt</a><span class="jazyky"><b>CZ</b> EN DE PL</span></nav>
</div></div>
<header class="hlavicka">
 <div class="wrap">
  <a class="logo" href="index.html" aria-label="Skanzen Strážnice – úvod"><img src="img/logo.png" alt="Skanzen Strážnice"></a>
  <nav aria-label="Hlavní menu">
   <ul class="menu" id="menu">
    <li><a href="skanzen.html">O skanzenu</a></li>
    <li><a href="index.html#areal">Areál</a></li>
    <li><a href="akce.html">Akce</a></li>
    <li><a href="zazitky.html">Zážitky</a></li>
    <li><a class="skoly-odkaz" href="skoly.html">Pro školy</a></li>
    <li><a href="zazitky.html#prohlidka-s-fanoskem">Pro děti</a></li>
    <li><a href="#">Galerie</a></li>
    <li class="jen-mobil oddel"><a href="navsteva.html#oteviraci-doba">Otevírací doba</a></li>
    <li class="jen-mobil"><a href="navsteva.html#cenik">Ceník</a></li>
    <li class="jen-mobil"><a href="navsteva.html#restaurace">Restaurace</a></li>
    <li class="jen-mobil"><a href="navsteva.html#bezbarierovost">Bezbariérovost</a></li>
    <li class="jen-mobil"><a href="navsteva.html#kontakt">Kontakt</a></li>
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
   <div class="zrizovatel"><img src="img/nulk.png" alt="Národní ústav lidové kultury – zřizovatel"></div>
  </div>
  <div><h4>Návštěva</h4><a href="navsteva.html#oteviraci-doba">Otevírací doba</a><a href="navsteva.html#cenik">Ceník</a><a href="navsteva.html#bezbarierovost">Bezbariérovost</a><a href="navsteva.html#restaurace">Restaurace</a><a href="navsteva.html#kontakt">Kontakt</a></div>
  <div><h4>Program</h4><a href="akce.html">Akce</a><a href="zazitky.html">Zážitky</a><a href="skoly.html">Pro školy</a><a href="#">Novinky</a><a href="#">Fotogalerie</a></div>
  <div><h4>Skanzen</h4><a href="skanzen.html#o-skanzenu">O skanzenu</a><a href="skanzen.html#historie">Historie</a><a href="skanzen.html#vystavy">Výstavy a expozice</a><a href="index.html#areal">Areál</a></div>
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

(function(){const el=document.getElementById('dnes');if(!el)return;const d=new Date(),m=d.getMonth()+1,w=d.getDay();let t;
if(m>=11||m<=3)t='Dnes zavřeno · sezona začíná v dubnu';
else if(m==4)t=(w==0||w==6)?'Dnes otevřeno 9–17':'Dnes zavřeno · v dubnu jen o víkendech';
else if(w==1)t='Dnes zavřeno · v pondělí zavřeno';
else if(m==7||m==8||w==0||w==6)t='Dnes otevřeno 9–17';else t='Dnes otevřeno 9–16';
el.innerHTML='<i class="tecka'+(t.startsWith('Dnes otevřeno')?' ano':'')+'"></i>'+t})();
const tady=location.pathname.split('/').pop()||'index.html';document.querySelectorAll('.menu a').forEach(a=>{if(a.getAttribute('href')===tady)a.setAttribute('aria-current','page')});
const kotvy=document.querySelectorAll('.kotvy a');if(kotvy.length){const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){kotvy.forEach(a=>a.classList.toggle('aktivni',a.hash==='#'+e.target.id));const ak=document.querySelector('.kotvy a.aktivni');if(ak){const b=ak.parentElement;b.scrollTo({left:ak.offsetLeft-b.clientWidth/2+ak.clientWidth/2,behavior:'smooth'})}}}),{rootMargin:'-45% 0px -50% 0px'});
kotvy.forEach(a=>{const c=document.querySelector(a.hash);if(c)spy.observe(c)})}
</script>
</body>
</html>
'''
def page(fn,title,desc,body):
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','nahled',fn),'w').write(HEAD.format(title=title,desc=desc)+body+FOOT)
import sys; exec(open(sys.argv[1]).read())
