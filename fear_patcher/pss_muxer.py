"""PSS muxer: new MPEG-2 video + PCM lifted byte-for-byte from the original PSS (same packet layout as the originals)"""
import struct,bisect,re
PIC=re.compile(rb"\x00\x00\x01[\x00\xb3\xb8]")
def demux(d):
    p=0;V=[];A=[];sysh=None
    while p+4<=len(d):
        if d[p:p+3]!=b'\0\0\1': raise ValueError(p)
        c=d[p+3]
        if c==0xba: p+=14+(d[p+13]&7);continue
        if c==0xb9: break
        n=struct.unpack_from('>H',d,p+4)[0];q=p+6+n
        if c==0xbb and sysh is None: sysh=d[p:q]
        elif c==0xe0: V.append(d[p+9+d[p+8]:q])
        elif c==0xbd:
            b=d[p+9+d[p+8]:q];assert b[:4]==b'\xff\xa0\0\0',b[:4];A.append(b[4:])
        p=q
    return b''.join(V),b''.join(A),sysh
def frames(v):
    """[(byte offset of access unit, byte offset of picture code, display index)] in coding order"""
    F=[];base=0;au=None
    for m in PIC.finditer(v):
        p=m.start();c=v[p+3]
        if c==0:
            if p+6>len(v): break
            F.append((p if au is None else au,p,base+(v[p+4]<<2|v[p+5]>>6)));au=None
        else:
            if au is None: au=p
            if c==0xb8: base=len(F)
    return F
def tsb(tag,t): return bytes([tag<<4|(t>>30&7)<<1|1,t>>22&255,(t>>15&127)<<1|1,t>>7&255,(t&127)<<1|1])
def pack(scr,rate):
    x=1<<46|(scr>>30&7)<<43|1<<42|(scr>>15&0x7fff)<<27|1<<26|(scr&0x7fff)<<11|1<<10|1
    return b'\0\0\1\xba'+x.to_bytes(6,'big')+(rate<<2|3).to_bytes(3,'big')+b'\xf8'
def pad(n):
    o=b''
    while n: 
        k=min(n,65535+6)
        if 0<n-k<6:k-=6
        o+=b'\0\0\1\xbe'+struct.pack('>H',k-6)+b'\xff'*(k-6);n-=k
    return o
def seqend(v):
    """the game waits for this marker at the end of a movie; without it some movies never finish"""
    if v[-4:]==b'\0\0\1\xb7': return v
    return v+b'\0'*(3+(-(len(v)+3))%4)+b'\0\0\1\xb7'
def mux(v,a,sysh,fps=(30000,1001)):
    v=seqend(v)
    F=frames(v);tick=90000*fps[1]/fps[0];pic=[f[1] for f in F];au=[f[0] for f in F]
    vp=ap=0;packs=[];first=True;LAG=2500           # audio is sent slightly after the video of the same moment
    while vp<len(v) or ap<len(a):
        room=16384-14-(len(sysh) if first else 0);items=[]
        while room>=60 and(vp<len(v) or ap<len(a)):
            sz=min(room,4096)
            if 0<room-sz<60: sz=room
            tv=tick*max(0,bisect.bisect_right(au,vp)-1) if vp<len(v) else 1e18
            ta=ap/192000*90000+LAG if ap<len(a) else 1e18
            if tv<=ta:
                h=13 if first and not items else 10;n=min(sz-9-h,len(v)-vp);items.append(('v',vp,n,h,tv));vp+=n
            else: h=10;n=min(sz-9-h-4,len(a)-ap);items.append(('a',ap,n,h,ta-LAG));ap+=n
            room-=9+h+n+(4 if items[-1][0]=='a' else 0)
            if 0<room<6: k,o_,n_,h_,t_=items[-1];items[-1]=(k,o_,n_,h_+room,t_);room=0   # too small for a padding packet: stuff the header
        packs.append((items,room));first=False
    total=16384*len(packs);dur=max(len(F)*tick,len(a)/192000*90000)
    rate=max(15090,int(total/(dur/90000)/50*1.6));step=16384/(rate*50)*90000;D=1290
    scr=[];s=0.
    for it,_ in packs:                     # arrival clock: never later than the decode time of what the pack holds
        lim=D+min(x[4] for x in it);scr.append(int(max(scr[-1]+1 if scr else 0,min(s,lim))));s=max(scr[-1]+step,lim-20000)
    out=[]
    for i,(it,room) in enumerate(packs):
        out.append(pack(scr[i],rate))
        if i==0: out.append(sysh[:6]+(1<<23|rate<<1|1).to_bytes(3,'big')+sysh[9:])
        for k,off,n,h,t in it:
            if k=='a':
                out.append(b'\0\0\1\xbd'+struct.pack('>H',3+h+4+n)+b'\x83\x80'+bytes([h])+tsb(2,int(D+tick+off/192000*90000))+b'\xff'*(h-5)+b'\xff\xa0\0\0'+a[off:off+n])
            else:
                j=bisect.bisect_left(pic,off);f=0;b=b''
                if j<len(pic) and pic[j]<off+n:
                    dts=int(D+tick*j);pts=int(D+tick*(F[j][2]+1))
                    if pts!=dts:f=0xc0;b=tsb(3,pts)+tsb(1,dts)
                    else:f=0x80;b=tsb(2,pts)
                if i==0 and off==0: f|=1;b+=EXT
                out.append(b'\0\0\1\xe0'+struct.pack('>H',3+h+n)+b'\x83'+bytes([f,h])+b.ljust(h,b'\xff')+v[off:off+n])
        if room: out.append(pad(room))
    o=b''.join(out)+b'\0\0\1\xb9';assert len(o)==total+4,(len(o),total)
    return o
EXT=b'\x1e\x67\x06'      # P-STD buffer field, as in the originals (checked in selftest)
def size_overhead(vlen,alen): return int((vlen*4096/4077+alen*4096/4073)*16384/16350)+16384+4
