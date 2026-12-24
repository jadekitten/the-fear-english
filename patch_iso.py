#!/usr/bin/env python3
"""The Fear (PlayStation 2) - English translation patcher. Works on one disc at a time.

python patch_iso.py "Fear, The (Japan) (Disc 1).iso" -o "The Fear (English) (Disc 1).iso"
"""
import argparse,json,os,shutil,struct,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from fear_patcher import banks,debug_menu,disc,movies,pictures,textures

HERE=os.path.dirname(os.path.abspath(__file__))

def main():
    ap=argparse.ArgumentParser(description='English translation patcher for The Fear (PS2, SLPM-65040 to SLPM-65043)')
    ap.add_argument('iso',help='original Japanese disc image (it is only read)')
    ap.add_argument('-o','--output',required=True,help='English disc image to write')
    ap.add_argument('--text-only',action='store_true',help='menus, pictures and debug menu only: no movie subtitles (fast)')
    ap.add_argument('--workers',type=int,default=max(1,min(8,(os.cpu_count() or 4)//2)),help='movies to encode at once')
    a=ap.parse_args()
    if not shutil.which('ffmpeg'): sys.exit('ffmpeg was not found. Install it and make sure it is in PATH.')
    if os.path.exists(a.output): sys.exit(f'{a.output} already exists. Choose another name or remove it first.')
    disc.open_iso(a.iso);n=disc.number;print(f'The Fear, disc {n}')
    new=[]                                          # (position, bytes)
    for k in banks.CFG: p,s=disc.where(k);b=bytes(banks.build(k)[0]);assert len(b)<=s,k;new.append((p,b.ljust(s,b'\0')))
    for k,b in {**pictures.build(),**textures.build()}.items(): new.append((disc.where(k)[0],b))
    elf=disc.read(disc.elf_pos,disc.elf_len)
    for off,old,b in debug_menu.patches(elf):
        assert elf[off:off+len(old)]==old;new.append((disc.elf_pos+off,b))
    print('Text, pictures and debug menu are ready. Copying the disc image...',flush=True)
    part=a.output+'.part';shutil.copyfile(a.iso,part)
    with open(part,'r+b') as f:
        for p,b in new: f.seek(p);f.write(b)
        if not a.text_only:
            J=[(int(c),e,*disc.movie(e['files'][str(n)][0])[:2]) for c,e in json.load(open(os.path.join(HERE,'data','subtitles_en.json'),encoding='utf8')).items() if str(n) in e['files']]
            with tempfile.TemporaryDirectory() as tmp:
                def go(j):
                    c,e,pos,size=j
                    with open(a.iso,'rb') as g: g.seek(pos);raw=g.read(size)
                    return c,e,movies.build(c,raw,e['lines'],e['letterbox'],float(e['duration']),tmp)
                with ThreadPoolExecutor(a.workers) as ex:
                    pending=list(J);done=0
                    while pending:                  # small batches keep memory use down
                        batch,pending=pending[:a.workers*4],pending[a.workers*4:]
                        for c,e,b in ex.map(go,batch):
                            for rel in e['files'][str(n)]:
                                pos,size,rec=disc.movie(rel);full=(size+2047)//2048*2048
                                f.seek(pos);f.write(b.ljust(full,b'\0'));f.seek(rec);f.write(struct.pack('<I',len(b))+struct.pack('>I',len(b)))
                            done+=1
                        print(f'  movies: {done} of {len(J)}',flush=True)
    os.replace(part,a.output);print('Done:',a.output)
if __name__=='__main__': main()
