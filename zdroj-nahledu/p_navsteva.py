from ikony import ik,I
dny=['Pondělí','Úterý','Středa','Čtvrtek','Pátek','Sobota','Neděle a svátky']
def tab(casy):
    return '<table class="tabulka"><tr><th>Den</th><th>Otevřeno</th><th>Poslední vstup</th></tr>'+''.join(f'<tr><td>{d}</td><td>{c}</td><td>{p}</td></tr>' for d,(c,p) in zip(dny,casy))+'</table>'
kv=[('zavřeno','–')]+[('9.00–16.00','15.00')]*4+[('9.00–17.00','16.00')]*2
le=[('zavřeno','–')]+[('9.00–17.00','16.00')]*6
ceny=[('Dospělí (plné vstupné)','200 Kč'),('Děti do 15 let bez doprovodu dospělého','120 Kč'),('Studenti do 26 let (průkaz, ISIC)','120 Kč'),('Senioři nad 65 let','120 Kč'),('Děti do 6 let (hromadné návštěvy)','50 Kč'),('Školní mládež 6–15 let (programy pro školy)','120 Kč'),('Permanentní vstupenka (10 vstupů)','900 Kč'),('Cizojazyčný výklad (min. 20 osob)','+500 Kč / skupina')]
S=[('oteviraci-doba','Otevírací doba'),('cenik','Ceník'),('restaurace','Restaurace'),('bezbarierovost','Bezbariérovost'),('kontakt','Kontakt')]
kot=''.join(f'<a href="#{k}">{t}</a>' for k,t in S)
body=f'''
<section class="stranka-hlava"><div class="wrap"><span class="stitek">Návštěva</span><h1>Plánujete návštěvu?</h1><p>Otevírací doba, ceník, restaurace, přístupnost a kontakty na jednom místě. Adresa areálu: Bzenecká 1510, Strážnice.</p></div></section>
<nav class="kotvy" aria-label="Sekce stránky"><div class="wrap">{kot}</div></nav>
<section class="oddil text" id="oteviraci-doba"><div class="wrap"><div class="odhal"><h2>Otevírací doba</h2>
 <div class="dvoj" style="margin:8px 0 24px">
  <div class="karta-info"><b>Listopad–březen</b><br>zavřeno mimo tematické akce</div>
  <div class="karta-info"><b>Duben</b><br>pouze víkendy 9–17 h, poslední vstup v 16 h</div>
 </div>
 <div class="dvoj"><div><h3 style="margin-bottom:8px">Květen, červen, září, říjen</h3>{tab(kv)}</div><div><h3 style="margin-bottom:8px">Červenec, srpen</h3>{tab(le)}</div></div>
 <p>Od května do října prohlídky <b>s průvodcem</b> každou celou hodinu (min. 5 osob, cca 1 h 20 min), nebo <b>bez průvodce</b> ihned po zakoupení vstupenky. V červenci a srpnu výklad průvodců ve vybraných objektech.</p>
 <p class="pozn">Poslední vstup vždy hodinu před zavírací dobou.</p>
</div></div></section>
<section class="oddil text" id="cenik"><div class="wrap"><div class="odhal"><h2>Ceník</h2>
 <div class="dvoj"><div>{"".join(f'<div class="cena"><span>{a}</span><b>{b}</b></div>' for a,b in ceny)}
 <p style="font-size:15px;color:var(--seda)">Platí po celou sezonu mimo dny MFF Strážnice. Přijímáme platební karty, hotovost jen v CZK. Pes pouze na vodítku a s náhubkem, do objektů nesmí.</p></div>
 <div class="karta-info"><h3>Vstup zdarma</h3><ul><li>děti do 15 let v doprovodu dospělého (max. 3 děti)</li><li>držitelé průkazů ZTP, ZTP/P</li><li>držitelé karet ICOM, ICOMOS, AMG a dalších</li><li>držitelé karty TOP Cíle Jižní Moravy</li></ul>
 <h3 style="margin:16px 0 8px">Dny vstupu zdarma</h3><ul><li>1. 5. Stavění máje – zahájení sezony</li><li>17. 5. Den muzeí</li><li>13. 9. Dny evropského dědictví</li><li>a další dny projektu MK ČR</li></ul></div></div>
</div></div></section>
<section class="oddil" id="restaurace"><div class="wrap">
 <div class="foto"><img src="img/z/restaurace.jpg" alt="" loading="lazy"></div>
 <div class="odhal"><h2>Restaurace</h2><p>Tradiční česká jídla, catering, oslavy, svatby i firemní večírky. Restaurace pro 80 hostů a hala pro 100 hostů; soukromé akce i mimo sezonu.</p>
 <div class="cena"><span>Květen</span><b>Pá–Ne 10.30–17.30</b></div><div class="cena"><span>Červen–září</span><b>Út–Ne 10.30–17.30</b></div>
 <p>Tel. 608 837 644 · restauraceskanzen@seznam.cz</p></div>
</div></section>
<section class="oddil text" id="bezbarierovost"><div class="wrap"><div class="odhal"><h2>Bezbariérovost</h2>
 <p>Pokladny jsou v přízemí a jsou dostupné každému návštěvníkovi. Cesty v areálu jsou mlatové, kamenité nebo travnaté a za deštivého počasí mohou být hůře sjízdné. Objekty jsou pro návštěvníky na vozíku většinou těžko přístupné, proto jim po zakoupení vstupenky nabízíme materiály s fotografiemi interiérů.</p>
 <div class="dvoj"><div class="karta-info"><b>WC</b><br>Bezbariérové WC v hlavní budově i v areálu.</div><div class="karta-info"><b>Parkování</b><br>Vyhrazené stání 100 m od hlavní budovy.</div></div>
</div></div></section>
<section class="oddil text" id="kontakt"><div class="wrap"><div class="odhal"><h2>Kontakt</h2>
 <div class="dvoj">
  <div class="karta-info"><h3>Muzeum vesnice jihovýchodní Moravy</h3>Národní ústav lidové kultury<br>Zámek 672, 696 62 Strážnice<br><a href="mailto:skanzen@nulk.cz">skanzen@nulk.cz</a></div>
  <div class="karta-info"><h3>Pokladna a objednávky</h3>do 1. května: 518 306 611<br>od 1. května: 518 332 173<br><small>objednávky pro skupiny od 5 osob</small></div>
 </div>
</div></div></section>
'''
page('navsteva.html','Návštěva – otevírací doba, ceník, kontakt','Otevírací doba, ceník vstupného, restaurace, bezbariérovost a kontakty skanzenu Strážnice.',body)
