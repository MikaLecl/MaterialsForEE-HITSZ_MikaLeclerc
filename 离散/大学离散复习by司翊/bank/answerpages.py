from scan import *
from PIL import Image
for f in (root/'answers').glob('*.pdf'):
 d=f.with_suffix('');d.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','1400','-png',f,d/'a'],check=True)
 for j,p in enumerate(sorted(d.glob('*.png'))):
  with Image.open(p) as im:im.save(d/f'{j}.webp',quality=90)
  p.unlink()
