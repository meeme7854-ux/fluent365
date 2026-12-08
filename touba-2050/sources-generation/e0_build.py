# Génère etape-00-source.html : insère le registre des sources tiré des livrables.
# Usage : python3 e0_build.py
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TYPES = [(('ansd.sn','vie-publique.sn','ageroute.sn'),'Institutionnelle','Consulter directement le document officiel'),
         (('pseau.org','fao.org','cirad.fr'),'Technique / scientifique','Vérifier la date et le territoire couverts'),
         (('wikipedia.org','populationreview.org','climate-zone.com','weatherandclimate','citypopulation.de'),'Secondaire','Remplacer par la source primaire'),]
def typ(urls):
    for doms,t,a in TYPES:
        if all(any(d in u for d in doms) for u in urls): return t,a
    for doms,t,a in TYPES[:1]:
        if any(any(d in u for d in doms) for u in urls): return 'Institutionnelle + autres',a
    return 'Presse','Confirmer auprès de l\'acteur ou de la source officielle'
rows=[]
for f in sorted(glob.glob('livrable-0*-source.html')):
    n=re.search(r'livrable-0(\d)',f).group(1)
    for ul in re.findall(r'<ul class="sources">(.*?)</ul>',open(f,encoding='utf-8').read(),re.S):
        for li in re.findall(r'<li>(.*?)</li>',ul,re.S):
            urls=re.findall(r'href="([^"]+)"',li)
            if not urls: continue
            sujet=re.split(r'\s+—\s+',re.sub(r'\s+',' ',li))[0]
            links=' ; '.join(f'<a href="{u}">{re.sub(r"^https?://(www\.)?","",u).split("/")[0]}</a>' for u in urls)
            t,a=typ(urls)
            rows.append(f'<tr><td>SRC-{len(rows)+1:03d}</td><td>{sujet}</td><td>{links}</td><td>L{n}</td><td>{t}</td><td>{a}</td></tr>')
tbl=('<table><tr><th style="width:8%">Code</th><th>Sujet</th><th style="width:20%">Lien(s)</th><th style="width:6%">Livr.</th>'
     '<th style="width:14%">Type</th><th style="width:22%">Action pour le statut A</th></tr>'+''.join(rows)+'</table>')
s=open('etape-00-template.html',encoding='utf-8').read().replace('<!--REGISTRE-->',tbl)
open('etape-00-source.html','w',encoding='utf-8').write(s)
print('ok',len(rows),'sources')
