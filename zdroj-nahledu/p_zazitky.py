from ikony import ik,I
from sablona import hlava
import re,os,html
zb=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'obsah','zazitky')
def md(t):
    t=html.escape(t);t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t);t=re.sub(r'\*(.+?)\*',r'<i>\1</i>',t);t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',t);return t
def plny(k):
    t=re.sub(r'^---.*?---','',open(os.path.join(zb,k+'.md'),encoding='utf8').read(),flags=re.S)
    fot=[os.path.splitext(os.path.basename(u))[0].replace('-scaled','') for u in re.findall(r'uploads/[^)\s"]+',t)]
    fot=list(dict.fromkeys(fot))
    vid=re.findall(r'\{\{video: (\S+)\}\}',t)
    tx=re.split(r'\n## (Fotogalerie|Videopozv)',t)[0]
    out=[]
    for b in [x.strip() for x in tx.split('\n\n') if x.strip()]:
        if b.startswith(('#','!','{{')):continue
        b=re.sub(r'\s*\n\s*','<br>' if '  \n' in b else ' ',b)
        m=re.fullmatch(r'\*\*(.+?)\*\*',b)
        out.append(f'<h3>{md(m.group(1))}</h3>' if m else '<p>'+md(b).replace('&lt;br&gt;','<br>')+'</p>')
    return out,fot,vid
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
def oddil(k,i,t,p,txt,c):
    bloky,fot,vid=plny(k)
    # krátký popisek = začátek původního textu (bez opakování v rozbalené části)
    hl,dl=[],0
    while bloky and (not hl or (dl<300 and len(hl)<2)) and not bloky[0].startswith('<h3'):
        x=bloky.pop(0);hl.append(x);dl+=len(re.sub('<[^>]+>','',x))
    if dl>650:  # dlouhý úvod: zkrátit na pár vět, zbytek do „Chci vědět víc“
        prvni=hl[0][3:-4];vety=re.split(r'(?<=[.!?])\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])',prvni);k1=[]
        while vety and sum(len(v) for v in k1)<330:k1.append(vety.pop(0))
        zb=(['<p>'+' '.join(vety)+'</p>'] if vety else [])+hl[1:]
        hl=['<p>'+' '.join(k1)+'</p>'];bloky=zb+bloky
    zbytek=''.join(bloky)
    tl=''
    if zbytek:
        tl=f'<button type="button" class="btn btn-modra vice-btn" aria-expanded="false" aria-controls="vice-{k}">Chci vědět víc <span aria-hidden="true">↓</span></button>'
    vice=f'<div class="vice" id="vice-{k}" hidden><div class="vice-text">{zbytek}</div></div>' if zbytek else ''
    if vid:
        m=re.search(r'v=([\w-]+)',vid[0]);vidid=m.group(1) if m else ''
        foto=f'<div class="foto video"><iframe src="https://www.youtube-nocookie.com/embed/{vidid}" title="Videopozvánka: {t}" loading="lazy" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>'
    elif len(fot)>1:
        sl=''.join(f'<button type="button" class="slide" data-src="img/z/g/{f}.jpg" aria-label="Zvětšit fotku {n+1} z {len(fot)}"{"" if n==0 else " hidden"}><img src="img/z/g/{f}.jpg" alt="" loading="lazy"></button>' for n,f in enumerate(fot))
        foto=f'<div class="foto karusel {c}">{sl}<button type="button" class="k-sipka vlevo" aria-label="Předchozí fotka">‹</button><button type="button" class="k-sipka vpravo" aria-label="Další fotka">›</button><span class="k-pocet">1 / {len(fot)}</span></div>'
    else:
        foto=f'<div class="foto {c}"><button type="button" class="slide" data-src="img/z/{i}.jpg" aria-label="Zvětšit fotku"><img src="img/z/{i}.jpg" alt="" loading="lazy"></button></div>'
    return f'''<section class="oddil" id="{k}"><div class="wrap">
 {foto}
 <div class="odhal"><div class="nadpis-ikona">{ik(I[i],'ikona')}<h2>{t}</h2></div>{''.join(hl)}{('<div class="odkazy">'+tl+'</div>') if tl else ''}</div>
 {vice}
</div></section>'''
odd=''.join(oddil(*z) for z in Z)
body=f'''
{hlava('Zážitky','Co u nás zažijete','Prohlídky pro rodiny i skupiny, řemesla, zvířata, vinohrady a hliněné stavby. Vyberte si, co vás zajímá.',[(z[0],z[1],z[2],z[3],n) for z,n in zip(Z,kr)])}
{odd}
'''
body+='''<dialog class="lightbox" id="lightbox" aria-label="Fotografie"><button type="button" class="lb-zavrit" aria-label="Zavřít">×</button><button type="button" class="lb-sipka vlevo" aria-label="Předchozí">‹</button><img alt=""><button type="button" class="lb-sipka vpravo" aria-label="Další">›</button><span class="lb-pocet"></span></dialog>
<script>
document.querySelectorAll('.vice-btn').forEach(b=>b.addEventListener('click',()=>{const v=document.getElementById(b.getAttribute('aria-controls')),o=b.getAttribute('aria-expanded')==='true';
 v.hidden=o;b.setAttribute('aria-expanded',!o);b.firstChild.textContent=o?'Chci vědět víc ':'Méně ';b.querySelector('span').textContent=o?'↓':'↑';if(!o)requestAnimationFrame(()=>v.classList.add('otevreno'));else v.classList.remove('otevreno')}));
document.querySelectorAll('.pas-obal').forEach(o=>{const p=o.querySelector('.pas');o.querySelectorAll('.pas-sipka').forEach(s=>s.addEventListener('click',()=>p.scrollBy({left:(s.classList.contains('vlevo')?-1:1)*p.clientWidth*.8,behavior:'smooth'})))});
const lb=document.getElementById('lightbox'),lbi=lb.querySelector('img');let sada=[],ix=0;
function lbUkaz(){lbi.src=sada[ix];lb.querySelector('.lb-pocet').textContent=(ix+1)+' / '+sada.length}
document.querySelectorAll('.karusel').forEach(k=>{const sl=[...k.querySelectorAll('.slide')];let i=0;const ukaz=n=>{i=(n+sl.length)%sl.length;sl.forEach((s,j)=>s.hidden=j!==i);k.querySelector('.k-pocet').textContent=(i+1)+' / '+sl.length};
 k.querySelector('.k-sipka.vlevo').onclick=()=>ukaz(i-1);k.querySelector('.k-sipka.vpravo').onclick=()=>ukaz(i+1);
 let x0=null;k.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});k.addEventListener('touchend',e=>{if(x0===null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>40)ukaz(i+(d>0?-1:1));x0=null})});
document.querySelectorAll('.slide').forEach(f=>f.addEventListener('click',()=>{const vse=[...f.parentElement.querySelectorAll('.slide')];sada=vse.map(x=>x.dataset.src);ix=vse.indexOf(f);lbUkaz();lb.showModal()}));
lb.querySelector('.lb-zavrit').onclick=()=>lb.close();lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});
lb.querySelector('.lb-sipka.vlevo').onclick=()=>{ix=(ix-1+sada.length)%sada.length;lbUkaz()};lb.querySelector('.lb-sipka.vpravo').onclick=()=>{ix=(ix+1)%sada.length;lbUkaz()};
lb.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')lb.querySelector('.lb-sipka.vlevo').click();if(e.key==='ArrowRight')lb.querySelector('.lb-sipka.vpravo').click()});
let tx0=null;lb.addEventListener('touchstart',e=>tx0=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(tx0===null)return;const d=e.changedTouches[0].clientX-tx0;if(Math.abs(d)>50)lb.querySelector(d>0?'.lb-sipka.vlevo':'.lb-sipka.vpravo').click();tx0=null});
</script>'''
page('zazitky.html','Zážitky','Prohlídky, programy pro děti, řemesla, zvířata a vinohradnictví ve skanzenu Strážnice.',body)
