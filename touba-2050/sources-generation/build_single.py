# -*- coding: utf-8 -*-
"""Assemble le fichier unique TOUBA-2050.html à partir des sources des livrables.
Usage : python3 build_single.py <dossier sources> <fichier de sortie>
"""
import re, sys, os
SRC, OUT = sys.argv[1], sys.argv[2]

DOCS = [
  dict(key='l1', file='livrable-01-source.html', num='1', title='Analyse de la vision', version='v1.1',
       desc="Ambitions, charte, périmètre, données de départ, forêts, risques, principes.", extra={}),
  dict(key='l2', file='livrable-02-source.html', num='2', title='Inventaire des domaines', version='v1.0',
       desc="22 domaines, 135 sous-domaines : équipements, services, emplois, acteurs.",
       extra={'lecture':"Les rubriques, les étiquettes et les règles appliquées", 'synthese':"Les chiffres clés de l'inventaire",
              'ensemble':"Tableau des 22 domaines", 'quartier':"La grille d'équipements pour chaque quartier",
              'matrice':"Ce dont chaque domaine dépend", 'avalider':"À soumettre aux autorités religieuses",
              'ajouts':"Ce qui a été ajouté au cahier des charges", 'principes':"Rappel des principes de conception",
              'suite':"Livrable 3"}),
  dict(key='l3', file='livrable-03-source.html', num='3', title='Organisation territoriale et pôles', version='v1.0',
       desc="Cœur sacré, secteurs, dix pôles, réseaux, double régime du Magal.", extra={}, css=True),
  dict(key='l4', file='livrable-04-source.html', num='4', title='Les trois forêts et la végétalisation', version='v1.0',
       desc="Système forestier, espèces candidates, eau, entretien, arbres dans chaque quartier.", extra={}, css=True),
  dict(key='l5', file='livrable-05-source.html', num='5', title='Fonctionnement de la plateforme', version='v1.0',
       desc="Utilisateurs, écrans, couches, fiches, curseur du temps, tableau de bord, charte.", extra={}, css=True),
  dict(key='l6', file='livrable-06-source.html', num='6', title='Choix techniques', version='v1.0',
       desc="Outils comparés et recommandés : carte, 3D, données, application, hébergement.", extra={}, css=True),
  dict(key='l7', file='livrable-07-source.html', num='7', title="Maquette de l'interface", version='v1.0',
       desc="Écrans sur téléphone et ordinateur : carte, couches, fiche, temps, 3D, Magal, tableau de bord.", extra={}, css=True),
  dict(key='l8', file='livrable-08-source.html', num='8', title='Plan de construction', version='v1.0',
       desc="Étape 0 puis quatre versions, points de décision, tests, collecte des données.", extra={}, css=True),
  dict(key='e0', file='etape-00-source.html', num='0', title='Préparation', version='en cours', step=3,
       lab='Étape 0', short='É0', badge='En cours',
       desc="Suivi, équipe, demandes de données, modèle de lettre, données ouvertes, structure de la base, registre des sources.", extra={}, css=True),
]
UPCOMING = [
]

def read(p): return open(os.path.join(SRC,p),encoding='utf-8').read()

css_base = re.search(r'<style>(.*?)</style>', read('livrable-02-source.html'), re.S).group(1)
for d in DOCS:
    if d.get('css'):
        css_base += re.search(r'<style>(.*?)</style>', read(d['file']), re.S).group(1)

parts = []
for d in DOCS:
    s = read(d['file'])
    m = re.search(r'<main>(.*)</main>', s, re.S).group(1)
    m = re.sub(r'<details class="mtoc">.*?</details>', '', m, flags=re.S)
    k = d['key']
    m = re.sub(r'\bid="([^"]+)"', lambda x: f'id="{k}-{x.group(1)}"', m)
    m = re.sub(r'href="#([^"]+)"', lambda x: f'href="#{k}-{x.group(1)}"', m)
    m = re.sub(r'url\(#([^)]+)\)', lambda x: f'url(#{k}-{x.group(1)})', m)
    for sid, txt in d['extra'].items():
        m = re.sub(r'<section id="%s-%s"( data-desc="[^"]*")?>' % (k, re.escape(sid)),
                   f'<section id="{k}-{sid}" data-desc="{txt}">', m, count=1)
    m = re.sub(r'<section id=', '<section class="part" id=', m)
    parts.append(f'<div class="lv" id="{k}" data-num="{d["num"]}" data-lab="{d.get("lab","Livrable "+d["num"])}" data-short="{d.get("short","L"+d["num"])}" data-title="{d["title"]}">{m}</div>')

def tile_doc(d):
    return (f'<a class="htile" href="#{d["key"]}"><span class="n">{d["num"]}</span><span><span class="t">{d["title"]}</span>'
            f'<span class="d">{d["desc"]}</span><span class="st ok">{d.get("badge","Disponible · "+d["version"])}</span></span></a>')
def tile_soon(u):
    n,t,de,st,c = u
    return f'<div class="htile soon"><span class="n">{n}</span><span><span class="t">{t}</span><span class="d">{de}</span><span class="st {c}">{st}</span></span></div>'

home = f'''<div id="home">
<header class="hcover"><div class="in">
  <div class="k">Plan directeur et plateforme numérique</div>
  <h1>TOUBA 2050</h1>
  <p>Une vision territoriale structurée, documentée, modélisée et progressivement réalisable, pour tout Touba, dans le respect de son identité spirituelle.</p>
</div></header>
<div class="hwrap">
  <h3 class="hh">Étape 1 — Préparer la vision</h3>
  <div class="htiles">{''.join(tile_doc(d) for d in DOCS if not d.get('step') and int(d['num'])<=4)}</div>
  <h3 class="hh">Étape 2 — Concevoir la plateforme</h3>
  <div class="htiles">{''.join(tile_doc(d) for d in DOCS if not d.get('step') and int(d['num'])>4)}{''.join(tile_soon(u) for u in UPCOMING)}</div>
  <h3 class="hh">Étape 3 — Construire</h3>
  <div class="htiles">{''.join(tile_doc(d) for d in DOCS if d.get('step')==3)}<div class="htile soon"><span class="n">◆</span><span><span class="t">Application TOUBA 2050</span><span class="d">Carte de tout Touba, satellite, 3D, couches, fiches, tableau de bord, curseur 2035 – 2040 – 2050.</span><span class="st wait">Après l'étape 0 et votre décision</span></span></div></div>
  <h3 class="hh">À savoir</h3>
  <div class="hbox">Touchez un livrable, puis l'<b>entrée</b> qui vous intéresse : vous n'avez pas besoin de tout faire défiler. Les données portent un statut : <b>A</b> vérifiée, <b>B</b> à vérifier, <b>C</b> proposition du projet, <b>D</b> hypothèse de simulation. Document de travail, non officiel, soumis à validation.</div>
</div>
<footer class="hfoot">TOUBA 2050 · Fichier unique · Mis à jour le 8 décembre 2026</footer>
</div>'''

extra_css = r'''
body{background:var(--bg)}
.app{max-width:1100px;margin:0 auto;min-height:100vh;background:var(--bg)}
.lv,.part,#home{display:none}
body.v-home #home{display:block}
body.v-doc .lv.on,body.v-page .lv.on{display:block}
body.v-page .lv.on .cover,body.v-page .lv.on footer{display:none}
body.v-page .lv.on .part.cur{display:block}
body.v-all .lv.on{display:block}
body.v-all .lv.on .part{display:block}
/* barre */
.bar{position:sticky;top:0;z-index:60;display:none;gap:8px;align-items:center;padding:9px 14px;background:rgba(247,246,241,.97);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);font-family:system-ui,sans-serif}
body.v-doc .bar,body.v-page .bar,body.v-all .bar{display:flex}
.bar button{border:1px solid var(--line);background:#fff;border-radius:22px;padding:8px 13px;font-size:14px;cursor:pointer;color:var(--green-d);font-weight:600;white-space:nowrap}
.bar .b-home{background:var(--green);color:#fff;border-color:var(--green)}
.bar .where{flex:1;min-width:0;font-size:13px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:center}
body.v-doc .bar .b-ent,body.v-doc .bar .b-pv,body.v-doc .bar .b-nx{display:none}
.bar button[disabled]{visibility:hidden}
/* entrées */
.entrees{display:none;padding:24px 56px 30px}
body.v-doc .lv.on .entrees{display:block}
.entrees h2{border-top:0;margin-top:4px}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.tile{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px;cursor:pointer;text-align:left;font-family:system-ui,sans-serif;color:var(--ink);text-decoration:none;transition:.15s}
.tile:hover,.htile:not(.soon):hover{border-color:var(--green);box-shadow:0 4px 14px rgba(11,93,69,.12);transform:translateY(-1px)}
.tile .n{flex:none;width:38px;height:38px;border-radius:10px;background:var(--green-l);color:var(--green-d);display:grid;place-items:center;font-weight:800;font-size:14px}
.tile .tt{display:block;font-weight:650;font-size:15px;line-height:1.3}
.tile .dd{display:block;font-size:12.5px;color:var(--muted);margin-top:3px;line-height:1.35}
.entall{margin:16px 0 0;display:flex;gap:10px;flex-wrap:wrap}
.entall button{border:0;background:var(--gold-l);color:#7a5a00;border-radius:22px;padding:8px 14px;font-weight:600;cursor:pointer;font-family:system-ui,sans-serif;font-size:14px}
/* pager */
.pager{display:none;gap:10px;padding:20px 56px 40px;font-family:system-ui,sans-serif}
body.v-page .lv.on .pager{display:flex}
.pager button{flex:1;border:1px solid var(--line);background:#fff;border-radius:12px;padding:12px;cursor:pointer;text-align:left;font-size:13px;color:var(--muted)}
.pager button b{display:block;color:var(--green-d);font-size:14.5px}
.pager .p-nx{text-align:right}
.pager button[disabled]{visibility:hidden}
/* sous-domaines repliables */
details.sub>summary{list-style:none;cursor:pointer}
details.sub>summary::-webkit-details-marker{display:none}
details.sub>summary h4:before{content:"▸ ";color:var(--gold)}
details.sub[open]>summary h4:before{content:"▾ "}
.subtools{margin:6px 0 4px;font-family:system-ui,sans-serif}
.subtools button{border:1px solid var(--line);background:#fff;border-radius:18px;padding:5px 12px;font-size:13px;cursor:pointer;color:var(--green-d)}
/* accueil */
.hcover{background:linear-gradient(135deg,var(--green-d),var(--green) 60%,#11735a);color:#fff;padding:56px 24px 48px;position:relative;overflow:hidden;font-family:system-ui,sans-serif}
.hcover:after{content:"";position:absolute;right:-90px;top:-90px;width:340px;height:340px;border-radius:50%;border:40px solid rgba(184,145,42,.25)}
.hcover .in{max-width:1000px;margin:0 auto;position:relative;z-index:1}
.hcover .k{letter-spacing:.18em;text-transform:uppercase;font-size:13px;color:#f1dfa6}
.hcover h1{font-size:46px;margin:10px 0 8px;line-height:1.05}
.hcover p{font-family:Georgia,serif;font-size:19px;opacity:.93;max-width:700px;margin:0}
.hwrap{max-width:1000px;margin:0 auto;padding:22px 24px 30px;font-family:system-ui,sans-serif}
.hh{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:var(--green-d);margin:24px 0 12px}
.htiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}
.htile{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;color:var(--ink);transition:.15s}
.htile .n{flex:none;width:44px;height:44px;border-radius:12px;background:var(--green);color:#fff;display:grid;place-items:center;font-weight:800;font-size:18px}
.htile.soon{opacity:.62}.htile.soon .n{background:#cfd6d2}
.htile .t{display:block;font-weight:700;font-size:16px;line-height:1.25}
.htile .d{display:block;font-size:13.5px;color:var(--muted);margin-top:4px;line-height:1.4}
.st{display:inline-block;margin-top:8px;font-size:12px;font-weight:700;border-radius:20px;padding:2px 9px}
.st.ok{background:#dff3e6;color:#17663a}.st.wait{background:#eef0ef;color:#5f6b66}.st.vis{background:var(--gold-l);color:#7a5a00}
.hbox{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;font-size:14.5px;line-height:1.55;color:#33403b}
.hbox b{color:var(--green-d)}
.hfoot{text-align:center;font-size:12.5px;color:var(--muted);padding:10px 20px 30px;font-family:system-ui,sans-serif}
@media (max-width:900px){
  .entrees,.pager{padding-left:16px;padding-right:16px}
  .tiles,.htiles{grid-template-columns:1fr}
  .cover{padding:30px 20px 24px}.cover h1{font-size:28px}.cover .subtitle{font-size:15.5px}.cover .meta{display:none}
  .hcover h1{font-size:36px}.hcover p{font-size:16.5px}.hcover{padding:40px 20px 34px}
  .bar button{padding:7px 10px;font-size:13px}
}
@media print{
  .bar,.entrees,.pager,.subtools,#home{display:none!important}
  .lv.on,.lv.on .part,.lv.on .cover,.lv.on footer{display:block!important}
}
'''

js = r'''
(function(){
  var docs=[].slice.call(document.querySelectorAll('.lv'));
  var bar=document.querySelector('.bar'), where=bar.querySelector('.where');
  function secsOf(d){return [].slice.call(d.querySelectorAll('.part'))}
  function titleOf(s){var c=s.querySelector('h2').cloneNode(true);var n=c.querySelector('.num');var num=n?n.textContent.trim():'';if(n)n.remove();c.querySelectorAll('.badge').forEach(function(b){b.remove()});return {num:num,t:c.textContent.trim()}}
  docs.forEach(function(d){
    var secs=secsOf(d);
    var box=document.createElement('div');box.className='entrees';
    var h='<h2><span class="num">◆</span>Entrées — '+d.dataset.lab+'</h2><p class="small" style="margin-top:-6px">Touchez une entrée pour l\'ouvrir, puis passez à la suivante avec ◀ ▶.</p><div class="tiles">';
    secs.forEach(function(s){var x=titleOf(s);h+='<a class="tile" href="#'+s.id+'"><span class="n">'+(x.num||'◆')+'</span><span><span class="tt">'+x.t+'</span>'+(s.dataset.desc?'<span class="dd">'+s.dataset.desc+'</span>':'')+'</span></a>'});
    h+='</div><div class="entall"><button class="b-all">Afficher tout le livrable</button><button class="b-print">Imprimer / PDF</button><button class="b-acc">⌂ Accueil TOUBA 2050</button></div>';
    box.innerHTML=h;
    var cover=d.querySelector('.cover');cover.parentNode.insertBefore(box,cover.nextSibling);
    box.querySelector('.b-all').onclick=function(){document.body.className='v-all';where.textContent=d.dataset.lab+' — '+d.dataset.title+' (complet)';window.scrollTo(0,0)};
    box.querySelector('.b-print').onclick=function(){window.print()};
    box.querySelector('.b-acc').onclick=function(){location.hash=''};
    var pg=document.createElement('div');pg.className='pager';pg.innerHTML='<button class="p-pv"></button><button class="p-nx"></button>';
    var f=d.querySelector('footer');f.parentNode.insertBefore(pg,f);
    pg.querySelector('.p-pv').onclick=function(){step(-1)};pg.querySelector('.p-nx').onclick=function(){step(1)};
    secs.forEach(function(s){var dd=s.querySelectorAll('details.sub');if(dd.length<2)return;var t=document.createElement('div');t.className='subtools';t.innerHTML='<button>Tout ouvrir</button> <button>Tout fermer</button>';dd[0].parentNode.insertBefore(t,dd[0]);var b=t.querySelectorAll('button');b[0].onclick=function(){dd.forEach(function(x){x.open=true})};b[1].onclick=function(){dd.forEach(function(x){x.open=false})}});
  });
  var curDoc=null,curSec=null;
  function step(k){if(!curDoc||!curSec)return;var s=secsOf(curDoc);var i=s.indexOf(curSec)+k;if(i>=0&&i<s.length)location.hash=s[i].id}
  bar.querySelector('.b-home').onclick=function(){location.hash=''};
  bar.querySelector('.b-ent').onclick=function(){if(curDoc)location.hash=curDoc.id};
  bar.querySelector('.b-pv').onclick=function(){step(-1)};
  bar.querySelector('.b-nx').onclick=function(){step(1)};
  function route(){
    var h=decodeURIComponent(location.hash.slice(1));
    docs.forEach(function(d){d.classList.remove('on')});
    document.querySelectorAll('.part.cur').forEach(function(s){s.classList.remove('cur')});
    curDoc=null;curSec=null;
    var el=h?document.getElementById(h):null;
    if(!el||!el.closest('.lv')){document.body.className='v-home';window.scrollTo(0,0);return}
    var d=el.closest('.lv');curDoc=d;d.classList.add('on');
    if(el===d){document.body.className='v-doc';where.textContent=d.dataset.lab+' — '+d.dataset.title;window.scrollTo(0,0);return}
    var s=el.closest('.part');if(!s){document.body.className='v-doc';window.scrollTo(0,0);return}
    curSec=s;s.classList.add('cur');document.body.className='v-page';
    var x=titleOf(s);where.textContent=d.dataset.short+' · '+(x.num?x.num+'. ':'')+x.t;
    var secs=secsOf(d),i=secs.indexOf(s),p=secs[i-1],n=secs[i+1];
    bar.querySelector('.b-pv').disabled=!p;bar.querySelector('.b-nx').disabled=!n;
    var pg=d.querySelector('.pager');
    pg.querySelector('.p-pv').disabled=!p;pg.querySelector('.p-nx').disabled=!n;
    pg.querySelector('.p-pv').innerHTML=p?'◀ Précédent<b>'+titleOf(p).t+'</b>':'';
    pg.querySelector('.p-nx').innerHTML=n?'Suivant ▶<b>'+titleOf(n).t+'</b>':'';
    if(el!==s){setTimeout(function(){el.scrollIntoView();window.scrollBy(0,-60)},20)}else window.scrollTo(0,0);
  }
  window.addEventListener('hashchange',route);
  var prev;
  window.addEventListener('beforeprint',function(){prev=document.body.className;if(curDoc){document.body.className='v-all'}document.querySelectorAll('details.sub').forEach(function(x){x.open=true})});
  window.addEventListener('afterprint',function(){if(prev)document.body.className=prev});
  route();
})();
'''

html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TOUBA 2050 — Plan directeur et plateforme numérique</title>
<style>
{css_base}
{extra_css}
</style>
</head>
<body class="v-home">
<div class="app">
<div class="bar"><button class="b-home">⌂</button><button class="b-ent">☰ Entrées</button><span class="where"></span><button class="b-pv">◀</button><button class="b-nx">▶</button></div>
{home}
{''.join(parts)}
</div>
<script>{js}</script>
</body>
</html>'''
open(OUT,'w',encoding='utf-8').write(html)
print('ok', len(html)//1024, 'Ko')
