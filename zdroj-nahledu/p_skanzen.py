import re,os,html
from ikony import ik,I
t=open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'obsah','historie.md'),encoding='utf8').read()
kap=[]
roky={'Muzea v přírodě v českých zemích':'1895–1972','Příprava projektu výstavby areálu':'1968–1973','Výstavba areálu':'1973–1981','Prezentace MVJVM veřejnosti':'od 1981'}
for h in re.split(r'\n## ',t)[1:]:
    n,_,b=h.partition('\n')
    if n.strip()=='Rychlé odkazy':continue
    ps=[html.escape(p.strip()) for p in b.strip().split('\n\n') if p.strip()]
    prvni=re.split(r'(?<=\.)\s',ps[0])[0]
    kap.append(f'<li><span class="stitek">{roky.get(n.strip(),"")}</span><b style="font-size:20px">{n.strip()}</b><p style="margin:6px 0 0">{prvni}</p><details class="cely"><summary>Celý text kapitoly</summary>{"".join("<p>"+p+"</p>" for p in ps)}</details></li>')
S=[('o-skanzenu','info','O skanzenu','muzeum v přírodě od roku 1981'),('historie','historie','Historie','jak muzeum vznikalo'),('vystavy','vystava','Výstavy a expozice','hliněné stavitelství na Moravě')]
mat=''.join(f'<a href="#{k}">{ik(I[i])}<span>{t}<br><small>{p}</small></span></a>' for k,i,t,p in S)
kot=''.join(f'<a href="#{k}">{t}</a>' for k,i,t,p in S)
body=f'''
<section class="stranka-hlava"><div class="wrap"><span class="stitek">Skanzen</span><h1>Muzeum vesnice jihovýchodní Moravy</h1><p>Přes 60 lidových staveb ze Slovácka na 16 hektarech. Muzeum spravuje Národní ústav lidové kultury.</p>
<nav class="matice tri" aria-label="Rozcestník">{mat}</nav></div></section>
<nav class="kotvy" aria-label="Sekce stránky"><div class="wrap">{kot}</div></nav>
<section class="oddil" id="o-skanzenu"><div class="wrap">
 <div class="foto"><img src="img/z/architektura.jpg" alt="" loading="lazy"></div>
 <div class="odhal">{ik(I['info'],'ikona')}<h2>O skanzenu</h2>
 <p>Na počátku 20. století se objevují první snahy o vybudování národopisného muzea v přírodě na jihovýchodní Moravě. Teprve v roce 1973 se začíná s výstavbou muzea ve Strážnici. Skanzen je rozčleněn do areálů představujících jednotlivé regiony Slovácka a od roku 1981 je zpřístupněn veřejnosti.</p>
 <p>Expozice ve vybraných objektech seznamují se způsobem života a bydlení lidu v horských oblastech Slovácka i v úrodném Pomoraví. Ukázka vinohradnických staveb s vinohradem je jedinou expozicí svého druhu u nás. Vstupní budova pochází z roku 1612; původně zde byl panský pivovar.</p>
 <div class="odkazy"><a class="btn btn-obrys" href="https://www.youtube.com/watch?v=MOU4cXIGI7c">Videopozvánky do skanzenu</a></div></div>
</div></section>
<section class="oddil text" id="historie"><div class="wrap"><div class="odhal">{ik(I['historie'],'ikona')}<h2>Historie</h2>
 <p>Výstavba muzea ve Strážnici systematicky navazuje na celou řadu starších aktivit regionálního významu. Příběh ve čtyřech kapitolách:</p>
 <ol class="kapitoly">{"".join(kap)}</ol></div></div></section>
<section class="oddil" id="vystavy"><div class="wrap">
 <div class="foto"><img src="img/z/vystava1.jpg" alt="" loading="lazy"></div>
 <div class="odhal">{ik(I['vystava'],'ikona')}<h2>Výstavy a expozice</h2>
 <p><b>Hliněné stavitelství na Moravě.</b> Hliněné stavitelství patří k nejohroženější skupině historického stavebního fondu na venkově a je významným svědectvím o životě minulých generací. Ojedinělá výstava představuje jednotlivé způsoby stavby, technologie a pracovní postupy.</p>
 <div class="dvoj" style="gap:12px;margin-top:16px"><img src="img/z/vystava2.jpg" alt="" style="border-radius:12px;aspect-ratio:4/3;object-fit:cover"><img src="img/z/vystava3.jpg" alt="" style="border-radius:12px;aspect-ratio:4/3;object-fit:cover"></div></div>
</div></section>
'''
page('skanzen.html','O skanzenu','O Muzeu vesnice jihovýchodní Moravy ve Strážnici, jeho historii a výstavách.',body)
