from scan import *
from PIL import Image
import concurrent.futures,io
def draw(i):
 dest=root/str(i);dest.mkdir(exist_ok=True)
 if (dest/'done').exists():return
 subprocess.run(['pdftoppm','-scale-to','1550','-png',fs[i],dest/'p'],stderr=subprocess.DEVNULL,check=True)
 for j,p in enumerate(sorted(dest.glob('*.png'))):
  with Image.open(p) as im:im.save(dest/f'{j}.webp',quality=90)
  p.unlink()
 (dest/'done').touch()
with concurrent.futures.ThreadPoolExecutor(4) as ex:list(ex.map(draw,[6,*range(6),*range(7,21),*range(37,62),*range(21,37)]))
