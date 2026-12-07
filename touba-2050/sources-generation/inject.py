# Usage: python3 inject.py fichier.html entrees.html  [id=description ...]
import sys,re
f,snip=sys.argv[1],sys.argv[2]; s=open(f,encoding='utf-8').read(); sn=open(snip,encoding='utf-8').read()
s=re.sub(r'<!-- ENTREES:BEGIN.*?ENTREES:END -->\n?','',s,flags=re.S)
for kv in sys.argv[3:]:
    k,v=kv.split('=',1)
    s=re.sub(r'<section id="%s"( data-desc="[^"]*")?>'%re.escape(k),'<section id="%s" data-desc="%s">'%(k,v.replace('"','&quot;')),s,count=1)
s=s.replace('</body>',sn+'</body>',1)
open(f,'w',encoding='utf-8').write(s)
