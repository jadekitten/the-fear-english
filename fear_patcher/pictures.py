"""Help screens, notices, name plates and the notebook, redrawn over the disc's own pictures"""
import re,struct
import cv2
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from . import disc
from .ipu import encode,decode
def frames(k):
    b=disc.entry(k);out=[]
    for m in re.finditer(b'ipum',b):
        x=m.start();s=struct.unpack_from('<I',b,x+4)[0];out.append((x,b[x:x+8+s]))
    return out
W='C:/Windows/Fonts/'
def font(n,s): return ImageFont.truetype(W+n,s)
def im(k,i): return Image.fromarray(decode(frames(k)[i][1],'rgb24')[0].copy())
def text(a,xy,t,fn,s,col=(235,235,235),anchor='ls',ss=4,shadow=False):
    """supersampled text; baseline anchor"""
    f=font(fn,s*ss);L=Image.new('L',(a.width*ss,a.height*ss));ImageDraw.Draw(L).text((xy[0]*ss,xy[1]*ss),t,font=f,fill=255,anchor=anchor)
    m=L.resize(a.size,Image.BOX)
    if shadow: a.paste((0,0,0),mask=m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.7)))
    a.paste(col,mask=m)
def width(t,fn,s): return font(fn,s*4).getlength(t)/4
def clean(a,rects,thr=26):
    x=np.asarray(a).copy();g=x.astype(int).min(2);bg=cv2.medianBlur(g.astype(np.uint8),31).astype(int)
    m=np.zeros(g.shape,np.uint8)
    for x0,y0,x1,y1 in rects: m[y0:y1,x0:x1]=((g-bg)>thr)[y0:y1,x0:x1]
    m=cv2.dilate(m,np.ones((5,5),np.uint8))
    lim=np.zeros_like(m)
    for x0,y0,x1,y1 in rects: lim[y0:y1,x0:x1]=1
    return Image.fromarray(cv2.inpaint(x,m*lim*255,4,cv2.INPAINT_TELEA))
SB='seguisb.ttf'
OUT={}
def black(k,i,box):
    a=im(k,i);ImageDraw.Draw(a).rectangle(box,fill=a.getpixel((box[0],box[1])));return a
def make():
    a=black(1,1,(60,100,600,350))
    for j,t in enumerate(("This game is a work of fiction.","All characters, organizations and","other names in it are imaginary.")): text(a,(94,162+j*76),t,'georgia.ttf',29,(205,205,205))
    OUT[1,1]=a
    V="Mayumi Uehara|Natsuki Kato|Mika Kaneda|Eri Nomura|Yukari Fukui|Shunsuke Matsuoka|Eihi Shiina|Hiromi Iwasaki|Ichirota Miyakawa|Makoto Inamiya|Tomomi Morita|Hatsunori Hasegawa|Mickey Curtis".split('|')
    for j,n in enumerate(V):
        a=im(1,2+j);y=np.asarray(a.convert('L'));ys,xs=np.nonzero(y>70)
        col=int(y.max());r=xs.max()
        ImageDraw.Draw(a).rectangle((340,350,639,447),fill=(0,0,0))
        nw=width(n,'segoeui.ttf',23);x=min(464,610-nw)
        text(a,(x,411),n,'segoeui.ttf',23,(col,)*3);text(a,(x-20,411),'VOICE','segoeui.ttf',14,(col,)*3,anchor='rs')
        OUT[1,2+j]=a
    # map help
    a=im(2,2);ic=a.crop((301,223,325,247))
    a=clean(a,[(22,160,190,184),(24,196,617,254)])
    cm=Image.new('L',(96,96));ImageDraw.Draw(cm).ellipse((2,2,93,93),fill=255);cm=cm.resize((24,24),Image.BOX)
    text(a,(28,180),'About the Map',SB,19,shadow=True)
    text(a,(33,219),'Choose “MAP” on the menu screen to see a map of the mansion.',SB,18,shadow=True)
    t='(Press the ';text(a,(33,242),t,SB,18,shadow=True);x=int(33+width(t,SB,18))+3;a.paste(ic,(x,224),cm);text(a,(x+27,242),'button to open the menu screen.)',SB,18,shadow=True)
    OUT[2,2]=a
    a=im(2,3);ic=a.crop((446,180,470,204));d=ImageDraw.Draw(a);d.rectangle((24,140,300,168),fill=(0,0,0));d.rectangle((24,176,616,274),fill=(0,0,0))
    text(a,(28,162),'About Flashbacks',SB,19)
    t='When the gauge at the top right is red, press the ';text(a,(33,199),t,SB,18);x=int(33+width(t,SB,18))+3;a.paste(ic,(x,181),cm);text(a,(x+27,199),'button',SB,18)
    text(a,(33,221),'to see a flashback (one of Yukari’s prophetic dreams).',SB,18)
    text(a,(33,262),'You can’t see flashbacks while the gauge is white.',SB,18);OUT[2,3]=a
    a=im(2,4);d=ImageDraw.Draw(a);d.rectangle((24,130,300,154),fill=(0,0,0));d.rectangle((24,162,616,323),fill=(0,0,0))
    text(a,(28,149),'About the Gauge',SB,19)
    for y,t in((192,'The fuller the gauge, the clearer the flashback you see.'),(224,'Seeing a flashback uses up some of the gauge.'),(268,'* You can still see flashbacks when the gauge is at 0.')): text(a,(35,y),t,SB,18)
    OUT[2,4]=a
    for i in(11,12,13,14):
        a=clean(im(2,i),[(120,40,520,70),(24,76,628,102),(284,196,604,352)],22)
        text(a,(320,61),'Save the girls who have become monsters!',SB,19,anchor='ms',shadow=True)
        text(a,(320,96),'Dodge the monster girls’ attacks and use the ampoules to save them.',SB,18,anchor='ms',shadow=True)
        for j,t in enumerate(('When the action target appears','on the screen, get ready to act.','Press the ○ button the moment','the target forms a circle.','What you do depends on','the color of the target.')):
            text(a,(290,219+j*23),t,SB,18,shadow=True)
        OUT[2,i]=a
    a=clean(im(2,15),[(50,28,360,52),(180,78,420,106),(180,136,420,162),(50,190,600,360)],22)
    text(a,(64,46),'Target Colors and Actions',SB,19,shadow=True)
    text(a,(188,98),'Blue:  Dodge the attack',SB,18,shadow=True);text(a,(188,155),'Red:  Fire the ampoule gun',SB,18,shadow=True)
    text(a,(64,209),'Game Over',SB,19,shadow=True)
    for y,t in((231,'If the girl hits the cameraman too many times, his strength'),(252,'runs out and the game is over.')): text(a,(66,y),t,SB,18,shadow=True)
    text(a,(64,287),'Leaving the Room',SB,19,shadow=True)
    for y,t in((309,'Leaving the room heals the cameraman’s injuries. But the effect'),(330,'of any ampoules you’ve fired at the girl also wears off.')): text(a,(66,y),t,SB,18,shadow=True)
    OUT[2,15]=a
    for k in(611,626):
        a=im(k,0);d=ImageDraw.Draw(a);d.rectangle((0,98,351,271),fill=(0,0,0))
        for j,n in enumerate("Yukari Fukui|Mika Kaneda|Eri Nomura|Mayumi Uehara|Natsuki Kato".split('|')):
            for q,w in enumerate(n.split()): text(a,(36+70*j,122+q*20),w,SB,17,anchor='ms')
        OUT[k,0]=a
    note()
def paper(a,rects,thr=9):
    x=np.asarray(a).astype(np.float32);g=x.mean(2)
    # local upper-percentile along the row = paper (incl. ruled lines)
    pad=np.pad(g,((0,0),(30,30)),mode='reflect');win=np.lib.stride_tricks.sliding_window_view(pad,61,axis=1)
    ref=np.percentile(win,72,axis=2);ink=(ref-g)>thr
    ink|=(x[...,0]-x[...,1])>28
    ink=cv2.dilate(ink.astype(np.uint8),np.ones((3,3),np.uint8))
    lim=np.zeros_like(ink)
    for x0,y0,x1,y1 in rects: lim[y0:y1,x0:x1]=1
    ok=(1-ink).astype(np.float32);ok[:,:8]=0;ok[:,246:]=0
    num=cv2.GaussianBlur(x*ok[...,None],(91,3),18,sigmaY=.45);den=cv2.GaussianBlur(ok,(91,3),18,sigmaY=.45)
    fill=num/np.maximum(den,1e-3)[...,None]
    rng=np.random.default_rng(1);fill+=cv2.GaussianBlur(rng.normal(0,3,g.shape).astype(np.float32),(3,3),0)[...,None]
    m=cv2.GaussianBlur((ink*lim).astype(np.float32),(3,3),.6)[...,None]
    return Image.fromarray(np.clip(x*(1-m)+fill*m,0,255).astype(np.uint8))
INK=(38,32,74)
def note():
    P='segoeprb.ttf'
    N={0:([(12,44,240,340)],[(20,64,'S#1',15),(98,64,'Okuyama',15),(28,93,'Falls to his death (outdoors)',12),(28,123,'☆Make the sucker marks and',11.5),(38,140,'wounds big, or nobody will',11.5),(38,157,'be able to tell what they are.',11.5),(28,192,'Drawing room (by the window)',11.5),(28,222,'☆May not be visible except',11.5),(38,239,'from directly above.',11.5),(74,266,'CHECK!',13),(28,298,'I hate heights...',12),(28,330,'Wanna do smashed brains too ♥',11)]),
       1:([(14,44,240,186),(12,252,72,280),(152,246,238,298)],[(20,64,'S#2',15),(92,64,'Matsumura',15),(28,92,'Crucified on the sea chart',12),(28,121,'☆If he’s face down, it’ll be',11.5),(38,138,'harder to see it’s fake.',11.5),(38,162,'Sucker marks here too, and',11.5),(38,179,'splash fake blood around.',11.5),(12,266,'SEA',11),(12,279,'CHART',11),(166,258,'Hope it suits',9),(166,271,'the Telemann',9),(166,284,'trumpet piece',9)]),
       2:([(14,44,240,177),(14,176,88,192),(14,190,212,205),(212,190,216,205),(14,205,240,238),(86,174,196,192)],[(24,64,'S#3   It’s me!',15),(24,92,'Bathtub of sulfuric acid',12),(20,119,'☆The face has to be a gooey,',11),(30,135,'gross mess, of course.',11),(30,152,'Bones showing here and there,',11),(30,168,'in a lake of fake blood.',11),(82,184,'EEK! THE BEST!',11),(26,203,'Hope they lure them in well!',11),(26,230,'Don’t forget sucker marks on tub',10.2)]),
       3:([(24,46,240,211),(24,206,140,234),(24,296,90,322)],[(26,64,'S#4',15),(104,64,'Tan',15),(26,87,'Needles stuck all over him, hung',10.5),(26,103,'from the ceiling (like Hellraiser)',10.5),(22,124,'☆Mostly in the face. For the body,',10.2),(32,140,'cheat a bit with something big',10.5),(32,156,'(feathers).',10.5),(142,176,'OK ♥',14),(26,196,'Upside down has more impact.',11),(28,314,'Ow!',14)]),
       4:([(20,44,238,244)],[(20,64,'S#5',15),(104,64,'Ryoko',15),(30,91,'Slaughtered',13),(24,118,'☆Cuts should gape open wide.',11),(34,136,'Knives sticking out of the throat,',10.2),(34,152,'wrist and body feels right.',10.5),(34,176,'She’s a woman, so clothes stay on.',10),(34,204,'If it’s the terrace, spray fake',11),(34,221,'blood all over the glass ♥',11)]),
       5:([(18,44,238,176)],[(20,64,'S#6',15),(30,95,'Hidden-camera prank',14),(42,134,'Nobody does that now!',12.5),(42,162,'So tasteless!!',12.5)])}
    for i,(r,ts) in N.items():
        a=paper(im(612,i),r)
        if i==0: pass
        for x,y,t,s in ts:
            # stars and hearts from a symbol font
            for part in re.split('([☆♥])',t):
                if not part: continue
                fn='seguisym.ttf' if part in '☆♥' else P
                text(a,(x,y),part,fn,s,INK);x+=width(part,fn,s)
        if i==0: ImageDraw.Draw(a).line([(74+k*3,270+(k%2)) for k in range(20)],fill=(120,30,50))
        OUT[612,i]=a
def yuv(a,o):
    """RGB->limited 601; keep original samples wherever pixels were not touched"""
    x=np.asarray(a).astype(float);r,g,b=x[...,0],x[...,1],x[...,2]
    Y=16+(65.481*r+128.553*g+24.966*b)/255;U=128+(-37.797*r-74.203*g+112*b)/255;V=128+(112*r-93.786*g-18.214*b)/255
    H,W_=Y.shape;s=lambda p:p.reshape(H//2,2,W_//2,2).mean((1,3))
    t=(np.abs(x-decode(o,'rgb24')[0]).max(2)>0).astype(np.uint8);t=cv2.dilate(t,np.ones((3,3),np.uint8))>0;tc=t.reshape(H//2,2,W_//2,2).any((1,3))
    oy,ou,ov=decode(o);c=lambda p:np.clip(np.rint(p),0,255).astype(np.uint8)
    return np.where(t,c(Y),oy),np.where(tc,c(s(U)),ou),np.where(tc,c(s(V)),ov)
def build():
    """{entry number: new bytes, padded to the entry's full size}"""
    OUT.clear();make();ents={}
    for k in(1,2,611,612,626):
        if not disc.has(k): continue
        b=disc.entry(k);fr=frames(k);cap=len(b);nf=struct.unpack_from('<I',b,4)[0];head=bytearray(b[:fr[0][0]]);new=[]
        for i,(x,f) in enumerate(fr):
            if (k,i) in OUT:
                p=yuv(OUT[k,i],f)
                for q in(1,2,3,4,5,6,8,10,12,16):
                    e=encode(*p,q)
                    if len(e)<=len(f): break
                f=e
            new.append(f)
        body=bytes(head)
        for j,f in enumerate(new):
            struct.pack_into('<I',head,8+4*j,len(body));body+=f;body+=b'\0'*(-len(body)%64)
        body=bytes(head)+body[len(head):]
        if len(body)>cap: raise RuntimeError(f'picture entry {k} does not fit')
        ents[k]=body+b'\0'*(cap-len(body))
    return ents
