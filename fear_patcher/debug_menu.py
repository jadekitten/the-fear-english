"""Debug menu (hold L1+R1, press Select) and the save title. patches() returns [(file offset, old, new)] for SLPM_650.4x (identical on all 4 discs)"""
import struct
HOOK=0x10fa60; CALL=0x13e68c; MENU=0x133990
R=dict(zero=0,at=1,a0=4,t0=8,t1=9,t2=10,t3=11,t4=12,gp=28)
I=lambda op,rs,rt,im:op<<26|R[rs]<<21|R[rt]<<16|(im&0xffff)
def code():
    p=[];lab=17
    def br(op,rs,rt): i=len(p);p.append(I(op,rs,rt,lab-i-1))
    p.append(I(15,'zero','t0',0x1a))            #0 lui t0,0x1a
    p.append(I(35,'t0','t1',-0x35c0))           #1 lw t1,menu_open
    br(5,'t1','zero')                           #2 bnez t1,go
    p.append(0)                                 #3
    p.append(I(40,'t0','zero',0x4ad8))          #4 sb zero,enable
    p.append(I(35,'gp','t2',-0x77b8))           #5 lw t2,pad now
    p.append(I(12,'t2','t2',0x10c))             #6 andi t2,L1|R1|SELECT
    p.append(I(9,'zero','t3',0x10c))            #7
    br(5,'t2','t3')                             #8 bne -> go
    p.append(I(35,'gp','t4',-0x77bc))           #9 lw t4,pad before
    p.append(I(12,'t4','t4',0x100))             #10
    br(5,'t4','zero')                           #11 select already held
    p.append(I(9,'zero','t3',1))                #12
    p.append(I(40,'t0','t3',0x4ad8))            #13 enable=1
    p.append(I(43,'gp','zero',-0x77bc))         #14 pad before=0
    p.append(0);p.append(0)                     #15,16
    assert len(p)==lab
    p.append(2<<26|MENU>>2);p.append(0)
    return struct.pack('<%dI'%len(p),*p)
def patches(elf):
    o=lambda va:va-0x100000+0x80
    c=code();j=struct.pack('<I',3<<26|HOOK>>2)
    assert elf[o(CALL):o(CALL)+4]==struct.pack('<I',3<<26|MENU>>2) and elf[o(HOOK):o(HOOK)+4]==bytes.fromhex('40ffbd27')
    T='ｔｈｅ　　ＦＥＡＲデータ　'.encode('cp932');N='ｔｈｅ　ＦＥＡＲ　Ｄａｔａ'.encode('cp932')   # save title in the PS2 browser
    assert len(T)==len(N) and elf.count(T)==1
    return [(elf.index(T),T,N),(o(HOOK),elf[o(HOOK):o(HOOK)+len(c)],c),(o(CALL),elf[o(CALL):o(CALL)+4],j)]
