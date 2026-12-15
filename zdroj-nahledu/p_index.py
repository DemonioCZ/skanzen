akce=[("28","bře","fasanky-fasanky-velka-noc-ide-akce","Fašanky, fašanky, Velká noc ide","Velikonoční zvyky a obchůzky masek."),
("1","kvě","staveni-maje-zahajeni-navstevni-sezony","Stavění máje","Zahájení návštěvní sezony s hudbou a tancem."),
("24","kvě","skanzenem-z-pohadky-do-pohadky","Skanzenem z pohádky do pohádky","Pohádková stezka pro rodiny s dětmi.")]
k=''.join(f'''<a class="karta odhal" href="akce.html"><div class="foto"><img src="img/{s}.jpg" alt="" loading="lazy"><div class="datum"><b>{d}</b><span>{m}</span></div></div><div class="telo"><h3>{t}</h3><p>{p}</p></div></a>''' for d,m,s,t,p in akce)
body=f'''
<div class="hero-obal"><section class="hero">
 <img src="img/podzim-na-dedine.jpg" alt="Tanečníci v krojích před chalupou ve skanzenu">
 <div class="wrap">
  <div class="info"><span>Otevírací doba podle sezony</span><span>Vstupné od 120 Kč</span></div>
  <h1>Vesnice, jak bývala</h1>
  <p>Přes 60 lidových staveb na 16 hektarech. Muzeum vesnice jihovýchodní Moravy ve Strážnici.</p>
  <div class="akce-tl"><a class="btn btn-bila" href="#akce">Program akcí</a><a class="btn btn-obrys" style="color:#fff" href="#">Otevírací doba a ceník</a></div>
 </div>
</section></div>
<div class="prekryv">
<div class="wrap cisla odhal">
 <p class="uvod">Muzeum vesnice jihovýchodní Moravy ukazuje, jak se žilo, stavělo a hospodařilo na moravském venkově.</p>
 <div><div class="radek">
  <div><span class="n" data-cislo="1981" data-rok>1981</span><small>veřejnosti otevřeno od roku</small></div>
  <div><span class="n" data-cislo="60">60</span><small>a více lidových staveb</small></div>
  <div><span class="n" data-cislo="16">16</span><small>hektarů areálu</small></div>
  <div><span class="n" data-cislo="7">7</span><small>národopisných oblastí</small></div>
 </div></div>
</div>
<section class="sekce" id="akce" style="padding-top:56px">
 <div class="wrap">
  <div class="sekce-hlava odhal"><div><span class="stitek">Program</span><h2>Nejbližší akce</h2></div><a class="btn btn-obrys" href="#">Všechny akce</a></div>
  <div class="jeviste odhal" id="jeviste">
   <div class="scena scena-rez" id="scena-1" role="tabpanel" aria-labelledby="tab-1" hidden>
    <div class="scena-txt">
     <span class="stitek" style="color:var(--slamova)">Pro mateřské a základní školy · rezervace</span>
     <h3>Fašanky, fašanky, Velká noc ide</h3>
     <p>Masopustní a velikonoční tradice Slovácka pro MŠ a ZŠ 1.–5. třídy. Vstupy každých 15 minut, program trvá asi dvě hodiny.</p>
     <a class="btn btn-bila" href="skoly.html">Podmínky a všechny programy</a>
    </div>
    <div class="odpocet">
     <div class="radek"><span class="cislo" data-odpocet="2027-02-16T13:00:00">–</span><span style="font-size:18px;font-weight:600">dní do spuštění<br>rezervace</span></div>
     <div style="font-size:15px;color:#5b5b5b">Spuštění rezervace: 16. 2. ve 13:00 (ukázka)</div>
     <ol class="kroky"><li><b class="n">1</b><span><b>Už teď</b> si založte účet v Reeniu. V den spuštění pak rezervujete během pár vteřin.</span></li><li><b class="n">2</b><span>V den spuštění se tlačítko Rezervovat odemkne.</span></li></ol>
     <a class="btn btn-modra" href="https://nulk.reenio.cz/cs/account/register">Založit účet v Reeniu</a>
     <span class="btn" aria-disabled="true">Rezervovat od 16. 2.</span>
    </div>
   </div>
   <div class="scena scena-bila" id="scena-0" role="tabpanel" aria-labelledby="tab-0">
    <div class="scena-txt">
     <span class="stitek">Akce pro veřejnost</span>
     <h3>Fašanky, fašanky, Velká noc ide</h3>
     <p>Masopustní a velikonoční zvyky Slovácka: obchůzky masek, tanec s medvědem, pletení pomlázek a malování kraslic.</p>
     <a class="btn btn-modra" href="akce.html">Detail akce</a>
    </div>
    <div class="plakat-velky"><img src="img/fasanky-fasanky-velka-noc-ide-akce.jpg" alt="Masky na fašankách ve skanzenu"></div>
   </div>
   <div class="scena scena-bila" id="scena-2" role="tabpanel" aria-labelledby="tab-2" hidden>
    <div class="scena-txt">
     <span class="stitek">Akce pro veřejnost</span>
     <h3>Stavění máje</h3>
     <p>Zahájení návštěvní sezony. Máj stavějí folklorní soubory ze Strážnice a okolí za zpěvu a doprovodu muzik.</p>
     <a class="btn btn-modra" href="akce.html">Detail akce</a>
    </div>
    <div class="plakat-velky"><img src="img/staveni-maje-zahajeni-navstevni-sezony.jpg" alt="Stavění máje ve skanzenu"></div>
   </div>
  </div>
  <div class="vyber" role="tablist" aria-label="Nejbližší akce">
   <button class="akce-tab" role="tab" id="tab-0" aria-controls="scena-0" aria-selected="true"><span class="d">28.–29. 3.</span><b>Fašanky, fašanky, Velká noc ide</b><span class="p">Velikonoční zvyky pro celou rodinu</span></button>
   <button class="akce-tab" role="tab" id="tab-1" aria-controls="scena-1" aria-selected="false"><span class="d">30.–31. 3.</span><b>Fašanky pro školy</b><span class="p">Program pro MŠ a ZŠ 1.–5. třídy</span><span class="rez">Rezervace</span></button>
   <button class="akce-tab" role="tab" id="tab-2" aria-controls="scena-2" aria-selected="false"><span class="d">1. 5.</span><b>Stavění máje</b><span class="p">Zahájení návštěvní sezony</span></button>
  </div>
 </div>
</section>
<script>
(function(){{const tabs=[...document.querySelectorAll('.akce-tab')];let i=0,stop=false,t;
function ukaz(n){{i=n;tabs.forEach((b,k)=>{{b.setAttribute('aria-selected',k===n);document.getElementById(b.getAttribute('aria-controls')).hidden=k!==n}})}}
function dalsi(){{if(!stop)ukaz((i+1)%tabs.length)}}
tabs.forEach((b,k)=>b.addEventListener('click',()=>{{stop=true;ukaz(k)}}));
const j=document.getElementById('jeviste');j.addEventListener('mouseenter',()=>stop=true);j.addEventListener('focusin',()=>stop=true);
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)t=setInterval(dalsi,3000);}})();
</script>
<div class="rastr-pas" aria-hidden="true"></div>
<section class="sekce novinky">
 <div class="wrap">
  <div class="sekce-hlava odhal"><div><span class="stitek">Co je nového</span><h2>Novinky</h2></div><a class="btn btn-obrys" href="#">Všechny novinky</a></div>
  <div class="novinky-mrizka">
   <a class="novinka odhal" href="akce.html"><img src="img/radujme-se-veselme-se.jpg" alt=""><div><span class="typ">Nové fotky</span><h3>Radujme se, veselme se 2026</h3><p>Přidali jsme fotogalerii z adventní akce.</p></div></a>
   <a class="novinka odhal" href="skoly.html"><img src="img/fasanky-fasanky-velka-noc-ide-pro-skoly.jpg" alt=""><div><span class="typ">Pro školy</span><h3>Termín spuštění rezervace</h3><p>Fašanky pro školy: rezervace od 16. 2.</p></div></a>
   <a class="novinka odhal" href="akce.html"><img src="img/staveni-maje-zahajeni-navstevni-sezony.jpg" alt=""><div><span class="typ">Plakát</span><h3>Zahájení sezony 2027</h3><p>Stavění máje otevře novou sezonu.</p></div></a>
  </div>
 </div>
</section>
<section class="sekce" id="zazitky">
 <div class="wrap">
  <div class="sekce-hlava odhal"><div><span class="stitek">Zážitky</span><h2>Co u nás zažijete</h2></div></div>
  <div class="panely odhal">
   <a class="panel" href="#"><img src="img/pout-ve-skanzenu.jpg" alt=""><div class="txt"><h3>Prohlídka s Fanoškem</h3><p>Zábavný okruh s pracovním listem pro celou rodinu. Červenec a srpen.</p></div></a>
   <a class="panel" href="#"><img src="img/dozinky-ve-skanzenu.jpg" alt=""><div class="txt"><h3>Řemesla a zemědělství</h3><p>Jak se kdysi oralo, mlátilo obilí a pracovalo v dílnách.</p></div></a>
   <a class="panel" href="#"><img src="img/mezinarodni-folklorni-festival-straznice-2021.jpg" alt=""><div class="txt"><h3>Vinohradnictví</h3><p>Lisovny a sklepy z Veletin, Vrbice, Blatnice a Prušánek.</p></div></a>
   <a class="panel" href="#"><img src="img/skanzenem-z-pohadky-do-pohadky.jpg" alt=""><div class="txt"><h3>Programy pro děti</h3><p>Detektivní případ Cyrila Čerešňáka a pohádková stezka.</p></div></a>
  </div>
 </div>
</section>
<section class="rust" aria-label="Pozvánka">
 <div class="ram"><div class="foto"><img src="img/radujme-se-veselme-se.jpg" alt="Zasněžený betlém ve skanzenu" loading="lazy">
  <div class="txt"><span class="stitek" style="color:var(--slamova)">Každá roční doba jinak</span><h2 style="margin:10px 0 22px">Přijďte zažít vesnici na jaře, v létě, na podzim i o Vánocích</h2><a class="btn btn-bila" href="#akce">Program akcí</a></div></div></div>
</section>
<section class="sekce areal" id="areal" style="padding-top:0">
 <div class="wrap">
  <div class="odhal"><span class="stitek">Areál</span><h2>Sedm oblastí, přes 60 staveb</h2>
   <ul class="okrsky">
    <li><a href="#"><b>B</b>Moravské Kopanice</a></li><li><a href="#"><b>C</b>Luhačovické Zálesí</a></li>
    <li><a href="#"><b>D</b>Vodní technické stavby</a></li><li><a href="#"><b>E</b>Vinohradnické stavby</a></li>
    <li><a href="#"><b>F</b>Luční hospodářství</a></li><li><a href="#"><b>G</b>Dolňácko</a></li>
    <li><a href="#"><b>H</b>Horňácko</a></li><li><a href="objekt.html"><b>QR</b>Ukázka objektu</a></li>
   </ul>
   <div class="akce-tl"><a class="btn btn-modra" href="#">Interaktivní mapa</a><a class="btn btn-obrys" href="#">Virtuální prohlídka</a></div>
  </div>
  <div class="mapa odhal">[sem přijde ilustrovaná mapa areálu]</div>
 </div>
</section>
</div>
'''
page('index.html','Muzeum vesnice jihovýchodní Moravy','Skanzen Strážnice – přes 60 lidových staveb, akce pro rodiny i školy.',body)
