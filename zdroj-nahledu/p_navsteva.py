from ikony import ik,I
from sablona import hlava
dny=['Pondělí','Úterý','Středa','Čtvrtek','Pátek','Sobota','Neděle a svátky']
def tab(casy):
    return '<table class="tabulka"><tr><th>Den</th><th>Otevřeno</th><th>Poslední vstup</th></tr>'+''.join(f'<tr><td>{d}</td><td>{c}</td><td>{p}</td></tr>' for d,(c,p) in zip(dny,casy))+'</table>'
kv=[('zavřeno','–')]+[('9.00–16.00','15.00')]*4+[('9.00–17.00','16.00')]*2
le=[('zavřeno','–')]+[('9.00–17.00','16.00')]*6
ceny=[('Dospělí (plné vstupné)','200 Kč'),('Děti do 15 let bez doprovodu dospělého','120 Kč'),('Studenti do 26 let (průkaz, ISIC)','120 Kč'),('Senioři nad 65 let','120 Kč'),('Děti do 6 let (hromadné návštěvy)','50 Kč'),('Školní mládež 6–15 let (programy pro školy)','120 Kč'),('Permanentní vstupenka (10 vstupů)','900 Kč'),('Cizojazyčný výklad (min. 20 osob)','+500 Kč / skupina')]
apr=[('zavřeno','–')]*5+[('9.00–17.00','16.00')]*2
OBD=[('zima1','Leden–březen',[1,2,3],None,'Zavřeno. Areál otevíráme jen při tematických akcích.'),
('duben','Duben',[4],apr,'Otevřeno pouze o víkendech.'),
('jaro','Květen–červen',[5,6],kv,'Prohlídky s průvodcem každou celou hodinu.'),
('leto','Červenec–srpen',[7,8],le,'Hlavní sezona, výklad průvodců ve vybraných objektech.'),
('podzim','Září–říjen',[9,10],kv,'Prohlídky s průvodcem každou celou hodinu.'),
('zima2','Listopad–prosinec',[11,12],None,'Zavřeno. Areál otevíráme jen při tematických akcích.')]
osa=''.join(f'<button type="button" role="tab" class="osa-obd{' zavreno' if t is None else ''}" style="flex:{len(m)}" data-obd="{k}" data-mesice="{','.join(map(str,m))}" aria-selected="false"><b>{n}</b><span class="osa-m">{''.join(f'<i>{x}</i>' for x in m)}</span></button>' for k,n,m,t,_ in OBD)
panely=''.join(f'<div class="osa-panel" data-obd="{k}" role="tabpanel" hidden><p class="osa-pozn">{p}</p>'+(tab(t) if t else '<div class="karta-info zavreno-info"><b>Zavřeno</b><br>Sledujte <a href="akce.html">kalendář akcí</a>, třeba Vánoce na dědině.</div>')+'<p class="pozn">Poslední vstup vždy hodinu před zavírací dobou.</p></div>' for k,n,m,t,p in OBD)
IKC=['osoba','dite','student','senior','mimino','skola','permanentka','jazyk']
S=[('oteviraci-doba','Otevírací doba'),('cenik','Ceník'),('restaurace','Restaurace'),('bezbarierovost','Bezbariérovost'),('kontakt','Kontakt')]
kot=''.join(f'<a href="#{k}">{t}</a>' for k,t in S)
body=f'''
{hlava('Návštěva','Plánujete návštěvu?','Otevírací doba, ceník, restaurace, přístupnost a kontakty na jednom místě. Adresa areálu: Bzenecká 1510, Strážnice.',[
('oteviraci-doba','hodiny','Otevírací doba','kdy nás chcete navštívit','Otevírací doba'),('cenik','vstupenka','Ceník','vstupné a vstup zdarma','Ceník'),
('restaurace','restaurace','Restaurace','tradiční česká jídla','Restaurace'),('bezbarierovost','vozik','Bezbariérovost','WC, parkování, cesty','Bezbariérovost'),('kontakt','telefon','Kontakt','pokladna, objednávky, e-mail','Kontakt')])}
<section class="oddil text" id="oteviraci-doba"><div class="wrap"><div class="odhal"><div class="nadpis-ikona">{ik(I['hodiny'],'ikona')}<h2>Otevírací doba</h2></div>
 <h3 class="osa-nadpis">Kdy nás chcete navštívit?</h3>
 <div class="osa" role="tablist" aria-label="Období">{osa}</div>
 {panely}
 <p>Od května do října prohlídky <b>s průvodcem</b> každou celou hodinu (min. 5 osob, cca 1 h 20 min), nebo <b>bez průvodce</b> ihned po zakoupení vstupenky. V červenci a srpnu výklad průvodců ve vybraných objektech.</p>
</div></div></section>
<section class="oddil text" id="cenik"><div class="wrap"><div class="odhal"><div class="nadpis-ikona">{ik(I['vstupenka'],'ikona')}<h2>Ceník</h2></div>
 <div class="dvoj"><div>{"".join(f'<div class="cena">{ik(I[i])}<span>{a}</span><b>{b}</b></div>' for (a,b),i in zip(ceny,IKC))}
 <p style="font-size:15px;color:var(--seda)">Platí po celou sezonu mimo dny MFF Strážnice. Přijímáme platební karty, hotovost jen v CZK. Pes pouze na vodítku a s náhubkem, do objektů nesmí.</p></div>
 <div class="karta-info"><h3>Vstup zdarma</h3><ul><li>děti do 15 let v doprovodu dospělého (max. 3 děti)</li><li>držitelé průkazů ZTP, ZTP/P</li><li>držitelé karet ICOM, ICOMOS, AMG a dalších</li><li>držitelé karty TOP Cíle Jižní Moravy</li></ul>
 <h3 style="margin:16px 0 8px">Dny vstupu zdarma</h3><ul><li>1. 5. Stavění máje – zahájení sezony</li><li>17. 5. Den muzeí</li><li>13. 9. Dny evropského dědictví</li><li>a další dny projektu MK ČR</li></ul></div></div>
</div></div></section>
<section class="oddil" id="restaurace"><div class="wrap">
 <div class="foto"><img src="img/z/restaurace.jpg" alt="" loading="lazy"></div>
 <div class="odhal"><div class="nadpis-ikona">{ik(I['restaurace'],'ikona')}<h2>Restaurace</h2></div><p>Tradiční česká jídla, catering, oslavy, svatby i firemní večírky. Restaurace pro 80 hostů a hala pro 100 hostů; soukromé akce i mimo sezonu.</p>
 <div class="cena"><span>Květen</span><b>Pá–Ne 10.30–17.30</b></div><div class="cena"><span>Červen–září</span><b>Út–Ne 10.30–17.30</b></div>
 <p>Tel. 608 837 644 · restauraceskanzen@seznam.cz</p></div>
</div></section>
<section class="oddil text" id="bezbarierovost"><div class="wrap"><div class="odhal"><div class="nadpis-ikona">{ik(I['vozik'],'ikona')}<h2>Bezbariérovost</h2></div>
 <p>Pokladny jsou v přízemí a jsou dostupné každému návštěvníkovi. Cesty v areálu jsou mlatové, kamenité nebo travnaté a za deštivého počasí mohou být hůře sjízdné. Objekty jsou pro návštěvníky na vozíku většinou těžko přístupné, proto jim po zakoupení vstupenky nabízíme materiály s fotografiemi interiérů.</p>
 <div class="dvoj"><div class="karta-info"><b>WC</b><br>Bezbariérové WC v hlavní budově i v areálu.</div><div class="karta-info"><b>Parkování</b><br>Vyhrazené stání 100 m od hlavní budovy.</div></div>
</div></div></section>
<section class="oddil text" id="kontakt"><div class="wrap"><div class="odhal"><div class="nadpis-ikona">{ik(I['telefon'],'ikona')}<h2>Kontakt</h2></div>
 <div class="dvoj">
  <div class="karta-info"><h3>Muzeum vesnice jihovýchodní Moravy</h3>Národní ústav lidové kultury<br>Zámek 672, 696 62 Strážnice<br><a href="mailto:skanzen@nulk.cz">skanzen@nulk.cz</a><p style="margin:14px 0 0"><b>Areál:</b> Bzenecká 1510, Strážnice</p><a class="btn btn-modra navigovat" href="https://www.google.com/maps/search/?api=1&amp;query=Muzeum+vesnice+jihov%C3%BDchodn%C3%AD+Moravy%2C+Bzeneck%C3%A1+1510%2C+Str%C3%A1%C5%BEnice" target="_blank" rel="noopener">{ik(I['navigace'])}Navigovat</a></div>
  <div class="karta-info"><h3>Pokladna a objednávky</h3>do 1. května: 518 306 611<br>od 1. května: 518 332 173<br><small>objednávky pro skupiny od 5 osob</small></div>
 </div>
</div></div></section>
'''
page('navsteva.html','Návštěva – otevírací doba, ceník, kontakt','Otevírací doba, ceník vstupného, restaurace, bezbariérovost a kontakty skanzenu Strážnice.',body)
