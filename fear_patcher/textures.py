"""Sprite textures (BMP files in the archive): disc-change messages, choice labels and button hints in English"""
import struct
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from . import disc
W='C:/Windows/Fonts/'
# entry -> [(box the Japanese ink filled, text, font, size, outlined, centred)]
EDIT={7:[((200,0,250,24),'Bedroom','georgia.ttf',14,True,True),
         ((2,167,252,194),': please insert this disc.','georgiab.ttf',18,True,False),
         ((1,200,107,226),'checking...','georgiab.ttf',18,True,False),
         ((108,199,252,225),'Makeup Room','georgia.ttf',18,True,True),
         ((2,227,146,255),'is the wrong one.','georgiab.ttf',18,True,False)],
      8:[((0,99,165,123),'Please choose','georgia.ttf',20,True,False)],
      10:[((134,192,178,216),'OK','arial.ttf',19,False,False),((208,192,252,216),'Back','arial.ttf',19,False,False),((126,218,168,242),'View','arial.ttf',19,False,False)]}
def mask(size,t,fn,s,xy,stroke):
    f=ImageFont.truetype(W+fn,s*4);L=Image.new('L',(size[0]*4,size[1]*4));ImageDraw.Draw(L).text((xy[0]*4,xy[1]*4),t,font=f,fill=255,anchor='ls',stroke_width=stroke*4)
    return np.asarray(L.resize(size,Image.BOX)).astype(int)
def edit(k,b):
    """whole archive entry in, whole entry out (same size)"""
    off,=struct.unpack_from('<I',b,10);w,h,_,bpp=struct.unpack_from('<IIHH',b,18);n=w*bpp//8*h
    raw=np.frombuffer(b,np.uint8,n,off)
    a=(np.stack([raw>>4,raw&15],1).ravel() if bpp==4 else raw).reshape(h,w)[::-1].copy()
    pal=np.frombuffer(b,np.uint8,4<<bpp if off-54>=4<<bpp else off-54,54).reshape(-1,4)[:,:3].astype(int)
    for (x0,y0,x1,y1),t,fn,s,out,mid in EDIT[k]:
        r=a[y0:y1,x0:x1];bg=0;use=np.array([i for i in np.unique(r) if i!=bg])
        lum=pal[use].mean(1);grey=np.ptp(pal[use],axis=1)<48;use,lum=use[grey],lum[grey]
        while True:
            f=ImageFont.truetype(W+fn,s);L=f.getlength(t)
            if L<=x1-x0-3 or s<9: break
            s-=1
        base=y0+(y1-y0+int(f.getbbox('Hx',anchor='ls')[1]*-1))//2;x=x0+((x1-x0-L)/2 if mid else 2)
        T=mask((w,h),t,fn,s,(x,base),0)[y0:y1,x0:x1];K=mask((w,h),t,fn,s,(x,base),1)[y0:y1,x0:x1] if out else T
        r[:]=np.where(K>(96 if out else 40),use[np.abs(lum[None,None]-T[...,None]).argmin(2)],bg)
    a=a[::-1];p=(a[:,0::2]<<4|a[:,1::2]) if bpp==4 else a
    return b[:off]+p.astype(np.uint8).tobytes()+b[off+n:]
def build():
    """{entry number: new bytes}"""
    return {k:edit(k,disc.entry(k)) for k in EDIT}
