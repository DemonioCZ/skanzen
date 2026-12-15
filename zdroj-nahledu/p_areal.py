import json,re,os,html
base=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'obsah')
O=json.load(open(os.path.join(base,'objekty.json'),encoding='utf8'))
K=json.load(open(os.path.join(base,'kruhy.json')))
def md(t):
    t=html.escape(t);t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t);t=re.sub(r'\*(.+?)\*',r'<i>\1</i>',t);t=re.sub(r'\[(.+?)\]\(.+?\)',r'\1',t);return t
def cti(slug):
    return re.sub(r'^---.*?---','',open(os.path.join(base,'areal',slug+'.md'),encoding='utf8').read(),flags=re.S)
OKR={'A':('vstupni-budova-do-arealu','Vstupní budova','Vstupní budova do areálu MVJVM'),
 'B':('areal-staveb-z-moravskych-kopanic','Moravské Kopanice','Areál staveb z moravských Kopanic'),
 'C':('areal-staveb-z-luhacovickeho-zalesi','Luhačovické Zálesí','Areál staveb z luhačovického Zálesí'),
 'D':('areal-vodnich-technickych-staveb','Vodní technické stavby','Areál vodních technických staveb'),
 'E':('areal-vinohradnickych-staveb','Vinohradnické stavby','Areál vinohradnických staveb'),
 'F':('areal-lucniho-hospodarstvi','Luční hospodářství','Areál lučního hospodářství'),
 'G':('areal-staveb-z-dolnacka','Dolňácko','Areál staveb z Dolňácka'),
 'H':('areal-staveb-z-hornacka','Horňácko','Areál staveb z Horňácka')}
# texty oblastí
for k,(slug,kr,naz) in OKR.items():
    t=cti(slug).split('**Realizované stavby**')[0].split('{{galerie}}')[0]
    ps=[re.sub(r'\s*\n\s*',' ',p).strip() for p in t.split('\n\n')]
    ps=[p for p in ps if p and not p.startswith(('#','!','[','<','- ['))]
    OKR[k]=dict(pismeno=k,slug=slug,kratce=kr,nazev=naz,text=''.join('<p>'+md(p)+'</p>' for p in ps))
# texty objektů
OB={}
for o in O:
    slug=o['url'].strip('/').split('/')[-1]
    t=cti(slug);radky=[]
    bloky=[b.strip() for b in t.split('\n\n') if b.strip()]
    for i,b in enumerate(bloky):
        b=re.sub(r'\s*\n\s*',' ',b)
        if i==0 and b.startswith('- '):continue
        if 'doplnit' in b or b.startswith(('#','!','{{')):continue
        m=re.fullmatch(r'\*\*(.+?)\*\*:?',b)
        if m: radky.append(('h',m.group(1)));continue
        if b.startswith('- '):
            b=b[2:]
            if len(b)<70 and i==len(bloky)-1:continue
            b=b[:1].upper()+b[1:]
        if b.rstrip(':')=='Zajímavost':radky.append(('h','Zajímavost'));continue
        radky.append(('p',b))
    while radky and radky[-1][0]=='h':radky.pop()
    txt=''.join(f'<h2>{md(v)}</h2>' if k=='h' else f'<p>{md(v)}</p>' for k,v in radky)
    prvni=next((v for k,v in radky if k=='p'),'')
    perex=re.sub(r'\*','',prvni);perex=(perex[:200].rsplit(' ',1)[0]+'…') if len(perex)>200 else perex
    OB[slug]=dict(kod=o['kod'],nazev=o['nazev'][:1].upper()+o['nazev'][1:],okrsek=o['okrsek'],slug=slug,text=txt,perex=html.escape(perex),poz=[])
# štítky na mapách oblastí -> objekty
POR={'B':['B9','B7','B5','B6','B2','B3','B11'],'C':['A','C7','C6','C13','C3','C14','C2','C5','C16','C4','C15','C1'],'D':['D5','D4','D3','D2'],
 'E':['E5','E3','E2','E1','E20','E21','E22','E24','E4','E23','E25','E9a','E7','E8','E11','E19','E9b','E9','E10','E12','E14','E15','E16','E17','E18','E13'],
 'F':['F14','F4','F5','F7','F2','F3','F6','F13','F12','F10','F8','F9'],'H':['H12a','H11','H4','H5','H14','H13','H12b','H1']}
def kslug(k):
    if k in('B5','B6','B7'):return 'objekty-b5-6-7'
    if k in('H12a','H12b'):return 'objekty-h12-b'
    if re.fullmatch(r'F([2-9]|1[0-3])',k):return 'objekt-f2'
    s='objekt-'+k.lower();return s if s in OB else None
BODY={}
VEL={}
for ok,kody in POR.items():
    f='areal-'+ok.lower()+'.png';W=2835;H={'b':4601,'c':3983,'d':4052,'e':1919,'f':4104,'h':1875}[ok.lower()]
    VEL[ok]=(W,H)
    for (x,y,z),kod in zip(K[f],kody):
        s=kslug(kod)
        if not s:continue
        BODY.setdefault(ok,[]).append(dict(kod=kod,slug=s,x=round(x/W*100,2),y=round(y/H*100,2),r=round(z/W*100*0.62,2)))
        OB[s]['poz'].append((ok,x/W*100,y/H*100))
def objurl(s):return f'areal/{s}/'
# --- stránka areal.html ---
ovaly={'A':(95,520,62,78),'B':(370,575,92,195),'C':(555,535,100,160),'D':(715,680,150,78),'E':(1140,560,270,185),'F':(1585,525,130,225),'H':(1195,255,215,105)}
svg=''.join(f'<a href="#oblast-{k.lower()}" class="ovl" data-ok="{k}" aria-label="{OKR[k]["nazev"]}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></a>' for k,(cx,cy,rx,ry) in ovaly.items())
karty=''.join(f'<a class="okr-karta" href="#oblast-{k.lower()}" data-ok="{k}"><b>{k}</b><span>{v["kratce"]}<small>{(str(sum(1 for o in OB.values() if o["okrsek"]==k))+" objektů") if k!="A" else "pokladny a zázemí"}</small></span></a>' for k,v in OKR.items())
data={}
for k,v in OKR.items():
    obj=[o for o in OB.values() if o['okrsek']==k]
    seznam=''.join(f'<li><a href="{objurl(o["slug"])}" data-slug="{o["slug"]}"><b>{html.escape(o["kod"])}</b><span>{html.escape(o["nazev"])}</span></a></li>' for o in obj)
    body=''
    if k in BODY:
        W,H=VEL[k]
        body=f'<div class="mapa-oblasti" style="aspect-ratio:{W}/{H}"><img src="img/mapa/areal-{k.lower()}.png" alt="Mapa: {v["nazev"]}">'+''.join(f'<a class="bod-obj" href="{objurl(b["slug"])}" data-slug="{b["slug"]}" style="left:{b["x"]}%;top:{b["y"]}%;width:{b["r"]*2}%" aria-label="{b["kod"]}: {html.escape(OB[b["slug"]]["nazev"])}"></a>' for b in BODY[k])+'</div>'
    else:
        body='<div class="mapa-oblasti prazdna"><p>Podrobná mapa této oblasti zatím není k dispozici.</p></div>'
    data[k]=dict(nazev=v['nazev'],text=v['text'],seznam=seznam,mapa=body,pocet=len(obj),url='/areal/'+v['slug']+'/')
tips={s:dict(kod=o['kod'],nazev=o['nazev'],perex=o['perex']) for s,o in OB.items()}
J=json.dumps(dict(ok=data,tip=tips),ensure_ascii=False).replace('</','<\\/')
body=f'''
<section class="stranka-hlava"><div class="wrap"><span class="stitek">Areál</span><h1>Mapa skanzenu</h1><p>Přes 60 lidových staveb v osmi oblastech. Vyberte oblast na mapě nebo v seznamu.</p>
 <div class="akce-tl" style="position:relative;z-index:1;margin-top:20px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-obrys" href="https://straznice.panopro.cz/">Virtuální prohlídka</a></div></div></section>
<section class="sekce" style="padding-top:40px"><div class="wrap">
 <div class="mapa-cela"><img src="img/mapa/skanzen-straznice-mapa.png" alt="Ilustrovaná mapa Muzea vesnice jihovýchodní Moravy"><svg viewBox="0 0 1772 827" aria-label="Oblasti areálu">{svg}</svg><div class="mapa-tip" id="mapa-tip" hidden></div></div>
 <nav class="okr-karty" aria-label="Oblasti areálu">{karty}</nav>
 <div class="oblast" id="oblast" hidden>
  <div class="oblast-text"><span class="stitek" id="o-pismeno"></span><h2 id="o-nazev"></h2><div id="o-text"></div><h3 style="margin:24px 0 10px">Objekty v oblasti</h3><ul class="obj-seznam" id="o-seznam"></ul></div>
  <div class="oblast-mapa" id="o-mapa"></div>
 </div>
</div></section>
<div class="obj-tip" id="obj-tip" hidden></div>
<script>
const AR={J};
const oblast=document.getElementById('oblast'),tip=document.getElementById('obj-tip'),mtip=document.getElementById('mapa-tip');
function ukazOk(k,posun){{const d=AR.ok[k];if(!d){{oblast.hidden=true;return}}oblast.hidden=false;
 document.getElementById('o-pismeno').textContent='Oblast '+k+' · '+d.pocet+' objektů';document.getElementById('o-nazev').textContent=d.nazev;
 document.getElementById('o-text').innerHTML=d.text;document.getElementById('o-seznam').innerHTML=d.seznam||'<li>V této oblasti nejsou samostatně popsané objekty.</li>';document.getElementById('o-mapa').innerHTML=d.mapa;
 document.querySelectorAll('[data-ok]').forEach(e=>e.classList.toggle('aktivni',e.dataset.ok===k));
 vazby();if(posun)oblast.scrollIntoView({{behavior:'smooth',block:'start'}})}}
function vazby(){{document.querySelectorAll('#oblast [data-slug]').forEach(el=>{{
 el.addEventListener('mouseenter',()=>{{zvyrazni(el.dataset.slug,true);if(el.classList.contains('bod-obj'))ukazTip(el)}});
 el.addEventListener('mouseleave',()=>{{zvyrazni(el.dataset.slug,false);tip.hidden=true}});
 el.addEventListener('focus',()=>{{zvyrazni(el.dataset.slug,true);if(el.classList.contains('bod-obj'))ukazTip(el)}});el.addEventListener('blur',()=>{{zvyrazni(el.dataset.slug,false);tip.hidden=true}})}})}}
function zvyrazni(s,on){{document.querySelectorAll('#oblast [data-slug="'+s+'"]').forEach(e=>e.classList.toggle('nad',on))}}
function ukazTip(el){{const t=AR.tip[el.dataset.slug];if(!t||!matchMedia('(hover:hover)').matches)return;
 tip.innerHTML='<b>'+t.kod+' · '+t.nazev+'</b><p>'+(t.perex||'Text připravujeme.')+'</p><small>Klikněte pro celý text</small>';tip.hidden=false;
 const r=el.getBoundingClientRect(),w=tip.offsetWidth,h=tip.offsetHeight;let x=r.right+12,y=r.top+r.height/2-h/2;if(x+w>innerWidth-12)x=r.left-w-12;
 tip.style.left=Math.max(12,x)+'px';tip.style.top=Math.max(12,Math.min(innerHeight-h-12,y))+'px'}}
document.querySelectorAll('.ovl,.okr-karta').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();history.pushState(null,'','#oblast-'+a.dataset.ok.toLowerCase());ukazOk(a.dataset.ok,true)}}));
document.querySelectorAll('.ovl').forEach(a=>{{a.addEventListener('mouseenter',()=>{{const d=AR.ok[a.dataset.ok];mtip.innerHTML='<b>'+a.dataset.ok+'</b> '+d.nazev+' <small>· '+d.pocet+' objektů</small>';mtip.hidden=false;const b=a.getBBox(),s=a.ownerSVGElement.getBoundingClientRect().width/1772;mtip.style.left=(b.x+b.width/2)*s+'px';mtip.style.top=b.y*s+'px'}});a.addEventListener('mouseleave',()=>mtip.hidden=true)}});
addEventListener('popstate',()=>ukazOk((location.hash.match(/oblast-(\\w)/)||[])[1]?.toUpperCase(),false));
const h=(location.hash.match(/oblast-(\\w)/)||[])[1];if(h)ukazOk(h.toUpperCase(),false);
</script>
'''
page('areal.html','Areál a mapa','Interaktivní mapa skanzenu Strážnice – oblasti areálu a popisy lidových staveb.',body)
# --- stránky objektů (zachovaná URL /areal/objekt-xx/) ---
porad=list(OB.values())
for i,o in enumerate(porad):
    ok=OKR[o['okrsek']] if o['okrsek'] in OKR else None
    pr=porad[i-1];dl=porad[(i+1)%len(porad)]
    jt=''
    if o['poz']:
        p=o['poz'][0];W,H=VEL[p[0]]
        jt=f'<div class="jste-tady2 odhal"><div class="mapka2" style="aspect-ratio:{W}/{H}"><img src="img/mapa/areal-{p[0].lower()}.png" alt="">'+''.join(f'<span class="tecka-zde" style="left:{q[1]:.2f}%;top:{q[2]:.2f}%"></span>' for q in o['poz'])+f'</div><div class="popis"><b>Jste tady.</b> {o["kod"]} v oblasti {ok["kratce"] if ok else ""}. <a href="areal.html#oblast-{o["okrsek"].lower()}">Celá mapa oblasti</a></div></div>'
    txt=o['text'] or '<p>Text k tomuto objektu připravujeme.</p>'
    b=f'''
<section class="objekt-hlava"><div class="wrap">
 <span class="stitek">{o["okrsek"]} · {ok["nazev"] if ok else "Mimo oblasti"}</span>
 <h1>{html.escape(o["kod"])} · {html.escape(o["nazev"])}</h1>
 <div class="nastroje"><button class="hlavni" type="button" onclick="cti()"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg> Přečíst nahlas</button><button type="button" onclick="document.querySelector('.text-objektu').style.fontSize='23px'">Větší písmo</button><button type="button">EN · DE · PL</button></div>
</div></section>
<div class="wrap">
 {jt}
 <div class="text-objektu odhal">{txt}</div>
 <div class="dalsi"><a href="{objurl(pr["slug"])}"><small>← Předchozí</small><br><b>{html.escape(pr["kod"])}</b> {html.escape(pr["nazev"])}</a><a href="{objurl(dl["slug"])}" style="text-align:right"><small>Další →</small><br><b>{html.escape(dl["kod"])}</b> {html.escape(dl["nazev"])}</a></div>
</div>
<script>function cti(){{const t=document.querySelector('.text-objektu').innerText;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='cs-CZ';speechSynthesis.speak(u)}}</script>
'''
    page(f'areal/{o["slug"]}/index.html',f'{o["kod"]} {o["nazev"]}',f'Objekt {o["kod"]} – {o["nazev"]}, Muzeum vesnice jihovýchodní Moravy ve Strážnici.',b,base='../../')
print(len(porad),'objektů',{k:len(v) for k,v in BODY.items()})
