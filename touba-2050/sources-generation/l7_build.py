# Génère livrable-07-source.html (maquette de l'interface TOUBA 2050)
# Usage : python3 l7_build.py livrable-07-source.html
import math, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'livrable-07-source.html'
CX = CY = 180

def pol(r, a):
    a = math.radians(a - 90)
    return CX + r * math.cos(a), CY + r * math.sin(a)

def blob(r, var, n=18):
    pts = []
    for i in range(n):
        rr = r * (1 + var[i % len(var)])
        x, y = pol(rr, i * 360 / n)
        pts.append(f'{x:.1f},{y:.1f}')
    return ' '.join(pts)

VAR = [0.05, -0.04, 0.08, 0.02, -0.07, 0.04, 0.09, -0.02, 0.03, -0.06, 0.06, 0.01, -0.05, 0.07, -0.03, 0.05, -0.08, 0.02]
RAD = [15, 75, 135, 195, 255, 315]
POLES = [('SA', 'Santé', 45, 2035), ('AG', 'Agriculture', 105, 2035), ('SC', 'Savoir', 165, 2040),
         ('LT', 'Logistique', 225, 2040), ('IN', 'Industrie', 285, 2050)]
FORETS = [('1', 0, 2040), ('2', 120, 2040), ('3', 240, 2035)]

def map_svg(uid, show=('ref', 'exist', 'projet', 'forets'), magal=False, maxyear=None, mature=False):
    """Fond de carte schématique (sans échelle ni orientation)."""
    def vis(y):
        return maxyear is None or y <= maxyear
    o = [f'<svg class="map" viewBox="0 0 360 360" role="img" aria-label="Fond de carte schématique">']
    o.append(f'<defs><clipPath id="{uid}c"><polygon points="{blob(118, VAR)}"/></clipPath>'
             f'<filter id="{uid}f"><feGaussianBlur stdDeviation="5"/></filter>'
             f'<pattern id="{uid}h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#b8912a" stroke-width="2"/></pattern></defs>')
    o.append('<rect width="360" height="360" fill="#ece6d6"/>')
    # Référence : zone urbanisée et trame des rues
    if 'ref' in show:
        o.append(f'<g class="ly-ref"><polygon points="{blob(118, VAR)}" fill="#f6f2e8" stroke="#d6cdb5"/>')
        o.append(f'<g clip-path="url(#{uid}c)" stroke="#e1d9c6" stroke-width="1">')
        for k in range(-6, 7):
            o.append(f'<line x1="{CX - 130}" y1="{CY + k * 19 - 8}" x2="{CX + 130}" y2="{CY + k * 19 + 8}"/>')
            o.append(f'<line x1="{CX + k * 19 + 6}" y1="{CY - 130}" x2="{CX + k * 19 - 6}" y2="{CY + 130}"/>')
        o.append('</g></g>')
    # Existant : routes radiales, cœur sacré
    if 'exist' in show:
        o.append('<g class="ly-exist">')
        for a in RAD:
            x, y = pol(190, a)
            o.append(f'<line x1="{CX}" y1="{CY}" x2="{x:.1f}" y2="{y:.1f}" stroke="#a59f8f" stroke-width="3.5"/>')
        o.append(f'<circle cx="{CX}" cy="{CY}" r="24" fill="none" stroke="#b8912a" stroke-width="1.5" stroke-dasharray="3 3"/>')
        o.append(f'<circle cx="{CX}" cy="{CY}" r="12" fill="#b8912a" stroke="#fff" stroke-width="2"/></g>')
    # Forêts : zones de recherche (contour flou)
    if 'forets' in show:
        o.append('<g class="ly-forets">')
        for n, a, y in FORETS:
            if not vis(y):
                continue
            x, yy = pol(158, a + 30)
            op = '.75' if mature else '.45'
            o.append(f'<g data-y="{y}"><ellipse cx="{x:.1f}" cy="{yy:.1f}" rx="30" ry="22" fill="#3f8f55" opacity="{op}" filter="url(#{uid}f)"/>'
                     f'<ellipse cx="{x:.1f}" cy="{yy:.1f}" rx="30" ry="22" fill="none" stroke="#2f7d4f" stroke-width="1.5" stroke-dasharray="4 3"/>'
                     f'<text x="{x:.1f}" y="{yy + 4:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="#1d5a33" font-family="system-ui">F{n}</text></g>')
        for a in RAD[::2]:
            if not vis(2040):
                break
            x1, y1 = pol(30, a); x2, y2 = pol(175, a)
            o.append(f'<line data-y="2040" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#5fa06a" stroke-width="7" opacity=".45" stroke-linecap="round"/>')
        o.append('</g>')
    # Projet : centres de secteur, contournement, pôles
    if 'projet' in show:
        o.append('<g class="ly-projet">')
        for a in RAD:
            if not vis(2035):
                break
            x, y = pol(72, a + 30)
            o.append(f'<circle data-y="2035" cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#2563a8" stroke="#fff" stroke-width="2"/>')
        if vis(2040):
            o.append(f'<circle data-y="2040" cx="{CX}" cy="{CY}" r="136" fill="none" stroke="#2563a8" stroke-width="3" stroke-dasharray="8 5"/>')
        for c, lab, a, y in POLES:
            if not vis(y):
                continue
            x, yy = pol(150, a)
            o.append(f'<g data-y="{y}"><rect x="{x - 14:.1f}" y="{yy - 11:.1f}" width="28" height="22" rx="5" fill="#2563a8"/>'
                     f'<text x="{x:.1f}" y="{yy + 4:.1f}" text-anchor="middle" font-size="10" font-weight="800" fill="#fff" font-family="system-ui">{c}</text></g>')
        o.append('</g>')
    if magal:
        o.append('<g class="ly-magal">')
        for a in RAD:
            x1, y1 = pol(125, a + 30); x2, y2 = pol(34, a + 30)
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#b8912a" stroke-width="3" stroke-dasharray="2 4" stroke-linecap="round"/>')
            x3, y3 = pol(128, a + 30)
            o.append(f'<rect x="{x3 - 13:.1f}" y="{y3 - 9:.1f}" width="26" height="18" rx="4" fill="url(#{uid}h)" stroke="#b8912a"/>')
        for a in (60, 180, 300):
            x, y = pol(95, a)
            o.append(f'<g><rect x="{x - 8:.1f}" y="{y - 8:.1f}" width="16" height="16" rx="3" fill="#fff" stroke="#a8322a"/>'
                     f'<path d="M{x - 4:.1f},{y:.1f}h8M{x:.1f},{y - 4:.1f}v8" stroke="#a8322a" stroke-width="2.5"/></g>')
        o.append('</g>')
    o.append('<text x="352" y="352" text-anchor="end" font-size="8.5" fill="#8c8471" font-family="system-ui">Fond schématique · sans échelle ni orientation</text>')
    o.append('</svg>')
    return ''.join(o)

def phone(inner, nav='Carte', title='TOUBA 2050', extra_cls=''):
    items = [('◉', 'Carte'), ('☰', 'Couches'), ('◷', 'Temps'), ('▤', 'Tableau'), ('⋯', 'Plus')]
    navh = ''.join(f'<span class="{"on" if l == nav else ""}"><b>{i}</b>{l}</span>' for i, l in items)
    return (f'<div class="ph {extra_cls}"><div class="sb"><span>9:41</span><span>▮▮▮ ◔</span></div>'
            f'<div class="ab"><span class="lg">◆</span><span class="tt">{title}</span><span class="lang">FR</span></div>'
            f'<div class="scr-in">{inner}</div><div class="nav">{navh}</div></div>')

def badge(s):
    return f'<span class="badge s-{s.lower()}">{s}</span>'

def notes(lst):
    return '<ol class="ann">' + ''.join(f'<li>{x}</li>' for x in lst) + '</ol>'

def screen(ph, title, lst):
    return f'<div class="scr">{ph}<div class="exp"><h4>{title}</h4>{notes(lst)}</div></div>'

LEG = ('<div class="leg"><span><i class="k-ex"></i>Existant</span><span><i class="k-pr"></i>Projet (C)</span>'
       '<span><i class="k-fo"></i>Forêt — zone de recherche</span><span><i class="k-co"></i>Cœur sacré</span></div>')

S = []
S.append('''<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8"><title>TOUBA 2050 — Livrable 7 (source)</title>
<style>
/* Styles propres au livrable 7 : maquette de l'interface */
.mq7 .scr{display:flex;gap:28px;align-items:flex-start;flex-wrap:wrap;margin:18px 0}
.mq7 .exp{flex:1;min-width:240px}
.mq7 .exp h4{margin:4px 0 8px;font-family:system-ui,sans-serif;color:var(--green)}
.mq7 .ann{margin:0;padding-left:22px;font-size:15px}
.mq7 .ann li{margin:6px 0}
.mq7 .ph{width:300px;flex:none;border:10px solid #1d2622;border-radius:36px;overflow:hidden;background:#fff;box-shadow:0 14px 34px rgba(0,0,0,.18);font-family:system-ui,sans-serif;position:relative}
.mq7 .sb{display:flex;justify-content:space-between;font-size:11px;font-weight:700;padding:6px 16px 4px;color:#1d2622}
.mq7 .ab{display:flex;align-items:center;gap:8px;background:var(--green);color:#fff;padding:10px 12px;font-weight:800;font-size:14px}
.mq7 .ab .lg{color:#e8c76a}
.mq7 .ab .tt{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mq7 .ab .lang{font-size:11px;border:1px solid rgba(255,255,255,.5);border-radius:6px;padding:1px 6px}
.mq7 .scr-in{height:470px;overflow:hidden;position:relative;background:#f7f6f1}
.mq7 .nav{display:flex;border-top:1px solid var(--line);background:#fff}
.mq7 .nav span{flex:1;text-align:center;font-size:10px;color:#7b857f;padding:6px 0 8px}
.mq7 .nav span b{display:block;font-size:16px;font-weight:400}
.mq7 .nav span.on{color:var(--green);font-weight:800}
.mq7 svg.map{display:block;width:100%;height:auto}
.mq7 .chip{display:inline-flex;align-items:center;gap:4px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:4px 10px;font-size:11.5px;font-weight:700;color:var(--ink);box-shadow:0 2px 6px rgba(0,0,0,.08)}
.mq7 .chips{position:absolute;top:8px;left:8px;right:8px;display:flex;gap:6px;flex-wrap:wrap}
.mq7 .sheet{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:18px 18px 0 0;box-shadow:0 -6px 20px rgba(0,0,0,.12);padding:10px 14px 12px;font-size:12.5px}
.mq7 .sheet .grab{width:40px;height:4px;border-radius:4px;background:#d5d3ca;margin:0 auto 8px}
.mq7 .sheet h5{margin:0 0 6px;font-size:14px;color:var(--ink)}
.mq7 .sheet label{display:flex;align-items:center;gap:8px;padding:5px 0;border-bottom:1px solid #f0eee6}
.mq7 .sheet label small{margin-left:auto;color:var(--muted)}
.mq7 .badge{margin:0 4px 0 0;vertical-align:1px}
.mq7 .leg{display:flex;flex-wrap:wrap;gap:6px 12px;font-family:system-ui,sans-serif;font-size:12px;color:var(--muted);margin:8px 0}
.mq7 .leg i{display:inline-block;width:14px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.mq7 .k-ex{background:#a59f8f}.mq7 .k-pr{background:#2563a8}.mq7 .k-fo{background:#6aa577}.mq7 .k-co{background:#b8912a}
.mq7 .proj{position:absolute;left:8px;right:8px;top:8px;background:#2563a8;color:#fff;border-radius:10px;padding:6px 10px;font-size:11.5px;font-weight:700;text-align:center}
.mq7 .tbar{position:absolute;left:0;right:0;bottom:0;background:#fff;padding:10px 14px 14px;border-top:1px solid var(--line)}
.mq7 .tbar .tv{display:flex;justify-content:space-between;font-size:11px;color:var(--muted);margin-top:2px}
.mq7 .tbar .cur{font-size:13px;font-weight:800;color:var(--green);margin-bottom:4px}
.mq7 input[type=range]{width:100%;accent-color:#0b5d45}
.mq7 .fiche{padding:12px 14px;font-size:12.5px;height:100%;overflow:auto}
.mq7 .fiche h5{margin:2px 0 2px;font-size:16px;color:var(--ink)}
.mq7 .fiche .ty{font-size:11.5px;color:var(--muted);margin-bottom:8px}
.mq7 .fiche dl{margin:0;display:grid;grid-template-columns:96px 1fr;gap:6px 8px}
.mq7 .fiche dt{color:var(--muted);font-weight:600}
.mq7 .fiche dd{margin:0;color:var(--ink)}
.mq7 .na{color:#8a5a00;font-weight:700}
.mq7 .btns{display:flex;gap:6px;margin-top:10px;flex-wrap:wrap}
.mq7 .btn{background:var(--green);color:#fff;border-radius:8px;padding:6px 10px;font-size:11.5px;font-weight:700}
.mq7 .btn.ghost{background:#fff;color:var(--green);border:1px solid var(--green)}
.mq7 .cmp{position:relative}
.mq7 .cmp .top{position:absolute;inset:0 auto 0 0;width:50%;overflow:hidden;border-right:3px solid #fff;box-shadow:2px 0 6px rgba(0,0,0,.2)}
.mq7 .cmp .top svg{width:280px}
.mq7 .cmp .lab{position:absolute;bottom:8px;font-size:11px;font-weight:800;background:rgba(255,255,255,.9);border-radius:6px;padding:2px 6px}
.mq7 .home{padding:18px 16px;font-size:13px}
.mq7 .home .hero{background:linear-gradient(135deg,#0b5d45,#167a5a);color:#fff;border-radius:16px;padding:16px;margin-bottom:12px}
.mq7 .home .hero b{display:block;font-size:20px;margin-bottom:4px}
.mq7 .home .big{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:11px 12px;margin-bottom:8px;font-weight:700;color:var(--ink)}
.mq7 .home .big i{font-style:normal;width:30px;height:30px;border-radius:8px;display:grid;place-items:center;background:#e7f2ec;color:var(--green)}
.mq7 .home .stx{font-size:11.5px;color:var(--muted);line-height:1.6;margin-top:10px}
.mq7 .dk{border:1px solid #cfcdc3;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 14px 34px rgba(0,0,0,.14);font-family:system-ui,sans-serif;margin:16px 0}
.mq7 .dk .wb{display:flex;align-items:center;gap:6px;padding:8px 12px;background:#eceae3;font-size:11.5px;color:#666}
.mq7 .dk .wb i{width:10px;height:10px;border-radius:50%;background:#d5d3ca;display:inline-block}
.mq7 .dk .wb .url{margin-left:12px;background:#fff;border-radius:6px;padding:2px 10px;flex:1;max-width:360px}
.mq7 .dkwrap{overflow-x:auto}
.mq7 .dk .bd{display:grid;grid-template-columns:200px 1fr 260px;min-width:780px;min-height:430px}
.mq7 .dk .side{border-right:1px solid var(--line);padding:12px;font-size:12.5px;background:#fbfaf6}
.mq7 .dk .side h6,.mq7 .dk .rp h6{margin:8px 0 6px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.mq7 .dk .side label{display:flex;gap:6px;align-items:center;padding:3px 0}
.mq7 .dk .mid{position:relative;background:#ece6d6;display:flex;align-items:center;justify-content:center}
.mq7 .dk .mid svg{max-width:430px}
.mq7 .dk .rp{border-left:1px solid var(--line)}
.mq7 .kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:14px;min-width:780px}
.mq7 .kpi{border:1px solid var(--line);border-radius:12px;padding:12px;background:#fff;font-size:12.5px}
.mq7 .kpi .v{font-size:22px;font-weight:800;color:var(--ink);margin:4px 0}
.mq7 .kpi .v.nd{font-size:15px;color:#8a5a00}
.mq7 .kpi .m{color:var(--muted);font-size:11.5px;line-height:1.5}
.mq7 .kpi h6{margin:0;font-size:12px;color:var(--green)}
.mq7 .bars div{height:12px;border-radius:4px;background:#e2e0d6;margin:6px 0}
.mq7 .q{width:100%;border-collapse:collapse;font-size:12.5px}
.mq7 .q td,.mq7 .q th{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left}
.mq7 .q th{background:#f3f1ea;color:var(--muted);font-size:11px;text-transform:uppercase;letter-spacing:.05em}
.mq7 .ex{display:inline-block;background:#fdf0d2;color:#8a5a00;border-radius:6px;padding:1px 7px;font-size:11px;font-weight:800}
.mq7 .sw{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}
.mq7 .sw div{border-radius:12px;padding:40px 10px 10px;color:#fff;font-family:system-ui,sans-serif;font-size:12px;font-weight:700}
.mq7 .sw div span{display:block;font-weight:400;opacity:.85}
@media(max-width:700px){.mq7 .ph{margin:0 auto}.mq7 .sw{grid-template-columns:1fr 1fr}}
</style></head>
<body>
<main>
<header class="cover">
  <div class="kicker">TOUBA 2050 · Plan directeur et plateforme numérique</div>
  <h1>Livrable 7 — Maquette de l'interface</h1>
  <div class="subtitle">Le premier aperçu visuel de l'application TOUBA 2050, sur téléphone et sur ordinateur : accueil, carte, couches, fiche, curseur du temps, comparaison, 3D, mode Magal, tableau de bord et espace de validation. Certains écrans se manipulent.</div>
  <div class="meta">
    <span><b>Version</b> 1.0 — document de travail</span>
    <span><b>Date</b> 8 décembre 2026</span>
    <span><b>Périmètre</b> plateforme numérique TOUBA 2050</span>
    <span><b>Statut</b> soumis à validation du porteur du projet</span>
    <span><b>Suite</b> Livrable 8 — Plan de construction</span>
  </div>
</header>
<div class="mq7">
''')

S.append('''<section id="lecture" data-desc="Ce qu'est une maquette — et ce qu'elle n'est pas">
<h2><span class="num">0</span>Comment lire cette maquette</h2>
<p>Une maquette montre <b>à quoi ressemblera</b> l'application et <b>comment on s'en servira</b>, avant de la construire. Elle permet de corriger l'apparence et l'ergonomie à moindre coût.</p>
<div class="box red">
  <div class="bt">Ce que cette maquette n'est pas</div>
  <b>La carte n'est pas la vraie carte de Touba.</b> C'est un <b>fond schématique</b>, sans échelle ni orientation, qui reprend le schéma de principe du livrable 3 : il montre comment les informations s'afficheront, pas où elles se trouvent. Dans l'application, il sera remplacé par les données sourcées (livrable 6). Les seuls chiffres affichés sont ceux du livrable 1, avec leur source et leur statut ; les exemples sans donnée réelle sont marqués <span class="ex">EXEMPLE</span> et ne contiennent aucun chiffre.
</div>
<p>Les écrans marqués <b>« À essayer »</b> se manipulent : couches à allumer, curseur du temps, rideau de comparaison.</p>
</section>
''')

sw = [('#0b5d45', 'Vert Touba', 'barres, boutons'), ('#b8912a', 'Or', 'cœur sacré, Magal'), ('#f3efe3', 'Sable', 'fond'), ('#1c2622', 'Encre', 'textes')]
S.append('''<section id="charte-graphique" data-desc="Couleurs, codes visuels, statuts">
<h2><span class="num">1</span>Le langage visuel</h2>
<p>Une identité sobre et digne : vert et or, fond sable, typographie lisible. Aucune image de personne n'est nécessaire à l'interface ; toute illustration future respectera la charte.</p>
<div class="sw">''' + ''.join(f'<div style="background:{c};{"color:#1c2622;border:1px solid #e2e0d6" if c == "#f3efe3" else ""}">{n}<span>{u} · {c}</span></div>' for c, n, u in sw) + '''</div>
<h3>Les codes de la carte</h3>''' + LEG + '''
<table>
<tr><th style="width:24%">Élément</th><th>Représentation</th></tr>
<tr><td><b>Existant</b></td><td>Gris, traits pleins.</td></tr>
<tr><td><b>Projet</b> (statut C)</td><td>Bleu ; contournement en pointillés ; pôles en pastilles carrées.</td></tr>
<tr><td><b>Zone de recherche</b></td><td>Contour flou et pointillé : l'emplacement n'est pas fixé.</td></tr>
<tr><td><b>Statuts</b></td><td>''' + badge('A') + 'vérifiée ' + badge('B') + 'à vérifier ' + badge('C') + 'proposition ' + badge('D') + '''hypothèse — toujours à côté de la donnée.</td></tr>
<tr><td><b>Projection</b></td><td>Bandeau bleu permanent dès que le curseur dépasse aujourd'hui.</td></tr>
</table>
</section>
''')

home = phone('''<div class="home"><div class="hero"><b>TOUBA 2050</b>La carte vivante de tout Touba : la ville d'aujourd'hui et son plan directeur.</div>
<div class="big"><i>◉</i>Explorer la carte</div><div class="big"><i>▤</i>Tableau de bord</div><div class="big"><i>◷</i>Voyager dans le temps</div><div class="big"><i>❑</i>Bibliothèque des livrables</div>
<div class="stx">''' + badge('A') + 'vérifiée ' + badge('B') + 'à vérifier ' + badge('C') + 'proposition ' + badge('D') + '''hypothèse<br>Document de travail, non officiel.</div>
<div class="stx">Langue : <b>Français</b> · Wolof · العربية <i>(à valider)</i></div></div>''', nav='Plus')
S.append('<section id="accueil" data-desc="Le premier écran sur téléphone"><h2><span class="num">2</span>L\'accueil</h2>' + screen(home, 'Ce que voit le visiteur', [
    'Une phrase qui dit ce qu\'est la plateforme.',
    'Quatre grandes entrées, utilisables d\'un pouce : carte, tableau de bord, temps, bibliothèque.',
    'Le rappel des statuts A, B, C, D dès l\'accueil.',
    'Le choix de la langue (wolof et arabe à valider).',
    'La barre du bas, identique sur tous les écrans.']) + '</section>')

layers_sheet = '''<div class="sheet"><div class="grab"></div><h5>Couches</h5>
<label><input type="checkbox" checked data-layer="ref"> Référence (quartiers, rues)<small>''' + badge('B') + '''</small></label>
<label><input type="checkbox" checked data-layer="exist"> Existant (routes, cœur)<small>''' + badge('B') + '''</small></label>
<label><input type="checkbox" checked data-layer="projet"> Projet (pôles, secteurs)<small>''' + badge('C') + '''</small></label>
<label><input type="checkbox" checked data-layer="forets"> Forêts et corridors<small>''' + badge('C') + '''</small></label></div>'''
carte = phone('<div style="position:relative">' + map_svg('m1') + '<div class="chips"><span class="chip">⌕ Rechercher un quartier…</span></div></div>' + layers_sheet, nav='Couches')
S.append('<section id="carte" data-desc="À essayer : la carte et ses couches"><h2><span class="num">3</span>La carte et les couches</h2><p><span class=\"tag h-ct\">À essayer</span> Cet écran se manipule.</p>' + screen(carte, 'Cochez et décochez les couches', [
    'La carte occupe l\'écran ; le panneau des couches se replie vers le bas.',
    'Chaque couche affiche son statut (ici B pour l\'existant issu de données ouvertes, C pour le projet).',
    'L\'existant (gris) et le projet (bleu) ne se confondent jamais.',
    'Les forêts apparaissent en <b>zones de recherche</b> floues : leur emplacement n\'est pas fixé.',
    'La recherche permet de trouver un quartier par son nom (liste officielle à obtenir).']) + LEG + '</section>')

fiche = phone('''<div class="fiche"><div style="height:6px"></div><h5>Forêt n° 3 — Recherche et pépinières</h5>
<div class="ty">Forêt · Pôle écologique · Domaine D10 · Niveau territoire</div>
<div style="margin-bottom:8px">''' + badge('C') + '''Proposition du projet <span class="tag h-ct">Court terme</span></div>
<dl>
<dt>Fonction</dt><dd>Produire les plants et le savoir pour les deux autres forêts et les quartiers.</dd>
<dt>Localisation</dt><dd class="na">Zone de recherche — non définie</dd>
<dt>Superficie</dt><dd class="na">Non estimée</dd>
<dt>Coût</dt><dd class="na">Non estimé</dd>
<dt>Premières actions</dt><dd>Pépinière pilote, parcelles d'essai, station de mesure.</dd>
<dt>Dépend de</dt><dd>Eau · Foncier</dd>
<dt>Charte</dt><dd>À valider</dd>
<dt>Sources</dt><dd>Livrable 4, sections 5 et 9</dd>
<dt>Historique</dt><dd>Créée le 8 déc. 2026</dd>
</dl>
<div class="btns"><span class="btn">Voir sur la carte</span><span class="btn ghost">Sources</span><span class="btn ghost">Imprimer</span></div></div>''', nav='Carte', title='Fiche')
S.append('<section id="fiche" data-desc="La fiche d\'un projet, rubrique par rubrique"><h2><span class="num">4</span>La fiche projet</h2>' + screen(fiche, 'Exemple réel tiré du livrable 4', [
    'En tête : nom, type, rattachement (pôle, domaine, niveau) et statut.',
    'Ce qui n\'est pas connu est écrit en clair : « non définie », « non estimé » — jamais un chiffre inventé.',
    'Les dépendances (eau, foncier) rappellent ce qui conditionne le projet.',
    'La conformité à la charte et les sources sont toujours visibles.',
    'Sur ordinateur, la fiche s\'ouvre dans un panneau à droite de la carte (écran 10).']) + '</section>')

temps = phone('<div style="position:relative">' + map_svg('m2') + '<div class="proj">Projection — proposition du projet, non officielle</div></div>'
              '<div class="tbar"><div class="cur">Horizon : <span class="tval">2050</span></div>'
              '<input class="tslider" type="range" min="0" max="3" step="1" value="3"><div class="tv"><span>Aujourd\'hui</span><span>2035</span><span>2040</span><span>2050</span></div></div>', nav='Temps')
S.append('<section id="temps" data-desc="À essayer : le curseur 2035 – 2040 – 2050"><h2><span class="num">5</span>Le curseur du temps</h2><p><span class=\"tag h-ct\">À essayer</span> Cet écran se manipule.</p>' + screen(temps, 'Faites glisser le curseur', [
    '<b>Aujourd\'hui</b> : seulement l\'existant.',
    '<b>2035</b> : centres de secteur, pôles santé et agriculture, forêt n° 3 (pépinières) — selon le phasage proposé.',
    '<b>2040</b> : contournement, pôles savoir et logistique, forêts n° 1 et 2, corridors verts.',
    '<b>2050</b> : pôle industriel ; ensemble du plan.',
    'Dès qu\'on dépasse aujourd\'hui, le bandeau bleu « Projection » s\'affiche.',
    'Les horizons affichés ici illustrent le principe ; ils viendront du phasage validé.']) + '</section>')

cmp_in = ('<div class="cmp">' + map_svg('m3', maxyear=2026) + '<div class="top">' + map_svg('m4', mature=True) + '</div>'
          '<span class="lab" style="left:8px">2050</span><span class="lab" style="right:8px">Aujourd\'hui</span></div>'
          '<div class="tbar"><div class="cur">Rideau de comparaison</div><input class="cslider" type="range" min="0" max="100" value="50"></div>')
S.append('<section id="comparaison" data-desc="À essayer : avant / après avec un rideau"><h2><span class="num">6</span>La comparaison avant / après</h2><p><span class=\"tag h-ct\">À essayer</span> Cet écran se manipule.</p>'
         + screen(phone(cmp_in, nav='Temps'), 'Déplacez le rideau', [
             'Deux états de la ville superposés : à gauche 2050, à droite aujourd\'hui.',
             'Le rideau se déplace au doigt.',
             'Dans l\'application, on pourra aussi comparer deux images satellite datées pour voir l\'évolution passée de Touba.']) + '</section>')

# 3D isométrique schématique
def iso(x, y, z=0):
    return 300 + (x - y) * 0.87, 50 + (x + y) * 0.5 - z
def box(x, y, w, d, h, top, l, r, op=1):
    p = lambda *a: '%.1f,%.1f' % iso(*a)
    s = f'<g opacity="{op}">'
    s += f'<polygon points="{p(x, y + d, 0)} {p(x + w, y + d, 0)} {p(x + w, y + d, h)} {p(x, y + d, h)}" fill="{l}"/>'
    s += f'<polygon points="{p(x + w, y, 0)} {p(x + w, y + d, 0)} {p(x + w, y + d, h)} {p(x + w, y, h)}" fill="{r}"/>'
    s += f'<polygon points="{p(x, y, h)} {p(x + w, y, h)} {p(x + w, y + d, h)} {p(x, y + d, h)}" fill="{top}"/></g>'
    return s
g = ['<svg viewBox="0 0 600 340" style="width:100%;display:block;background:#ece6d6" role="img" aria-label="Aperçu 3D schématique">']
g.append('<polygon points="%s" fill="#f6f2e8" stroke="#d6cdb5"/>' % ' '.join('%.1f,%.1f' % iso(*c) for c in [(0, 0), (260, 0), (260, 260), (0, 260)]))
items = []
for i in range(7):
    for j in range(7):
        if 2 <= i <= 4 and 2 <= j <= 4:
            continue
        if (i, j) in ((5, 0), (6, 0), (5, 1), (6, 1), (0, 5), (1, 5)):
            continue
        h = 8 + ((i * 7 + j * 3) % 5) * 4
        items.append((i + j, box(12 + i * 34, 12 + j * 34, 20, 20, h, '#d9d4c7', '#b9b3a4', '#c9c3b4')))
items.append((5.5, box(182, 14, 54, 52, 40, '#7fa7d8', '#2563a8', '#3f78bf', .8)))
items.append((5.6, box(14, 184, 52, 20, 26, '#7fa7d8', '#2563a8', '#3f78bf', .8)))
for k, (ci, cj) in enumerate([(0.3, 6.8), (6.8, 0.3), (6.6, 6.6)]):
    x, y = iso(12 + ci * 34, 12 + cj * 34)
    items.append((ci + cj, f'<g><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="26" ry="13" fill="#3f8f55" opacity=".35"/><circle cx="{x - 8:.1f}" cy="{y - 10:.1f}" r="9" fill="#3f8f55"/><circle cx="{x + 7:.1f}" cy="{y - 14:.1f}" r="11" fill="#2f7d4f"/><circle cx="{x:.1f}" cy="{y - 4:.1f}" r="8" fill="#5fa06a"/></g>'))
for _, s in sorted(items, key=lambda t: t[0]):
    g.append(s)
cx, cy = iso(124, 124)
g.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="40" ry="20" fill="#fff6dc" stroke="#b8912a" stroke-width="2" stroke-dasharray="5 4"/>')
g.append(f'<text x="{cx:.1f}" y="{cy - 1:.1f}" text-anchor="middle" font-family="system-ui" font-size="9.5" font-weight="800" fill="#7a5d12">Lieux saints</text>')
g.append(f'<text x="{cx:.1f}" y="{cy + 10:.1f}" text-anchor="middle" font-family="system-ui" font-size="8.5" fill="#7a5d12">non modélisés</text>')
g.append('<text x="590" y="332" text-anchor="end" font-family="system-ui" font-size="10" fill="#8c8471">Aperçu schématique · volumes sans échelle</text></svg>')
S.append('''<section id="trois-d" data-desc="L'aperçu 3D : existant, projets, lieux saints">
<h2><span class="num">7</span>La vue 3D</h2>
<div class="dk"><div class="wb"><i></i><i></i><i></i><span class="url">touba2050 · Vue 3D</span></div>''' + ''.join(g) + '''</div>
<table>
<tr><th style="width:26%">Élément</th><th>Représentation</th></tr>
<tr><td><b>Bâtiments existants</b></td><td>Volumes gris simples ; hauteurs estimées marquées ''' + badge('D') + '''.</td></tr>
<tr><td><b>Projets</b></td><td>Volumes bleus translucides : un volume de principe, pas un bâtiment dessiné.</td></tr>
<tr><td><b>Forêts</b></td><td>Masses arborées stylisées, dans leurs zones de recherche.</td></tr>
<tr><td><b>Lieux saints</b></td><td><b>Aucun modèle</b> sans validation des autorités religieuses : seule une emprise neutre est montrée.</td></tr>
</table>
</section>''')

magal = phone('<div style="position:relative">' + map_svg('m5', show=('ref', 'exist'), magal=True) +
              '<div class="proj" style="background:#b8912a">Mode Grand Magal activé</div></div>'
              '<div class="sheet"><div class="grab"></div><h5>Grand Magal</h5>'
              '<label>⇢ Axes piétons vers les lieux saints<small>' + badge('C') + '</small></label>'
              '<label>▨ Zones d\'accueil et parkings<small>' + badge('C') + '</small></label>'
              '<label>✚ Postes de secours<small>' + badge('C') + '</small></label>'
              '<label style="border:0;color:var(--muted)">Fréquentation : <b style="color:#8a5a00">&nbsp;non affichée sans source officielle</b></label></div>', nav='Carte')
S.append('<section id="magal" data-desc="La bascule en double régime"><h2><span class="num">8</span>Le mode Magal</h2>' + screen(magal, 'Un bouton, une autre ville', [
    'Les couches du projet s\'effacent ; les couches Magal apparaissent.',
    'Axes piétons vers le cœur, zones d\'accueil et parkings sur la couronne, postes de secours.',
    'Le bandeau or signale le changement de régime.',
    'Aucun chiffre de fréquentation sans source officielle.']) + '</section>')

kp = [('Population — commune de Touba Mosquée', '1 120 824', 'habitants · RGPH 2023 · vie-publique.sn, citypopulation.de (d\'après l\'ANSD)', 'B'),
      ('Population — département de Mbacké', '1 359 757', 'habitants · territoire distinct · dakaractu.com citant l\'ANSD', 'B'),
      ('Fluor dans les forages (nappe du Maastrichtien)', '2,6 mg/L', 'teneur moyenne · bassin arachidier, pas spécifiquement Touba · PEPAM / CTB 2013 · à actualiser', 'B'),
      ('Taux de survie des arbres', None, 'Sera mesuré après les premières plantations', None),
      ('Quartiers dotés d\'un espace ombragé', None, 'Liste officielle des quartiers à obtenir', None),
      ('Population — agglomération Touba–Mbacké', None, 'Aucune donnée fiable trouvée', None)]
kh = ''
for t, v, m, s in kp:
    vv = f'<div class="v">{v}</div>' if v else '<div class="v nd">Non disponible</div>'
    kh += f'<div class="kpi"><h6>{t}</h6>{vv}<div class="m">{(badge(s) if s else "")}{m}</div></div>'
kh += '<div class="kpi" style="grid-column:span 3"><h6>Avancement des projets par statut <span class="ex">EXEMPLE</span></h6><div class="bars"><div style="width:80%"></div><div style="width:55%"></div><div style="width:30%"></div><div style="width:12%"></div></div><div class="m">Idée · étude · validé · réalisé — barres sans valeur : les données réelles viendront des fiches.</div></div>'
S.append('''<section id="tableau" data-desc="Les indicateurs, avec source, date et statut">
<h2><span class="num">9</span>Le tableau de bord</h2>
<div class="dkwrap"><div class="dk" style="min-width:780px"><div class="wb"><i></i><i></i><i></i><span class="url">touba2050 · Tableau de bord</span></div><div class="kpis">''' + kh + '''</div></div></div>
<p>Les trois chiffres affichés sont ceux du livrable 1, avec leur source, leur date, leur territoire et leur statut <span class="badge s-b">B</span>. Les trois populations ne sont <b>jamais additionnées ni mélangées</b>. Quand aucune donnée fiable n'existe, la case dit <b>« Non disponible »</b>.</p>
</section>''')

dk_side = ('<div class="side"><h6>Couches</h6>'
           '<label><input type="checkbox" checked disabled> Référence ' + badge('B') + '</label>'
           '<label><input type="checkbox" checked disabled> Existant ' + badge('B') + '</label>'
           '<label><input type="checkbox" checked disabled> Projet ' + badge('C') + '</label>'
           '<label><input type="checkbox" checked disabled> Forêts ' + badge('C') + '</label>'
           '<label><input type="checkbox" disabled> Grand Magal</label>'
           '<label><input type="checkbox" disabled> Risques et eau</label>'
           '<h6>Filtre</h6><label><input type="checkbox" disabled> Données A seulement</label>'
           '<h6>Horizon</h6><input type="range" min="0" max="3" value="3" disabled><div style="font-size:11px;color:#5f6b66">Aujourd\'hui · 2035 · 2040 · 2050</div></div>')
dk_right = ('<div class="rp"><div class="fiche"><h6>Fiche</h6><h5>Pôle sanitaire</h5><div class="ty">Pôle 7 · Domaine D16 · Niveau ville</div>'
            '<div style="margin-bottom:8px">' + badge('C') + 'Proposition <span class="tag h-ct">Court</span> → <span class="tag h-mt">Moyen</span></div>'
            '<dl><dt>Vocation</dt><dd>Hôpitaux, centres spécialisés, urgences.</dd><dt>Critères</dt><dd>Accès rapide depuis tous les secteurs ; proximité de l\'université.</dd>'
            '<dt>Localisation</dt><dd class="na">Zone de recherche</dd><dt>Coût</dt><dd class="na">Non estimé</dd><dt>Sources</dt><dd>Livrable 3, section 5</dd></dl>'
            '<div class="btns"><span class="btn">Sources</span><span class="btn ghost">Historique</span></div></div></div>')
S.append('''<section id="ordinateur" data-desc="L'écran complet sur ordinateur">
<h2><span class="num">10</span>La vue ordinateur</h2>
<div class="dkwrap"><div class="dk"><div class="wb"><i></i><i></i><i></i><span class="url">touba2050 · Carte de tout Touba</span></div><div class="bd">''' + dk_side + '<div class="mid">' + map_svg('m6') + '</div>' + dk_right + '''</div></div></div>
<p>Sur grand écran, les trois zones sont visibles en même temps : <b>couches et filtres</b> à gauche, <b>carte</b> au centre, <b>fiche</b> à droite. Le filtre « Données A seulement » montre ce qui est réellement établi.</p>
</section>''')

S.append('''<section id="validation" data-desc="L'espace de travail des experts et du porteur">
<h2><span class="num">11</span>L'espace de validation</h2>
<div class="dkwrap"><div class="dk" style="min-width:780px"><div class="wb"><i></i><i></i><i></i><span class="url">touba2050 · Espace de travail (connecté)</span></div>
<div style="padding:14px"><div style="display:flex;gap:8px;margin-bottom:10px;font-size:12px"><span class="chip">À vérifier · sources</span><span class="chip">Contrôle de la charte</span><span class="chip">Validation du porteur</span><span class="chip">Avis religieux</span><span class="chip">Publié</span></div>
<table class="q"><tr><th>Élément</th><th>Demande</th><th>Étape</th><th>Action</th></tr>
<tr><td><b>Autoroute Ila Touba</b></td><td>Passage ''' + badge('B') + '→ ' + badge('A') + '''— fiche AGEROUTE à consulter directement</td><td>Vérification des sources</td><td><span class="btn">Ouvrir</span></td></tr>
<tr><td><b>Forêt n° 3</b></td><td>Publication de la fiche</td><td>Contrôle de la charte</td><td><span class="btn">Ouvrir</span></td></tr>
<tr><td><b>Abords du cœur sacré</b></td><td>Règles d'activités admises</td><td>Avis religieux</td><td><span class="btn ghost">En attente</span></td></tr>
</table>
<div style="font-size:11.5px;color:#5f6b66;margin-top:8px"><span class="ex">EXEMPLE</span> File d'attente illustrative, construite à partir des points à valider des livrables.</div></div></div></div>
<p>Chaque ligne suit le circuit du livrable 5 ; chaque décision est enregistrée avec son auteur et sa date.</p>
</section>''')

S.append('''<section id="valider" data-desc="Points à soumettre plus tard">
<h2><span class="num">12</span>Points à valider plus tard</h2>
<table>
<tr><th style="width:5%">N°</th><th>Point</th></tr>
<tr><td>1</td><td>Le langage visuel (vert, or, sable) et les codes de la carte.</td></tr>
<tr><td>2</td><td>Les quatre entrées de l'accueil et la barre du bas.</td></tr>
<tr><td>3</td><td>La représentation des lieux saints en 3D (aucun modèle sans validation).</td></tr>
<tr><td>4</td><td>Les indicateurs du tableau de bord.</td></tr>
<tr><td>5</td><td>Les langues proposées.</td></tr>
</table>
</section>
<section id="suite" data-desc="Livrable 8">
<h2><span class="num">13</span>Prochaine étape</h2>
<div class="box green"><div class="bt">Après votre validation</div><b>Livrable 8 — Plan de construction</b> : les étapes de développement de l'application, version par version, avec ce qu'il faut réunir (données, équipe, validations) avant chacune.</div>
<p>Sources : chiffres du tableau de bord repris du livrable 1 (voir ses sources) ; contenu des fiches repris des livrables 3 et 4.</p>
</section>
</div>
<script>
(function(){
  var ys=[2026,2035,2040,2050];
  document.querySelectorAll('.mq7 [data-layer]').forEach(function(cb){
    cb.addEventListener('change',function(){
      cb.closest('.ph').querySelectorAll('.ly-'+cb.dataset.layer).forEach(function(g){g.style.display=cb.checked?'':'none';});
    });
  });
  document.querySelectorAll('.mq7 .tslider').forEach(function(r){
    var ph=r.closest('.ph');
    function f(){var y=ys[r.value];
      ph.querySelectorAll('[data-y]').forEach(function(e){e.style.display=(+e.dataset.y<=y)?'':'none';});
      ph.querySelector('.proj').style.display=y>2026?'':'none';
      ph.querySelector('.tval').textContent=y>2026?y:'Aujourd\\u2019hui';}
    r.addEventListener('input',f);f();
  });
  document.querySelectorAll('.mq7 .cslider').forEach(function(r){
    var t=r.closest('.ph').querySelector('.cmp .top');
    function f(){t.style.width=r.value+'%';}
    r.addEventListener('input',f);f();
  });
})();
</script>
<footer>TOUBA 2050 — Livrable 7 · Maquette de l'interface · Version 1.0 du 8 décembre 2026 · Document de travail, non officiel, soumis à validation. Fond de carte schématique, sans échelle ni orientation : ce n'est pas la carte réelle de Touba.</footer>
</main>
</body>
</html>''')

open(OUT, 'w', encoding='utf-8').write('\n'.join(S))
print('ok', OUT)
