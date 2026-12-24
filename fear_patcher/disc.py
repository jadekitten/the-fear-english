"""Reads one disc of The Fear: which disc it is, its movies, and its /ZZZ/DATAn.BIN archive"""
import struct
import pycdlib
# archive entry numbers on each disc for the entries that hold Japanese text (keyed by their number on disc 1)
INDEX={1: {0: 0, 1: 1, 2: 2, 5: 5, 7: 7, 8: 8, 10: 10, 563: 563, 564: 564, 565: 565, 566: 566, 567: 567, 568: 568, 569: 569, 570: 570, 571: 571, 572: 572, 573: 573, 574: 574, 575: 575, 576: 576, 577: 577, 578: 578, 579: 579, 580: 580, 581: 581, 582: 582, 583: 583, 611: 611, 612: 612, 626: 626},
       2: {0: 0, 1: 1, 2: 2, 5: 5, 7: 7, 8: 8, 10: 10, 563: 674, 564: 675, 565: 676, 566: 677, 567: 678, 568: 679, 569: 680, 570: 681, 571: 682, 572: 683, 573: 684, 574: 685, 575: 686, 576: 687, 577: 688, 578: 689, 579: 690, 580: 691, 581: 692, 582: 693, 583: 694, 611: 722, 612: 723, 626: 737},
       3: {0: 0, 1: 1, 2: 2, 5: 5, 7: 7, 8: 8, 10: 10, 563: 755, 564: 756, 565: 757, 566: 758, 567: 759, 568: 760, 569: 761, 570: 762, 571: 763, 572: 764, 573: 765, 574: 766, 575: 767, 576: 768, 577: 769, 578: 770, 579: 771, 580: 772, 581: 773, 582: 774, 583: 775, 611: 803, 612: 804, 626: 818},
       4: {0: 0, 1: 1, 2: 2, 5: 5, 7: 7, 8: 8, 10: 10, 563: 715, 564: 716, 565: 717, 566: 718, 567: 719, 568: 720, 569: 721, 570: 722, 571: 723, 572: 724, 573: 725, 574: 726, 575: 727, 576: 728, 577: 729, 578: 730, 579: 731, 580: 732, 581: 733, 582: 734, 583: 735, 611: 763, 612: 764, 626: 778}}
f=iso=None;number=0
def open_iso(path):
    global f,iso,number,elf_pos,elf_len,start,table
    f=open(path,'rb');iso=pycdlib.PyCdlib();iso.open(path)
    for number in(1,2,3,4):
        try: r=iso.get_record(iso_path=f'/SLPM_650.4{number-1};1');break
        except pycdlib.pycdlibexception.PyCdlibException: pass
    else: raise SystemExit('This is not a disc of The Fear (SLPM-65040 to SLPM-65043).')
    elf_pos,elf_len=r.extent_location()*2048,r.data_length
    start=iso.get_record(iso_path=f'/ZZZ/DATA{number}.BIN;1').extent_location()*2048
    n,base=struct.unpack('<II',read(start,8));v=struct.unpack(f'<{2*n}I',read(start+8,8*n))
    table=[(start+(base+v[2*i])*2048,v[2*i+1]*2048) for i in range(n)]
def read(pos,size): f.seek(pos);return f.read(size)
def has(k): return k in INDEX[number]
def where(k): return table[INDEX[number][k]]
def entry(k): return read(*where(k))
def movie(rel):
    """(position, length, position of the length field in the directory record)"""
    x=iso.get_record(iso_path=f'/{rel};1');pos,size=x.extent_location(),x.data_length
    d=x.parent.extent_location()*2048;tab=read(d,x.parent.data_length);name=(rel.split('/')[-1]+';1').encode();q=0
    while True:
        n=tab[q]
        if n==0: q=(q//2048+1)*2048;continue
        if tab[q+33:q+33+tab[q+32]]==name: break
        q+=n
    if struct.unpack_from('<IxxxxI',tab,q+2)!=(pos,size): raise RuntimeError('directory record '+rel)
    return pos*2048,size,d+q+10
