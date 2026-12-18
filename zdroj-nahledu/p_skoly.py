from sablona import hlava
progs=[("fasanky-fasanky-velka-noc-ide-pro-skoly","Fašanky, fašanky, Velká noc ide","březen · velikonoční zvyky","rezervace od 16. 2."),
("abeceda-remesel-program-pro-skoly","Abeceda řemesel","květen · tradiční řemesla","připravujeme"),
("podzim-na-dedine-program-pro-skoly","Podzim na dědině","září · podzimní práce na vsi","připravujeme"),
("radujme-se-veselme-se-program-pro-skoly","Radujme se, veselme se...","listopad–prosinec · od adventu do Tří králů","připravujeme")]
pl=''.join(f'<a class="program odhal" href="akce.html"><img src="img/{s}.jpg" alt="" loading="lazy"><div><h3 style="font-size:19px">{t}</h3><span style="font-size:14px;color:#5b5b5b">{d}</span></div><span class="stav">{st}</span></a>' for s,t,d,st in progs)
body=f'''
{hlava('Pro mateřské a základní školy','Programy pro školní výpravy','Čtyři sezonní programy pro MŠ (pondělí) a ZŠ 1.–5. třídy (ostatní dny). Rezervace výhradně online v systému Reenio.',[
('rezervace','kalendar','Rezervace','odpočet do spuštění','Rezervace'),('podminky','pravidla','Podmínky','skupiny, časy, vstupné','Podmínky'),('programy','seznam','Programy v roce','čtyři sezonní programy','Programy')])}
<section class="skoly oddil-kotva" id="rezervace" style="margin:0"><div class="wrap">
 <div class="odhal"><span class="stitek">Nejbližší program</span><h2>Fašanky, fašanky, Velká noc ide</h2><p style="font-size:18px;max-width:44ch">Masopustní tradice na Slovácku od začátku půstu do Velikonoc: tanec s medvědem, vynášení smrtky, pletení pomlázek a malování kraslic.</p><a class="btn btn-bila" href="https://www.youtube.com/watch?v=sRJc3hKBPMw">Video-návod k rezervaci</a></div>
 <div class="odpocet odhal">
  <div class="radek"><span class="cislo" data-odpocet="2027-02-16T13:00:00">–</span><span style="font-size:18px;font-weight:600">dní do spuštění<br>rezervace</span></div>
  <ol class="kroky"><li><b class="n">1</b><span><b>Už teď</b> si založte účet v Reeniu.</span></li><li><b class="n">2</b><span>16. 2. ve 13:00 rezervujte čas. Místa bývají pryč za pár minut.</span></li></ol>
  <a class="btn btn-modra" href="https://nulk.reenio.cz/cs/account/register">Založit účet v Reeniu</a><span class="btn" aria-disabled="true">Rezervovat od 16. 2.</span>
 </div></div></section>
<section class="sekce oddil-kotva" id="podminky"><div class="wrap">
 <h2 class="odhal" style="margin-bottom:24px">Podmínky</h2>
 <div class="fakta ctyri odhal">
  <div class="fakt"><small>Délka programu</small><b>cca 120 min</b></div><div class="fakt"><small>Vstupy</small><b>8:00–13:00 à 15 min</b></div>
  <div class="fakt"><small>Skupina</small><b>max. 30 osob</b></div><div class="fakt"><small>Na jednu školu</small><b>max. 2 časy</b></div>
 </div>
 <p class="odhal" style="max-width:70ch">Platba na místě před vstupem: děti do 6 let 50 Kč, školní mládež 6–15 let 120 Kč, pedagogický doprovod 2 osoby zdarma. Ideální velikost skupiny je do 20 dětí, větším skupinám kvůli velikosti objektů vstup neumožníme.</p>
 </div></section>
<section class="sekce oddil-kotva" id="programy" style="padding-top:0"><div class="wrap">
 <h2 class="odhal" style="margin:0 0 20px">Programy v průběhu roku</h2>
 <div class="seznam-programu">{pl}</div>
</div></section>
'''
page('skoly.html','Programy pro školy','Školní programy ve skanzenu Strážnice pro MŠ a ZŠ – rezervace přes Reenio.',body)
