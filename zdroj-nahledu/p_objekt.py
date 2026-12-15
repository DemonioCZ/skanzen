body='''
<section class="objekt-hlava"><div class="wrap">
 <span class="stitek">B · Areál staveb z moravských Kopanic</span>
 <h1>B2 · Roubená stodola z Vyškovce</h1>
 <div class="nastroje"><button class="hlavni" type="button" onclick="cti()"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg> Přečíst nahlas</button><button type="button" onclick="document.querySelector('.text-objektu').style.fontSize='23px'">Větší písmo</button><button type="button">EN · DE · PL</button></div>
</div></section>
<div class="wrap">
 <div class="jste-tady odhal"><div class="mapka"><div class="bod"></div></div><div class="popis"><b>Jste tady.</b> Pokračujte k objektu B3, roubené stodole Martina Michalce.</div></div>
 <div class="text-objektu odhal">
  <h2 style="font-size:26px;margin-bottom:10px">Charakteristika</h2>
  <p>Hospodářský objekt určený ke skladování a mlácení obilí v zimním období. Stodola tvoří vedle domu s chlévní síní základní součást kopaničářské usedlosti, jejichž přítomnost je doložena již v 18. století.</p>
  <p>Dispozice stodoly je dvoudílná, složená z humna a přístodolku. Konstrukce je roubená za využití dřeva místních stromů. Střecha valbová, krytá slaměným doškem.</p>
  <h2 style="font-size:26px;margin:28px 0 10px">Stavební a historický vývoj</h2>
  <p>Přítomnost stodoly, jako druhé základní stavby kopaničářské usedlosti, v širokém měřítku dokládají katastrální mapy z počátku 19. století. Můžeme proto předpokládat, že k jejich rozšíření došlo již v 18. století, hned poté, co se vznikající osídlení Kopanic větší měrou stabilizovalo.</p>
 </div>
 <div class="dalsi"><a href="#"><small>← Předchozí</small><br><b>B11</b> roubená stodola Františka Machaly</a><a href="#" style="text-align:right"><small>Další →</small><br><b>B3</b> roubená stodola Martina Michalce</a></div>
</div>
<script>function cti(){const t=document.querySelector('.text-objektu').innerText;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='cs-CZ';speechSynthesis.speak(u)}</script>
'''
page('objekt.html','B2 Roubená stodola z Vyškovce','Objekt B2 – roubená stodola z Vyškovce, Areál staveb z moravských Kopanic.',body)
