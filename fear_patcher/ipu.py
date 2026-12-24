"""IPU still pictures (the PS2's MPEG-like picture format): encoder, and decoder through ffmpeg"""
import numpy as np,struct,subprocess,os,tempfile
from scipy.fft import dctn
B15="02,2 06,3 07,4 1c,5 1d,5 05,6 04,6 7b,7 7c,7 23,8 22,8 fa,8 fb,8 fe,8 ff,8 1f,14 1e,14 1d,14 1c,14 1b,14 1a,14 19,14 18,14 17,14 16,14 15,14 14,14 13,14 12,14 11,14 10,14 18,15 17,15 16,15 15,15 14,15 13,15 12,15 11,15 10,15 02,3 06,5 79,7 27,8 20,8 16,13 15,13 1f,15 1e,15 1d,15 1c,15 1b,15 1a,15 19,15 13,16 12,16 11,16 10,16 05,5 07,7 fc,8 0c,10 14,13 07,5 26,8 1c,12 13,13 06,6 fd,8 12,12 07,6 04,9 12,13 06,7 1e,12 14,16 04,7 15,12 05,7 11,12 78,7 11,13 7a,7 10,13 21,8 1a,16 25,8 19,16 24,8 18,16 05,9 17,16 07,9 16,16 0d,10 15,16 1f,12 1a,12 19,12 17,12 16,12 1f,13 1e,13 1d,13 1c,13 1b,13 1f,16 1e,16 1d,16 1c,16 1b,16".split()
cnt=[40,18,5,4,3,3,3]+[2]*10+[1]*15
AC={};i=0
for r,c in enumerate(cnt):
    for l in range(1,c+1):
        v,n=B15[i].split(',');AC[r,l]=format(int(v,16),'0%sb'%n);i+=1
assert i==len(B15)==111
EOB='0110';ESC='000001'
_c=sorted(list(AC.values())+[EOB,ESC]);assert all(not b.startswith(a) for a,b in zip(_c,_c[1:]))
YDC='100 00 01 101 110 1110 11110 111110 1111110 11111110 111111110 111111111'.split()
CDC='00 01 10 110 1110 11110 111110 1111110 11111110 111111110 1111111110 1111111111'.split()
M=np.array([8,16,19,22,26,27,29,34,16,16,22,24,27,29,34,37,19,22,26,27,29,34,34,38,22,22,26,27,29,34,37,40,22,26,27,29,32,35,40,48,26,27,29,32,35,40,48,58,26,27,29,34,38,46,56,69,27,29,35,38,46,56,69,83]).reshape(8,8)
ZZ=sorted(range(64),key=lambda k:((k//8+k%8),(k//8 if (k//8+k%8)%2 else k%8)))
ZZ=np.array(ZZ)
def encode(Y,U,V,q,flag=0x20):
    """Y,U,V uint8 planes; q linear quantiser code 1..31. returns whole 'ipum' block"""
    H,W=Y.shape;assert not(H%16 or W%16)
    def co(P):
        h,w=P.shape
        b=P.astype(float).reshape(h//8,8,w//8,8).transpose(0,2,1,3)
        c=dctn(b,axes=(2,3),norm='ortho');dc=np.clip(np.rint(c[...,0,0]/8),0,255).astype(int)
        st=M*(2*q)/16; a=c/st; a=np.sign(a)*np.floor(np.abs(a)+0.42);a=np.clip(a,-2047,2047).astype(int)
        return dc,a.reshape(h//8,w//8,64)[...,ZZ]
    Yd,Ya=co(Y);Ud,Ua=co(U);Vd,Va=co(V)
    out=[format(flag,'08b')];last=[128]*3;first=True
    def blk(dc,ac,p):
        d=dc-last[p];last[p]=dc;n=abs(d).bit_length()
        out.append((YDC if p==0 else CDC)[n])
        if n: out.append(format(d if d>0 else d+(1<<n)-1,'0%db'%n))
        pr=0
        for k in np.nonzero(ac[1:])[0]+1:
            l=int(ac[k]);r=int(k)-pr-1;pr=int(k);c=AC.get((r,abs(l)))
            out.append(c+('1' if l<0 else '0') if c else ESC+format(r,'06b')+format(l&4095,'012b'))
        out.append(EOB)
    for y in range(H//16):
        for x in range(W//16):
            if not first: out.append('1')
            if first: out.append('01'+format(q,'05b'))
            else: out.append('1')
            first=False
            for j,i_ in((0,0),(0,1),(1,0),(1,1)): blk(int(Yd[2*y+j,2*x+i_]),Ya[2*y+j,2*x+i_],0)
            blk(int(Ud[y,x]),Ua[y,x],1);blk(int(Vd[y,x]),Va[y,x],2)
    s=''.join(out);s+='0'*(-len(s)%8)
    d=int(s,2).to_bytes(len(s)//8,'big')+b'\0\0\1\xb0\0\0\1\xb1'
    d+=b'\0'*(-len(d)%4) if False else b''
    return b'ipum'+struct.pack('<IHHI',len(d)+8,W,H,1)+d
def decode(b,pix='yuv420p'):
    W,H=struct.unpack_from('<HH',b,8)
    fd,p=tempfile.mkstemp('.ipu');os.write(fd,b);os.close(fd)
    r=subprocess.run(['ffmpeg','-v','error','-f','ipu','-i',p,'-frames:v','1','-pix_fmt',pix,'-f','rawvideo','-'],capture_output=True);os.remove(p)
    a=np.frombuffer(r.stdout,np.uint8)
    if pix=='rgb24': return a.reshape(H,W,3),r.stderr
    n=W*H;return a[:n].reshape(H,W),a[n:n*5//4].reshape(H//2,W//2),a[n*5//4:].reshape(H//2,W//2)
