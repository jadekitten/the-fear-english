"""Burns the English subtitles into one movie and puts it back together with its original sound"""
import os,subprocess
from PIL import ImageFont
from . import pss_muxer as pssmux
HEAD='[Script Info]\nScriptType: v4.00+\nPlayResX: 640\nPlayResY: 480\nScaledBorderAndShadow: yes\nWrapStyle: 2\nYCbCr Matrix: TV.601\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Default,Segoe UI Semibold,22,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,1.8,0.6,2,30,30,%d,1\nStyle: Quote,Georgia,24,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1\nStyle: Ref,Georgia,20,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,9,0,0,0,1\nStyle: Warn,Arial,24,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
# the two Japanese title cards that are redrawn
CARDS={2: ['Dialogue: 2,0:00:05.50,0:00:08.25,Warn,,0,0,0,,{\\an5\\pos(320,238)\\fad(120,160)}This game contains scenes of violence\\Nand graphic content.'], 35: ['Dialogue: 2,0:00:00.00,0:00:07.00,Quote,,0,0,0,,{\\an7\\pos(72,140)\\fad(80,1450)}“How awesome is this place!\\NThis is none other than the house of God,\\Nand this is the gate of heaven.”', 'Dialogue: 2,0:00:00.00,0:00:07.00,Ref,,0,0,0,,{\\an9\\pos(568,254)\\fad(80,1450)}Genesis 28:17']}
MASKS={2: "drawbox=enable='between(t,5.50,8.25)':x=0:y=0:w=iw:h=ih:color=black:t=fill", 35: 'drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill'}
def ass_time(t):
    t=max(0.,float(t));s=t%60;return f"{int(t//3600)}:{int((t%3600)//60):02d}:{s:05.2f}"
F={s:ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',int(s*.75)*4) for s in(22,20,18)}   # libass sizes by line height
def wid(t,s): return F[s].getlength(t)/4
def bal(t,s,maxw):
    """fewest lines that fit, split as evenly as possible"""
    w=t.split();n=len(w)
    if wid(t,s)<=maxw: return [t]
    best=None
    for i in range(1,n):
        a,b=' '.join(w[:i]),' '.join(w[i:]);m=max(wid(a,s),wid(b,s))
        if m<=maxw:
            sc=m-(25 if a[-1] in ',.?!;:' else 0)
            if best is None or sc<best[0]: best=(sc,[a,b])
    if best: return best[1]
    for i in range(1,n-1):
        for j in range(i+1,n):
            L=[' '.join(w[:i]),' '.join(w[i:j]),' '.join(w[j:])];m=max(wid(x,s) for x in L)
            if m<=maxw and (best is None or m<best[0]): best=(m,L)
    return best[1] if best else None
def body(t):
    parts=[p.strip() for p in t.split(' / ')]
    if len(parts)>1: parts=['- '+p for p in parts]
    for s in(22,20,18):
        L=[]
        for p in parts:
            r=bal(p,s,560)
            if r is None: break
            L+=r
        else:
            if len(L)<=(2 if s==22 else 3) or s==18: break
    esc=[x.replace('\\','\\\\').replace('{','\\{') for x in L]
    return ('' if s==22 else '{\\fs%d}'%s)+'\\N'.join(esc),len(L)
def ass(c,q,wide):
    """wide: letterboxed movie. All others play under the camcorder's counter, so their subtitles sit above it"""
    o=[HEAD%(44 if wide else 78)]+[e+'\n' for e in CARDS.get(c,[])]
    for s,e,t in q: o.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Default,,0,0,0,,{body(t)[0]}\n")
    return ''.join(o)
def build(c,raw,q,wide,duration,tmp,ffmpeg='ffmpeg'):
    """raw .PSS bytes -> .PSS bytes with subtitles, never longer than the original"""
    ov,pcm,sysh=pssmux.demux(raw);orig=len(raw);out=os.path.join(tmp,f'{c}.m2v')
    with open(os.path.join(tmp,f'{c}.ass'),'w',encoding='utf-8-sig') as f: f.write(ass(c,q,wide))
    br=int(max(300,min(4900,len(ov)*8/duration/1000*.985)))
    vf=(MASKS[c]+',' if c in MASKS else '')+f'ass={c}.ass'
    for k in range(5):
        r=subprocess.run([ffmpeg,'-v','error','-y','-threads','2','-f','mpegvideo','-framerate','30000/1001','-i','-','-vf',vf,'-fps_mode','passthrough','-an','-c:v','mpeg2video','-pix_fmt','yuv420p','-b:v',f'{br}k','-maxrate','5000k','-bufsize','1835008','-g','15','-bf','2','-mbd','rd','-trellis','1','-f','mpeg2video',f'{c}.m2v'],cwd=tmp,capture_output=True,input=ov)
        if r.returncode: raise RuntimeError(f'movie {c}: ffmpeg: {r.stderr[-400:]}')
        with open(out,'rb') as f: v=f.read()
        o=pssmux.mux(v,pcm,sysh)
        if len(o)<=orig: break
        br=int(br*orig/len(o)*.97)
    else: raise RuntimeError(f'movie {c} does not fit')
    os.remove(out);os.remove(os.path.join(tmp,f'{c}.ass'));return o
