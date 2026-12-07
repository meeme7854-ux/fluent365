# -*- coding: utf-8 -*-
import sys, html, re
sys.path.insert(0, sys.argv[1])
from l2_data import D, DEPS
OUT = sys.argv[2]
e = html.escape

HZ = {'ct':('Court terme','h-ct'),'mt':('À étudier','h-mt'),'lt':('Long terme','h-lt')}
def hz_tags(h):
    parts = h.split('-')
    return ' → '.join(f'<span class="tag {HZ[p][1]}">{HZ[p][0]}</span>' for p in parts)
def charte_tag(c):
    return '<span class="tag h-okc">Conforme</span>' if c=='ok' else '<span class="tag h-v">À valider</span>'
def items(s):
    return [x.strip() for x in s.split(';') if x.strip()]
def ul(s):
    return '<ul>' + ''.join(f'<li>{e(x[:1].upper()+x[1:])}</li>' for x in items(s)) + '</ul>'
def deps(s):
    return [d for d in s.split(',') if d]

n_dom = len(D)
n_sub = sum(len(d['subs']) for d in D)
n_items = sum(len(items(s[1]))+len(items(s[2]))+len(items(s[3])) for d in D for s in d['subs'])
n_val = sum(1 for d in D for s in d['subs'] if s[5]=='val')
n_new = sum(1 for d in D for s in d['subs'] if s[8])
n_newdom = sum(1 for d in D if d['origine'].startswith('Ajouté'))

css = open(sys.argv[3], encoding='utf-8').read()

nav = ['<li><a href="#lecture">0. Comment lire ce document</a></li>',
       '<li><a href="#synthese">1. Synthèse</a></li>',
       '<li><a href="#ensemble">2. Vue d\'ensemble</a></li>',
       '<li><a href="#quartier">3. Ce que chaque quartier doit offrir</a></li>']
for i,d in enumerate(D):
    nav.append(f'<li><a href="#{d["code"]}">{d["code"][1:]}. {e(d["titre"])}</a></li>')
nav += ['<li><a href="#matrice">Matrice des dépendances</a></li>',
        '<li><a href="#avalider">Éléments à valider</a></li>',
        '<li><a href="#ajouts">Ajouts au cahier des charges</a></li>',
        '<li><a href="#principes">Les dix principes</a></li>',
        '<li><a href="#suite">Prochaine étape</a></li>']

out = []
w = out.append
w(f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TOUBA 2050 — Livrable 2 : Inventaire exhaustif des domaines</title>
<style>
{css}
.h-okc{{background:#dff3e6;color:#17663a}}
.h-new{{background:#fff1c9;color:#7a5a00}}
.dom-head{{display:flex;flex-wrap:wrap;gap:8px 16px;font-family:system-ui,sans-serif;font-size:13.5px;color:var(--muted);margin:-4px 0 10px}}
.dom-head b{{color:var(--ink)}}
.sub{{background:#fff;border:1px solid var(--line);border-radius:12px;margin:14px 0;overflow:hidden}}
.sub-h{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:11px 16px;background:var(--green-l);border-bottom:1px solid #d5e6dd}}
.sub-h h4{{margin:0;font-size:16px;color:var(--green-d);flex:1 1 220px}}
.sub-b{{display:grid;grid-template-columns:1fr 1fr;gap:4px 22px;padding:10px 16px 12px}}
.sub-b .lbl{{font-family:system-ui,sans-serif;font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--gold);margin-top:6px}}
.sub-b ul{{margin:4px 0 6px;padding-left:18px}}
.sub-b li{{font-size:14.5px;margin:2px 0}}
.deps{{padding:8px 16px 12px;border-top:1px dashed var(--line);font-family:system-ui,sans-serif;font-size:12.5px;color:var(--muted)}}
.dep{{display:inline-block;border:1px solid #cfd8d3;border-radius:14px;padding:0 8px;margin:2px 3px 2px 0;color:var(--ink);background:#fbfaf6}}
.mx td,.mx th{{text-align:center;padding:6px 5px;font-size:12.5px}}
.mx td:first-child,.mx th:first-child{{text-align:left}}
.mx .on{{background:var(--green)!important;color:#fff;font-weight:700}}
@media (max-width:900px){{ .sub-b{{grid-template-columns:1fr}} }}
</style>
</head>
<body>
<div class="layout">
<nav aria-label="Sommaire"><div class="t">Sommaire</div><ol>
{''.join(nav)}
</ol></nav>
<main>
<header class="cover">
  <div class="kicker">TOUBA 2050 · Plan directeur et plateforme numérique</div>
  <h1>Livrable 2 — Inventaire exhaustif des domaines</h1>
  <div class="subtitle">Tous les domaines, sous-domaines, infrastructures, équipements, services, activités économiques, institutions et fonctions nécessaires au développement de tout Touba.</div>
  <div class="meta">
    <span><b>Version</b> 1.0 — document de travail</span>
    <span><b>Date</b> 7 décembre 2026</span>
    <span><b>Périmètre</b> tout Touba</span>
    <span><b>Statut</b> soumis à validation du porteur du projet</span>
    <span><b>Suite</b> Livrable 3 — Organisation territoriale et pôles</span>
  </div>
</header>
<details class="mtoc"><summary>Sommaire</summary><ol id="mtocList"></ol></details>

<section id="lecture">
<h2><span class="num">0</span>Comment lire ce document</h2>
<p>L'inventaire est organisé en <b>{n_dom} domaines</b>, chacun découpé en sous-domaines. Pour chaque sous-domaine sont indiqués :</p>
<table>
  <tr><th style="width:26%">Rubrique</th><th>Contenu</th></tr>
  <tr><td><b>Infrastructures et équipements</b></td><td>Ce qui doit être construit ou aménagé.</td></tr>
  <tr><td><b>Services et fonctions</b></td><td>Ce que ces équipements permettent de faire, et comment ils sont gérés.</td></tr>
  <tr><td><b>Activités économiques et emplois</b></td><td>Les métiers et activités créés ou soutenus.</td></tr>
  <tr><td><b>Acteurs et institutions à associer</b></td><td>Les institutions concernées. <b>Leur rôle exact reste à confirmer</b> : la mention d'une institution ne signifie pas qu'elle est engagée dans le projet.</td></tr>
  <tr><td><b>Conformité à la charte</b></td><td><span class="tag h-okc">Conforme</span> ou <span class="tag h-v">À valider</span> par les autorités religieuses compétentes (contenu, usages ou modalités à préciser).</td></tr>
  <tr><td><b>Horizon indicatif</b> <span class="badge s-c">C</span></td><td><span class="tag h-ct">Court terme</span> 2027–2030 · <span class="tag h-mt">À étudier</span> 2030–2040 · <span class="tag h-lt">Long terme</span> 2040–2050 et au-delà.</td></tr>
  <tr><td><b>Dépendances</b></td><td>Ce dont le sous-domaine a besoin pour exister : {', '.join(DEPS.values())}.</td></tr>
  <tr><td><span class="tag h-new">Ajouté</span></td><td>Élément absent du cahier des charges initial, ajouté pour rendre l'inventaire exhaustif.</td></tr>
</table>
<div class="box gold">
  <div class="bt">Règles appliquées</div>
  <b>Charte</b> : conformément à la charte religieuse, culturelle et sociale, aucun équipement ni aucune activité exclus n'apparaît dans cet inventaire. <br>
  <b>Aucune invention</b> : ce document ne contient ni emplacement, ni superficie, ni coût, ni capacité chiffrée. Ces valeurs seront établies après les études (eau, foncier, démographie). Tout le contenu de l'inventaire est une <b>proposition du projet</b> <span class="badge s-c">C</span>, sauf mention contraire. <br>
  <b>Tout Touba</b> : chaque domaine concerne l'ensemble de la ville, quartier par quartier, et sa périphérie.
</div>
</section>

<section id="synthese">
<h2><span class="num">1</span>Synthèse</h2>
<div class="kpis">
  <div class="kpi"><div class="v">{n_dom}</div><div class="l">domaines</div></div>
  <div class="kpi"><div class="v">{n_sub}</div><div class="l">sous-domaines</div></div>
  <div class="kpi"><div class="v">{n_items}</div><div class="l">éléments recensés (équipements, services, activités)</div></div>
  <div class="kpi"><div class="v">{n_new}</div><div class="l">sous-domaines ajoutés au cahier des charges</div></div>
  <div class="kpi"><div class="v">{n_val}</div><div class="l">sous-domaines à faire valider</div></div>
</div>
<p>Les comptes ci-dessus sont calculés automatiquement à partir de l'inventaire. Ce sont des comptes de catégories, pas des statistiques sur Touba.</p>
<div class="grid2">
  <div class="card"><h4>Les fondations</h4><p>Patrimoine religieux, gouvernance, foncier, eau, assainissement, énergie, données : sans eux, rien d'autre ne tient.</p></div>
  <div class="card"><h4>La structure</h4><p>Habitat, mobilité, environnement et forêts, espaces publics, sécurité : ce qui organise la ville au quotidien et pendant le Magal.</p></div>
  <div class="card"><h4>Le développement</h4><p>Agriculture, industrie, artisanat, commerce, économie : ce qui crée du travail et de l'autonomie.</p></div>
  <div class="card"><h4>Le rayonnement</h4><p>Éducation et recherche, santé, patrimoine et connaissance, solidarité, plateforme numérique : ce qui fait de Touba une référence.</p></div>
</div>
</section>
''')

# vue d'ensemble
rows=''
for d in D:
    subs=d['subs']
    nv=sum(1 for s in subs if s[5]=='val'); nn=sum(1 for s in subs if s[8])
    orig = f'<span class="tag h-new">Ajouté</span>' if d['origine'].startswith('Ajouté') else e(d['origine'])
    rows+=f'<tr><td>{d["code"][1:]}</td><td><a href="#{d["code"]}"><b>{e(d["titre"])}</b></a></td><td>{len(subs)}</td><td>{nv}</td><td>{nn}</td><td>{e(d["poles"])}</td><td>{orig}</td></tr>'
w(f'''<section id="ensemble">
<h2><span class="num">2</span>Vue d'ensemble des {n_dom} domaines</h2>
<table>
<tr><th>N°</th><th>Domaine</th><th>Sous-domaines</th><th>À valider</th><th>Ajoutés</th><th>Pôles concernés</th><th>Origine</th></tr>
{rows}
</table>
</section>
''')

# grille quartier
w('''<section id="quartier">
<h2><span class="num">3</span>Ce que chaque quartier de Touba doit offrir <span class="badge s-c">C</span></h2>
<p>Le projet couvre <b>tout Touba</b>. Pour qu'aucun quartier ne soit oublié, chaque quartier sera évalué selon la grille ci-dessous. Les distances et les capacités seront fixées après le diagnostic, sans valeurs inventées.</p>
<table>
<tr><th style="width:24%">Besoin</th><th>Équipements et services de proximité</th><th style="width:16%">Domaines</th></tr>
<tr><td><b>Vie spirituelle</b></td><td>Mosquée de quartier ; points d'ablutions ; daara</td><td>D01, D15</td></tr>
<tr><td><b>Eau</b></td><td>Raccordement au réseau ; eau conforme aux normes ; point d'eau public</td><td>D06</td></tr>
<tr><td><b>Assainissement et propreté</b></td><td>Évacuation des eaux usées ; drainage des eaux de pluie ; collecte régulière des déchets ; toilettes publiques</td><td>D06, D07</td></tr>
<tr><td><b>Énergie</b></td><td>Électricité ; éclairage public des rues</td><td>D08</td></tr>
<tr><td><b>Éducation</b></td><td>École ; accès à un collège et un lycée ; bibliothèque de quartier</td><td>D15</td></tr>
<tr><td><b>Santé</b></td><td>Poste ou centre de santé ; pharmacie ; accès rapide aux urgences</td><td>D16</td></tr>
<tr><td><b>Commerce</b></td><td>Marché de quartier ; commerces de proximité</td><td>D14</td></tr>
<tr><td><b>Mobilité</b></td><td>Rues praticables en toute saison ; trottoirs ombragés ; arrêt de transport collectif</td><td>D05</td></tr>
<tr><td><b>Végétation</b></td><td>Arbres dans chaque rue ; jardin de quartier ; lien avec les corridors verts</td><td>D10, D20</td></tr>
<tr><td><b>Sécurité</b></td><td>Accès des pompiers et ambulances ; bouches d'incendie ; alerte</td><td>D18</td></tr>
<tr><td><b>Numérique</b></td><td>Couverture mobile et internet ; adresse pour chaque maison</td><td>D02, D09</td></tr>
<tr><td><b>Solidarité</b></td><td>Relais d'aide sociale ; accessibilité pour personnes âgées et handicapées</td><td>D17</td></tr>
</table>
</section>
''')

# domaines
for d in D:
    nv=sum(1 for s in d['subs'] if s[5]=='val')
    w(f'<section id="{d["code"]}" data-desc="{len(d["subs"])} sous-domaines' + (f' · {nv} à valider' if nv else '') + (' · ajouté' if d['origine'].startswith('Ajouté') else '') + '">')
    w(f'<h2><span class="num">{d["code"][1:]}</span>{e(d["titre"])}</h2>')
    orig = '<span class="tag h-new">Ajouté</span> ' + e(d['origine'][len('Ajouté — '):]) if d['origine'].startswith('Ajouté') else e(d['origine'])
    w(f'<div class="dom-head"><span><b>Origine :</b> {orig}</span><span><b>Pôles :</b> {e(d["poles"])}</span><span><b>Sous-domaines :</b> {len(d["subs"])}</span></div>')
    w(f'<p class="lead" style="font-size:17px">{e(d["pourquoi"])}</p>')
    for i,s in enumerate(d['subs'],1):
        name,eq,sv,eco,act,ch,hz,dp,new = s
        tags = charte_tag(ch)+' '+hz_tags(hz)+(' <span class="tag h-new">Ajouté</span>' if new else '')
        dps = ''.join(f'<span class="dep">{DEPS[x]}</span>' for x in deps(dp)) or '<span class="small">aucune dépendance majeure</span>'
        w(f'''<details class="sub"><summary class="sub-h"><h4>{d["code"][1:]}.{i} {e(name)}</h4>{tags}</summary>
<div class="sub-b">
<div><div class="lbl">Infrastructures et équipements</div>{ul(eq)}</div>
<div><div class="lbl">Services et fonctions</div>{ul(sv)}</div>
<div><div class="lbl">Activités économiques et emplois</div>{ul(eco)}</div>
<div><div class="lbl">Acteurs et institutions à associer</div>{ul(act)}</div>
</div>
<div class="deps"><b>Dépend de :</b> {dps}</div></details>''')
    w('</section>')

# matrice
hdr=''.join(f'<th>{v}</th>' for v in DEPS.values())
rows=''
for d in D:
    used=set(x for s in d['subs'] for x in deps(s[7]))
    rows+=f'<tr><td><a href="#{d["code"]}">{d["code"][1:]}. {e(d["titre"])}</a></td>'+''.join(f'<td class="{"on" if k in used else ""}">{"●" if k in used else ""}</td>' for k in DEPS)+'</tr>'
cnt={k:sum(1 for d in D for s in d['subs'] if k in deps(s[7])) for k in DEPS}
top=sorted(cnt.items(), key=lambda x:-x[1])
w(f'''<section id="matrice">
<h2><span class="num">◆</span>Matrice des dépendances</h2>
<p>Quels domaines dépendent de quelles conditions. Cette matrice confirme le principe « un seul système » : aucun domaine ne peut être développé indépendamment des autres.</p>
<table class="mx"><tr><th>Domaine</th>{hdr}</tr>{rows}</table>
<p><b>Nombre de sous-domaines dépendant de chaque condition</b> : {' ; '.join(f'{DEPS[k]} : {v}' for k,v in top)}.</p>
<div class="box green"><div class="bt">Lecture</div>Les conditions qui reviennent le plus souvent doivent être traitées en premier. C'est la confirmation, par l'inventaire, des principes « l'eau d'abord », « la preuve d'abord » et du rôle central du foncier et de la validation religieuse.</div>
</section>
''')

# à valider
rows=''
for d in D:
    for i,s in enumerate(d['subs'],1):
        if s[5]=='val':
            rows+=f'<tr><td>{d["code"][1:]}.{i}</td><td><b>{e(s[0])}</b></td><td>{e(d["titre"])}</td></tr>'
w(f'''<section id="avalider">
<h2><span class="num">◆</span>Éléments à soumettre aux autorités religieuses compétentes ({n_val})</h2>
<p>Ces sous-domaines ne sont pas contraires à la charte, mais leur contenu, leurs usages, leur implantation ou leurs modalités (financement notamment) doivent être validés avant d'être présentés comme acquis.</p>
<table><tr><th style="width:8%">Réf.</th><th>Sous-domaine</th><th>Domaine</th></tr>{rows}</table>
</section>
''')

# ajouts
rows=''
for d in D:
    for i,s in enumerate(d['subs'],1):
        if s[8]:
            rows+=f'<tr><td>{d["code"][1:]}.{i}</td><td><b>{e(s[0])}</b></td><td>{e(d["titre"])}</td></tr>'
w(f'''<section id="ajouts">
<h2><span class="num">◆</span>Ajouts au cahier des charges</h2>
<p>{n_newdom} domaines entiers et {n_new} sous-domaines ont été ajoutés pour rendre l'inventaire exhaustif. Ils reprennent et complètent les « domaines oubliés » identifiés dans le livrable 1 (section 12).</p>
<table><tr><th style="width:8%">Réf.</th><th>Sous-domaine ajouté</th><th>Domaine</th></tr>{rows}</table>
</section>
''')

w('''<section id="principes">
<h2><span class="num">◆</span>Les dix principes de conception (rappel du livrable 1)</h2>
<ol class="doc">
  <li><b>La charte d'abord</b> : tout élément passe par le filtre de la charte religieuse, culturelle et sociale.</li>
  <li><b>L'eau d'abord</b> : aucun dimensionnement (population, industrie, forêts) sans bilan hydrique.</li>
  <li><b>La preuve d'abord</b> : aucune limite, coordonnée, superficie, statistique, coût ou projet officiel inventé.</li>
  <li><b>Un seul système</b> : routes, quartiers, universités, industries, forêts, eau et transports conçus ensemble.</li>
  <li><b>Progressivité</b> : projets pilotes, puis extension ; chaque phase utile par elle-même.</li>
  <li><b>Double régime</b> : la ville doit fonctionner au quotidien et pendant le Grand Magal.</li>
  <li><b>Climat sahélien</b> : bioclimatisme, ombre, sobriété en eau et en énergie.</li>
  <li><b>Identité propre</b> : architecture contemporaine inspirée du patrimoine sénégalais et mouride.</li>
  <li><b>Durabilité</b> : coût d'exploitation et maintenance pris en compte dès la conception.</li>
  <li><b>Gouvernance</b> : concertation et validation par les autorités compétentes avant toute présentation comme projet officiel.</li>
</ol>
</section>

<section id="suite">
<h2><span class="num">◆</span>Prochaine étape</h2>
<div class="box green">
  <div class="bt">Après votre validation</div>
  <b>Livrable 3 — Organisation territoriale et pôles</b> : comment répartir ces domaines sur tout Touba, quels pôles créer, comment les relier entre eux et aux quartiers, en respectant les lieux saints, le foncier et les contraintes de l'eau — sous forme de principes et de schémas, sans emplacements inventés.
</div>
<p>Merci d'indiquer tout domaine, sous-domaine ou équipement manquant : l'inventaire restera ouvert et sera complété à chaque étape.</p>
</section>

<footer>TOUBA 2050 — Livrable 2 · Inventaire exhaustif des domaines · Version 1.0 du 7 décembre 2026 · Document de travail, non officiel, soumis à validation. L'inventaire est une proposition du projet ; il ne présente aucune infrastructure comme officiellement programmée.</footer>
</main></div>
<button class="printbtn" onclick="window.print()">Imprimer / PDF</button>
<script>document.getElementById('mtocList').innerHTML=document.querySelector('nav ol').innerHTML;document.querySelectorAll('.mtoc a').forEach(a=>a.onclick=()=>document.querySelector('.mtoc').open=false);</script>
</body></html>''')
open(OUT,'w',encoding='utf-8').write('\n'.join(out))
print(n_dom,n_sub,n_items,n_val,n_new,n_newdom)
