from pathlib import Path
import subprocess,shutil,re,json
root=Path('bank')
fs=sorted(p for p in Path('.').glob('0*/**/*.pdf') if str(p)[:2] in ['01','02','03','07'])
pop=Path(shutil.which('pdftoppm')).parent
if __name__=='__main__':
 for i,p in enumerate(fs):
  f=root/f'{i}.txt'
  if not f.exists():subprocess.run([pop/'pdftotext.exe','-layout','-enc','UTF-8',p,f],stderr=subprocess.DEVNULL)
  s=f.read_text('utf8');print(i,p.stem[:12],s.count('\f'),re.sub(r'\s+','',s)[:25],flush=True)
