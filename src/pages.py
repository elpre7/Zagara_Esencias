# Copies dist and prefixes its root paths, so the site works under /<repository>/ on GitHub Pages.
# Usage, from the repository root: python3 -B src/pages.py /Zagara_Esencias <new folder>
import hashlib,re,shutil,sys
from pathlib import Path
prefix,out=sys.argv[1].rstrip('/'),Path(sys.argv[2])
# The legal notice needs the real details of the seller: without them the web online stays as it was.
if '[PENDIENTE]' in Path('dist/aviso-legal/index.html').read_text():sys.exit('Faltan datos del titular en src/data.py (holder). No se publica.')
shutil.copytree('dist',out)
names='|'.join(re.escape(p.name) for p in Path('dist').iterdir())
path=re.compile(r'''(["'`]|, )/(?=(?:'''+names+r''')[/"'`?#]|#|"[ >])''')
for f in [*out.rglob('*.html'),out/'shop.js']:
 f.write_text(path.sub(lambda m:m[1]+prefix+'/',f.read_text()))
# Browsers keep both files for ten minutes. With the version in the address, a new page never opens with the old ones.
for n in ['style.css','shop.js']:
 v=hashlib.sha1((out/n).read_bytes()).hexdigest()[:8]
 for f in out.rglob('*.html'):f.write_text(f.read_text().replace(f'{prefix}/{n}"',f'{prefix}/{n}?v={v}"'))
