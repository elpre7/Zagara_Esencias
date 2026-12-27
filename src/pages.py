# Copies dist and prefixes its root paths, so the site works under /<repository>/ on GitHub Pages.
# Usage, from the repository root: python3 -B src/pages.py /Zagara_Esencias <new folder>
import re,shutil,sys
from pathlib import Path
prefix,out=sys.argv[1].rstrip('/'),Path(sys.argv[2])
shutil.copytree('dist',out)
names='|'.join(re.escape(p.name) for p in Path('dist').iterdir())
path=re.compile(r'''(["'`]|, )/(?=(?:'''+names+r''')[/"'`?#]|#|"[ >])''')
for f in [*out.rglob('*.html'),out/'shop.js']:
 f.write_text(path.sub(lambda m:m[1]+prefix+'/',f.read_text()))
