"""Text banks: every line of on-screen text is a 4-bit picture; redraw them in English"""
import struct
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from . import disc,ui_text as ui
def bank(k):
    b=disc.entry(k);cnt,off0=struct.unpack_from('<II',b,0)
    return b,cnt,off0,[struct.unpack_from('<HHI',b,8+8*i) for i in range(cnt)]
def height(e):
    r=[(c[2]-a[2])/a[1] for a,c in zip(e,e[1:]) if a[1]>60]
    return int(min(r)) 
FD='C:/Windows/Fonts/'
def font(n,s,_c={}):
    return _c.setdefault((n,s),ImageFont.truetype(FD+n,s))
SANS,SERIF,HAND,ITAL='arial.ttf','georgia.ttf','trebuc.ttf','ariali.ttf'
# bank: font, size, single max width, paragraph max width, min size
CFG={0:(SERIF,15,300,468,12),5:(SANS,15,340,340,12),563:(SANS,19,396,396,14),564:(HAND,20,330,330,14),569:(SANS,18,286,286,12),570:(SANS,18,286,286,11),571:(SANS,18,286,286,12),
572:(SANS,18,286,286,11),573:(SANS,18,286,286,11),574:(SANS,18,286,286,11),575:(SANS,18,264,264,12),576:(SERIF,19,390,390,13),577:(SERIF,17,264,264,12),578:(HAND,17,288,288,11),579:(SERIF,17,288,288,11),
580:(SANS,18,440,440,13),581:(ITAL,16,300,300,12),582:(SANS,18,242,242,12),583:(SANS,17,286,286,12)}
for k in(565,566,567,568):CFG[k]=(HAND,18,242,374,13)
def wrap(t,f,w):
    out=[]
    for para in t.split('\n'):
        cur=''
        for x in para.split(' '):
            c=(cur+' '+x) if cur else x
            if f.getlength(c)<=w-4 or not cur: cur=c
            else: out.append(cur);cur=x
        out.append(cur)
    return out
def render(t,fn,s,mn,maxw,h):
    while True:
        f=font(fn,s)
        w=(160+f.getlength(t.split('\t')[1]) if '\t' in t else f.getlength(t))+4
        if w<=maxw or s<=mn: break
        s-=1
    squeeze=w>maxw
    w=int(np.ceil(w/2)*2)
    im=Image.new('L',(w,h),0);d=ImageDraw.Draw(im)
    a,de=f.getmetrics(); y=max(0,(h-(a+de))//2)
    if '\t' in t:
        r,n=t.split('\t');d.text((1,y),r,font=f,fill=255);d.text((160,y),n,font=f,fill=255)
    else:d.text((1,y),t,font=f,fill=255)
    if squeeze: im=im.resize((maxw//2*2,h),Image.LANCZOS)
    return im
def pack(im,lv=15):
    a=np.asarray(im).astype(int);a=np.clip((a*lv+127)//255,0,15)
    return (a[:,0::2]|(a[:,1::2]<<4)).astype(np.uint8).tobytes()
def build(k):
    b,cnt,off0,e=bank(k);h=20 if k in(0,5) else height(e);im=b.find(b'ipum')
    fn,s,ms,mp,mn=CFG[k]; new={}
    lv=max(int((np.frombuffer(b,np.uint8,(x[1]+1)//2*h,off0+x[2])&15).max()) for x in e[:40] if x[1])
    for i,t in ui.S.get(k,{}).items(): new[i]=render(t,fn,s,mn,ms,h)
    for ids,t in ui.P.get(k,[]):
        if isinstance(ids,int): new[ids]=render(t,fn,s,mn,ms if k in range(565,569) else mp,h);continue
        title=k in range(565,569) and ids[0]%10==0
        rows=[x[0] for x in e if ids[0]<=x[0]<=ids[1]]
        if k in range(565,569) and not title: # only rows the original lines used, plus existing blanks
            rows=[r for r in rows]
        W_=242 if title else mp; sz=s
        while True:
            L=wrap(t,font(fn,sz),W_)
            if len(L)<=len(rows): break
            sz-=1
            if sz<9: raise SystemExit(f'no fit {k} {ids} rows{len(rows)}')
        if sz<14: print('small',k,ids,sz,len(rows))
        for j,r in enumerate(rows): new[r]=render(L[j],fn,sz,sz,W_,h) if j<len(L) and L[j] else None
    ids={x[0] for x in e}
    for i in new:
        if i not in ids: print('BAD id',k,i)
    out=bytearray();tab=[];un=[]
    for j,x in enumerate(e):
        nxt=e[j+1][2] if j+1<cnt else None
        if x[0] in new:
            im_=new[x[0]]
            if im_ is None: tab.append((x[0],0,len(out)));continue
            tab.append((x[0],im_.width,len(out)));p=pack(im_,lv);n=(len(p)+63)//64*64;out+=p+bytes(n-len(p))
        else:
            if x[1]: un.append(x[0])
            sz=((nxt-x[2]) if nxt is not None else ((x[1]+1)//2*h+63)//64*64)
            tab.append((x[0],x[1],len(out)));out+=b[off0+x[2]:off0+x[2]+sz] if x[1] else b''
    hd=struct.pack('<II',cnt,off0)+b''.join(struct.pack('<HHI',*t) for t in tab)
    r=hd+b[len(hd):off0]+bytes(out)
    return r,un,h,tab,lv
