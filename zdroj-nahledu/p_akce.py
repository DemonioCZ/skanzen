roky=['2026','2025','2024','2023']
gal=''.join(f'<div class="galerie" data-rok="{r}"{"" if r=="2026" else " hidden"}>'+''.join(f'<img src="img/galerie/pout-{r}-{i}.jpg" alt="Pouť ve skanzenu {r}, foto {i}" loading="lazy">' for i in range(1,7))+'</div>' for r in roky)
btn=''.join(f'<button type="button" aria-pressed="{"true" if r=="2026" else "false"}" onclick="rok(\'{r}\',this)">{r}</button>' for r in roky)
body=f'''
<div class="detail-hero"><img src="img/pout-ve-skanzenu.jpg" alt="Historický kolotoč na pouti ve skanzenu"></div>
<div class="wrap">
 <div class="detail">
  <div class="odhal">
   <span class="stitek">Akce pro veřejnost</span>
   <h1>Pouť ve skanzenu</h1>
   <div class="fakta"><div class="fakt"><small>Kdy</small><b>sobota 15. 8. 2026</b></div><div class="fakt"><small>Čas</small><b>9:00–17:00</b></div></div>
   <p>Návštěvníci se mohou těšit na nejrůznější aktivity, při kterých se zabaví děti i dospělí. <b>Ve 12:30 vás kouzelník vtáhne do světa neuvěřitelných triků</b>, překvapení a kouzel.</p>
   <p>Pravou pouťovou atmosféru doplní historické kolotoče a atrakce i pro ty nejodvážnější. Potkáte také siláky v ringu, baletku na laně nebo věštkyni. Na stanovištích čekají na děti úkoly a drobná odměna.</p>
   <p>Součástí poutě je jarmark s výborným jídlem i pitím a stánky s lákavým zbožím. Poslední vstup v 16:00.</p>
  </div>
  <aside class="bocni odhal">
   <div class="box"><h3 style="font-size:19px;margin-bottom:12px">Vstupné</h3><p style="margin:0 0 14px;font-size:15px">Dospělí 200 Kč, děti, studenti a senioři 120 Kč, děti do 6 let 50 Kč.</p><a class="btn btn-modra" href="#">Ceník a otevírací doba</a></div>
   <div class="box plakat"><img src="img/pout-ve-skanzenu.jpg" alt=""><div><b>Plakát akce</b><br><a href="#">Stáhnout PDF</a></div></div>
   <a class="btn btn-obrys" href="#">Přidat do kalendáře</a>
  </aside>
 </div>
 <section style="padding:24px 0 80px" class="odhal">
  <span class="stitek">Fotogalerie</span>
  <h2 style="margin:8px 0 20px">Jak to vypadalo v minulých letech</h2>
  <div class="roky" role="group" aria-label="Ročník">{btn}</div>
  {gal}
 </section>
</div>
<script>function rok(r,b){{document.querySelectorAll('.galerie').forEach(g=>g.hidden=g.dataset.rok!==r);document.querySelectorAll('.roky button').forEach(x=>x.setAttribute('aria-pressed',x===b))}}</script>
'''
page('akce.html','Pouť ve skanzenu','Pouť ve skanzenu Strážnice – kolotoče, kouzelník, jarmark.',body)
