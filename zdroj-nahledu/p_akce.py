import json,re,os,datetime,html
base=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'obsah')
A=json.load(open(os.path.join(base,'akce.json'),encoding='utf8'))
DNY=['pondělí','úterý','středa','čtvrtek','pátek','sobota','neděle']
MES=['ledna','února','března','dubna','května','června','července','srpna','září','října','listopadu','prosince']
MESN=['Leden','Únor','Březen','Duben','Květen','Červen','Červenec','Srpen','Září','Říjen','Listopad','Prosinec']
MESK=['led','úno','bře','dub','kvě','čvn','čvc','srp','zář','říj','lis','pro']
def d27(s):
    d=datetime.date.fromisoformat(s);return d.replace(year=d.year+1)  # ukázková sezona 2027
def md2h(t):
    t=html.escape(t);t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t);t=re.sub(r'\*(.+?)\*',r'\1',t);t=re.sub(r'\[(.+?)\]\(.+?\)',r'\1',t);return t
E=[]
for a in A:
    slug=os.path.basename(a['soubor'])[:-3]
    txt=open(os.path.join(base,'akce',slug+'.md'),encoding='utf8').read()
    txt=re.sub(r'^---.*?---','',txt,flags=re.S).split('\n## ')[0]
    ps=[re.sub(r'\s*\n\s*',' ',p).strip() for p in txt.split('\n\n')]
    ps=[p for p in ps if p and not p.startswith(('!','[**','- ')) and 'emoji' not in p][:3]
    od=d27(a['datum_od']);do=d27(a['datum_do']) if a.get('datum_do') else None
    skoly=('pro-skoly' in slug) or ('program-pro-skoly' in slug)
    if do and do!=od: kdy=f"{od.day}.–{do.day}. {od.month}. {od.year}" if od.month==do.month else f"{od.day}. {od.month}. – {do.day}. {do.month}. {od.year}"
    else: kdy=f"{DNY[od.weekday()]} {od.day}. {od.month}. {od.year}"
    cas='vstupy 8:00–13:00' if skoly else ('program 14:00–17:00' if 'maje' in slug else ('celý víkend' if 'festival' in slug else '9:00–17:00'))
    vstup='objednané skupiny' if skoly else ('zdarma' if 'maje' in slug else ('vlastní ceník festivalu' if 'festival' in slug else 'běžné vstupné'))
    nazev=a['nazev'].replace(' - pořad pro školy','').replace(' - program pro školy','')
    E.append(dict(slug=slug,nazev=nazev,skoly=skoly,od=od.isoformat(),mes=od.month,den=od.day,kdy=kdy,cas=cas,vstup=vstup,img=f'img/{slug}.jpg',text=''.join(f'<p>{md2h(p)}</p>' for p in ps),perex=md2h(ps[0])[:150].rsplit(' ',1)[0]+'…' if len(ps[0])>150 else md2h(ps[0]),galerie='pout' in slug))
E.sort(key=lambda e:e['od'])
nejblizsi=E[0]
roky=['2026','2025','2024','2023']
gal=''.join(f'<div class="galerie" data-rok="{r}"{"" if r=="2026" else " hidden"}>'+''.join(f'<img src="img/galerie/pout-{r}-{i}.jpg" alt="Pouť ve skanzenu {r}, foto {i}" loading="lazy">' for i in range(1,7))+'</div>' for r in roky)
btn=''.join(f'<button type="button" aria-pressed="{"true" if r=="2026" else "false"}" onclick="rok(\'{r}\',this)">{r}</button>' for r in roky)
# seznam po měsících
sez='';mes=None
for e in E:
    if e['mes']!=mes:
        if mes: sez+='</div>'
        mes=e['mes'];sez+=f'<h3 class="mesic">{MESN[mes-1]}</h3><div class="radky">'
    tag='<span class="tag modry">Pro školy · rezervace</span>' if e['skoly'] else '<span class="tag">Pro veřejnost</span>'
    sez+=f'<a class="radek-akce" href="#{e["slug"]}" data-slug="{e["slug"]}" data-skoly="{int(e["skoly"])}"><span class="dat"><b>{e["den"]}.</b><small>{MESK[e["mes"]-1]}</small></span><span class="info"><b>{e["nazev"]}</b><small>{e["perex"]}</small></span>{tag}</a>'
sez+='</div>'
data=json.dumps({e['slug']:e for e in E},ensure_ascii=False).replace('</','<\\/')
n=nejblizsi
body=f'''
<div class="detail-hero" id="detail">
 <img id="d-img" src="{n['img']}" alt="">
 <span class="hero-stitek" id="d-stav">Nejbližší akce</span>
 <a class="btn btn-bila hero-seznam" href="#seznam">Všechny akce sezony ({len(E)}) <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a>
</div>
<div class="wrap">
 <div class="detail">
  <div>
   <span class="stitek" id="d-typ">{"Program pro školy" if n['skoly'] else "Akce pro veřejnost"}</span>
   <h1 id="d-nazev">{n['nazev']}</h1>
   <div class="fakta tri"><div class="fakt"><small>Kdy</small><b id="d-kdy">{n['kdy']}</b></div><div class="fakt"><small>Čas</small><b id="d-cas">{n['cas']}</b></div><div class="fakt"><small>Vstup</small><b id="d-vstup">{n['vstup']}</b></div></div>
   <div id="d-text">{n['text']}</div>
  </div>
  <aside class="bocni" id="d-bocni"></aside>
 </div>
 <section style="padding:8px 0 56px" id="d-galerie">
  <span class="stitek">Fotogalerie</span>
  <h2 style="margin:8px 0 20px">Jak to vypadalo v minulých letech</h2>
  <div id="d-gal-obsah"><div class="roky" role="group" aria-label="Ročník">{btn}</div>{gal}</div>
  <p id="d-gal-prazdna" class="pozn-akce" hidden>Fotky z této akce přidáme po jejím konání.</p>
 </section>
</div>
<section class="seznam-akci" id="seznam"><div class="wrap">
 <div class="sekce-hlava"><div><span class="stitek">Sezona 2027 · ukázková data</span><h2>Všechny akce</h2></div>
  <div class="roky filtr" role="group" aria-label="Filtr"><button type="button" aria-pressed="true" data-f="vse">Vše</button><button type="button" aria-pressed="false" data-f="0">Pro veřejnost</button><button type="button" aria-pressed="false" data-f="1">Pro školy</button></div></div>
 {sez}
</div></section>
<script>
const AKCE={data};const NEJ='{n['slug']}';
function rok(r,b){{document.querySelectorAll('.galerie').forEach(g=>g.hidden=g.dataset.rok!==r);document.querySelectorAll('#d-galerie .roky button').forEach(x=>x.setAttribute('aria-pressed',x===b))}}
function bocni(e){{return (e.skoly
 ? '<div class="box modry"><h3 style="font-size:19px;margin-bottom:8px">Rezervace pro školy</h3><p style="margin:0 0 14px;font-size:15px">Program jen pro předem objednané skupiny MŠ a ZŠ. Rezervace výhradně v systému Reenio.</p><a class="btn btn-bila" href="skoly.html">Jak rezervovat</a></div>'
 : '<div class="box"><h3 style="font-size:19px;margin-bottom:12px">Vstupné</h3><p style="margin:0 0 14px;font-size:15px">Dospělí 200 Kč, děti, studenti a senioři 120 Kč, děti do 15 let v doprovodu dospělého zdarma.</p><a class="btn btn-modra" href="navsteva.html#cenik">Ceník a otevírací doba</a></div>')
 +'<div class="box plakat"><img src="'+e.img+'" alt=""><div><b>Plakát akce</b><br><a href="#">Stáhnout PDF</a></div></div><a class="btn btn-obrys" href="#">Přidat do kalendáře</a>'}}
function ukaz(slug,posun){{const e=AKCE[slug]||AKCE[NEJ];
 document.getElementById('d-img').src=e.img;document.getElementById('d-nazev').textContent=e.nazev;
 document.getElementById('d-typ').textContent=e.skoly?'Program pro školy':'Akce pro veřejnost';
 ['kdy','cas','vstup'].forEach(k=>document.getElementById('d-'+k).textContent=e[k]);
 document.getElementById('d-text').innerHTML=e.text;document.getElementById('d-bocni').innerHTML=bocni(e);
 document.getElementById('d-stav').textContent=e.slug===NEJ?'Nejbližší akce':'Vybraná akce';
 document.getElementById('d-gal-obsah').hidden=!e.galerie;document.getElementById('d-gal-prazdna').hidden=e.galerie;
 document.querySelectorAll('.radek-akce').forEach(r=>r.classList.toggle('aktivni',r.dataset.slug===e.slug));
 document.title=e.nazev+' | Skanzen Strážnice';
 if(posun)document.getElementById('detail').scrollIntoView({{behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}})}}
document.querySelectorAll('.radek-akce').forEach(r=>r.addEventListener('click',ev=>{{ev.preventDefault();history.pushState(null,'','#'+r.dataset.slug);ukaz(r.dataset.slug,true)}}));
addEventListener('popstate',()=>ukaz(location.hash.slice(1),false));
document.querySelectorAll('.filtr button').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('.filtr button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 document.querySelectorAll('.radek-akce').forEach(r=>r.hidden=b.dataset.f!=='vse'&&r.dataset.skoly!==b.dataset.f);
 document.querySelectorAll('.radky').forEach(g=>{{const v=[...g.children].some(r=>!r.hidden);g.hidden=!v;g.previousElementSibling.hidden=!v}})}}));
ukaz(AKCE[location.hash.slice(1)]?location.hash.slice(1):NEJ,false);
</script>
'''
page('akce.html','Akce','Program akcí ve skanzenu Strážnice – folklor, řemesla, tradice a programy pro školy.',body)
