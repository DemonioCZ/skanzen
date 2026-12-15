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
<header class="hlavicka">
 <div class="wrap">
  <a class="logo" href="index.html" aria-label="Skanzen Strážnice – úvod"><img src="img/logo.png" alt="Skanzen Strážnice"></a>
  <nav aria-label="Hlavní menu">
   <ul class="menu" id="menu">
    <li><a href="index.html#akce">Akce</a></li>
    <li><a class="skoly-odkaz" href="skoly.html">Pro školy</a></li>
    <li><a href="index.html#zazitky">Zážitky</a></li>
    <li><a href="index.html#areal">Areál</a></li>
    <li><a href="#">Galerie</a></li>
    <li><a href="#">Návštěva</a></li>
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
  <div><h4>Návštěva</h4><a href="#">Otevírací doba a ceník</a><a href="#">Jak se k nám dostat</a><a href="#">Bezbariérovost</a><a href="#">Restaurace</a></div>
  <div><h4>Program</h4><a href="index.html#akce">Akce</a><a href="skoly.html">Pro školy</a><a href="#">Novinky</a><a href="#">Fotogalerie</a></div>
  <div><h4>Skanzen</h4><a href="#">O skanzenu</a><a href="#">Historie</a><a href="#">Výstavy a expozice</a><a href="#">Kontakt</a></div>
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
</script>
</body>
</html>
'''
def page(fn,title,desc,body):
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','nahled',fn),'w').write(HEAD.format(title=title,desc=desc)+body+FOOT)
import sys; exec(open(sys.argv[1]).read())
