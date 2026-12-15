from ikony import ik,I
Z=[
('prohlidka-s-fanoskem','fanousek','Prohlídka s Fanoškem','pro rodiny s dětmi',
 '<p>Milé děti a rodiče! Připravili jsme pro vás zábavný prohlídkový okruh, ve kterém vás bude doprovázet váš nový kamarád Fanošek. V jeho společnosti se zabaví celá rodina a všichni se dozvíte mnoho nových informací.</p><p class="pozn">Prohlídky probíhají v <b>červenci a srpnu</b>. Pracovní list pro celou rodinu dostanete při koupi plného vstupného nebo s permanentkou u průvodce.</p>','kresba'),
('programy-pro-deti','deti','Programy pro děti','dětská prohlídka pro 1. stupeň',
 '<p>Pro třídní skupiny 1. stupně ZŠ máme připravenu <b>Dětskou prohlídku</b>. Žáci si vyzkouší způsob života vrstevníků v době jejich prababiček: jaké měly děti povinnosti doma, jak pomáhaly v hospodářství, jaká byla školní výuka a jak trávily volný čas.</p><p class="pozn">Skupinu cca 20 osob je potřeba objednat předem.</p>',''),
('tematicke-akce','akce','Tematické akce','po celý rok',
 '<p>V průběhu celého roku se ve skanzenu uskuteční řada tematicky laděných akcí, které představují moravskou vesnici na přelomu 19. a 20. století: způsob života, lidová řemesla, zemědělství i zvyky v daném ročním období. Samostatnou kapitolou je Mezinárodní folklorní festival Strážnice, poslední červnový víkend.</p><p class="pozn">Při tematických akcích s celodenním programem nejsou klasické prohlídky s průvodcem.</p>',''),
('lidova-architektura','architektura','Lidová architektura','přes 60 lidových staveb',
 '<p>Skanzen je rozčleněn do areálů, které představují jednotlivé oblasti Slovácka. Od roku 1981 jsou veřejnosti zpřístupněny areály moravských Kopanic, luhačovického Zálesí, Horňácka, vodních technických staveb, vinohradnický areál a areál lučního hospodářství. Řemeslnou výrobu zastupuje kovárna z Lipova a tkalcovská dílna z Nové Lhoty.</p>',''),
('puvodni-odrudy-plodin','plodiny','Původní odrůdy plodin','pole, sady a předzahrádky',
 '<p>Na polích jsou k vidění brambory, obilí, řepa, kukuřice, dýně nebo technický len. Ve vinohradnickém areálu uvidíte vývoj pěstování vinné révy od doby Karla IV. po současnost. V sadech můžete ochutnat některé odrůdy jablek či hrušek a u domů kvetou tradiční předzahrádky.</p>',''),
('stavebni-postupy','stavba','Stavební postupy','hliněné stavitelství',
 '<p>Hliněné stavitelství patří k nejohroženější skupině historického stavebního fondu na venkově. Díky ojedinělé výstavě Hliněné stavitelství na Moravě poznáte jednotlivé způsoby stavby, technologie a pracovní postupy.</p>',''),
('lidova-remesla-a-tradicni-zemedelstvi','remesla','Lidová řemesla a tradiční zemědělství','ukázky po celou sezonu',
 '<p>Řemesla jsou ve skanzenu k vidění po celou sezonu, například v Podhájském mlýně nebo v areálu vinohradnických staveb. Na akcích uvidíte hrnčířství, tkaní na stavu, výrobu rukavic, pletení košíků nebo výrobu krpců. Představují se zde i Nositelé tradice lidových řemesel.</p>',''),
('historie-a-vyvoj-vinohradnictvi','vinohrad','Historie a vývoj vinohradnictví','lisovny, sklepy a vinohrad',
 '<p>Samostatný vinohradnický areál představuje lisovny a sklepy z Veletin, Vrbice, Prušánek a Blatnice, vývoj pěstování od doby Karla IV. po současnost a různé způsoby vedení révy. Návštěvníkům přibližuje zvláštní atmosféru vinic a vinných búd.</p>',''),
('chov-domacich-zvirat','zvirata','Chov domácích zvířat','husy, kachny, slepice, ovce',
 '<p>Chov domácích zvířat ke slovácké vesnici vždy patřil. Ve skanzenu jsou k vidění husy, kachny a slepice, v ohradách se pasou ovce. Na programech uvidíte koně při práci na poli nebo krávy v zápřahu.</p>',''),
('detektivni-pripad-cyrila-ceresnaka','detektiv','Detektivní případ Cyrila Čerešňáka','pro 8.–9. třídy, SŠ a dospělé',
 '<p>Interaktivní prohlídkový okruh vtáhne návštěvníky do děje: společně s průvodcem řeší detektivní případ na pozadí sociální problematiky jihomoravské vesnice přelomu 19. a 20. století.</p><p class="pozn">Skupina 10–20 osob, nutno objednat předem.</p>',''),
]
mat=''.join(f'<a href="#{k}">{ik(I[i])}<span>{t}<br><small>{p}</small></span></a>' for k,i,t,p,_,_ in Z)
kr=['Fanošek','Pro děti','Tematické akce','Architektura','Plodiny','Stavební postupy','Řemesla','Vinohradnictví','Zvířata','Detektivka']
kot=''.join(f'<a href="#{z[0]}">{n}</a>' for z,n in zip(Z,kr))
odd=''.join(f'''<section class="oddil" id="{k}"><div class="wrap">
 <div class="foto {c}"><img src="img/z/{i}.jpg" alt="" loading="lazy"></div>
 <div class="odhal">{ik(I[i],'ikona')}<h2>{t}</h2>{txt}<div class="odkazy"><a class="btn btn-obrys" href="#">Fotogalerie</a></div></div>
</div></section>''' for k,i,t,p,txt,c in Z)
body=f'''
<section class="stranka-hlava"><div class="wrap"><span class="stitek">Zážitky</span><h1>Co u nás zažijete</h1><p>Prohlídky pro rodiny i skupiny, řemesla, zvířata, vinohrady a hliněné stavby. Vyberte si, co vás zajímá.</p>
<nav class="matice" aria-label="Rozcestník zážitků">{mat}</nav></div></section>
<nav class="kotvy" aria-label="Sekce stránky"><div class="wrap">{kot}</div></nav>
{odd}
'''
page('zazitky.html','Zážitky','Prohlídky, programy pro děti, řemesla, zvířata a vinohradnictví ve skanzenu Strážnice.',body)
