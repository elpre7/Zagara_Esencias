# The old address on GitHub Pages only leads to the same page of the shop, with its ?aroma= and its #part.
# Usage, from the repository root: python3 -B src/old.py /Zagara_Esencias <new folder>
import re,sys
from pathlib import Path
prefix,out=sys.argv[1].rstrip('/'),Path(sys.argv[2])
D=Path('dist')
base=re.search('<link rel="canonical" href="([^"]+)/">',(D/'index.html').read_text(encoding='utf-8'))[1]
for f in D.rglob('*.html'):
 u='/' if f.name=='404.html' else '/'+f.relative_to(D).as_posix()[:-10]
 to=out/f.relative_to(D);to.parent.mkdir(parents=True,exist_ok=True)
 to.write_text(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zagara</title><link rel="canonical" href="{base+u}">
<script>location.replace('{base}'+(location.pathname.slice({len(prefix)})||'/')+location.search+location.hash)</script><noscript><meta http-equiv="refresh" content="0;url={base+u}"></noscript></head>
<body><p>Zagara está ahora en <a href="{base+u}">zagara.es</a></p></body></html>
''',encoding='utf-8')
