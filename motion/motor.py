"""Motor dos Reels animados do @quebra.cuca.diario (cairo + ffmpeg). Ver motion/README.md."""
import json,math,io,os,subprocess,sys,wave
import numpy as np, cairocffi as C, cairosvg, cv2
W,H,FPS=1080,1920,30
AQUI=os.path.dirname(os.path.abspath(__file__));CACHE=os.path.join(AQUI,'.cache')
def _prepara():
    """Baixa os emojis vetoriais Noto (Apache 2.0) e instala as fontes do repositorio, uma vez."""
    import glob,shutil
    f=os.path.join(CACHE,'package','icons.json')
    if not os.path.exists(f):
        os.makedirs(CACHE,exist_ok=True);subprocess.run(['npm','pack','@iconify-json/noto','--silent'],cwd=CACHE,check=True,stdout=subprocess.DEVNULL)
        subprocess.run(['tar','xzf',glob.glob(CACHE+'/*.tgz')[0],'-C',CACHE],check=True)
    d=os.path.expanduser('~/.fonts');os.makedirs(d,exist_ok=True)
    for o in glob.glob(os.path.join(AQUI,'..','fonts','*.otf')):
        if not os.path.exists(os.path.join(d,os.path.basename(o))): shutil.copy(o,d)
    return json.load(open(f))
_I=_prepara();IC=_I['icons']
_c={}
def hx(s): s=s.lstrip('#');return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def emo_s(n,px):
    k=(n,px)
    if k not in _c:
        i=IC[n];w=i.get('width',_I.get('width',16));h=i.get('height',_I.get('height',16))
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{px}" height="{px}">{i["body"]}</svg>'
        _c[k]=C.ImageSurface.create_from_png(io.BytesIO(cairosvg.svg2png(svg.encode(),output_width=px,output_height=px)))
    return _c[k]
def emo(x,n,cx,cy,s,flip=False,rot=0,a=1,sy=1):
    if s<2 or a<=0:return
    b=max(32,int(math.ceil(s/64)*64)); im=emo_s(n,b)
    x.save();x.translate(cx,cy);x.rotate(rot);x.scale((-1 if flip else 1)*s/b,sy*s/b)
    x.set_source_surface(im,-b/2,-b/2);x.paint_with_alpha(min(1,a));x.restore()
def rr(x,x0,y0,w,h,r):
    r=min(r,w/2,h/2);x.new_sub_path();x.arc(x0+w-r,y0+r,r,-math.pi/2,0);x.arc(x0+w-r,y0+h-r,r,0,math.pi/2);x.arc(x0+r,y0+h-r,r,math.pi/2,math.pi);x.arc(x0+r,y0+r,r,math.pi,1.5*math.pi);x.close_path()
def fill(x,c,a=1): x.set_source_rgba(*hx(c),a);x.fill()
def box(x,x0,y0,w,h,r,c,a=1): rr(x,x0,y0,w,h,r);fill(x,c,a)
def txt(x,s,cx,cy,sz,c='#ffffff',ol=None,ow=0,a=1,maxw=940,scale=1,black=True):
    """centro vertical pela altura das maiusculas"""
    if scale<=0:return
    x.select_font_face('Inter Display Black' if black else 'Inter Display',0,0 if black else 1);x.set_font_size(sz)
    e=x.text_extents(s)
    if e[2]>maxw: sz*=maxw/e[2];x.set_font_size(sz);e=x.text_extents(s)
    x.save();x.translate(cx,cy);x.scale(scale,scale);x.move_to(-e[2]/2-e[0],sz*.36);x.text_path(s)
    if ol: x.set_line_join(1);x.set_line_width(ow or sz*.2);x.set_source_rgba(*hx(ol),a);x.stroke_preserve()
    x.set_source_rgba(*hx(c),a);x.fill();x.restore()
cl=lambda v,a=0,b=1:max(a,min(b,v))
def ease(t): t=cl(t);return t*t*(3-2*t)
def pop(t):
    t=cl(t);return 0 if t<=0 else 1+2.4*(t-1)**3+1.4*(t-1)**2
def handle(x,y=1590,c='#ffffff'): txt(x,'@quebra.cuca.diario',540,y,38,c,a=.8,black=False)
def cta(x,t,l1,l2,y=1420,bg='#FFD23F',fg='#1d1147'):
    """faixa final"""
    s=pop(t/.35)
    if s<=0:return
    x.save();x.translate(540,y);x.scale(s,s);x.translate(-540,-y)
    box(x,90,y-105,900,222,56,'#000000',.22);box(x,90,y-115,900,220,56,bg)
    txt(x,l1,540,y-45,64,fg,maxw=820);txt(x,l2,540,y+42,42,fg,maxw=820,black=False);x.restore()
def grad(c1,c2,deco=None):
    s=C.ImageSurface(1,W,H);x=C.Context(s);g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*hx(c1));g.add_color_stop_rgb(1,*hx(c2));x.set_source(g);x.paint()
    if deco:deco(x)
    return s
# ---------- audio
SR=44100
def env(n,k): return np.exp(-np.arange(n)/SR*k)
def tone(f,d,k,h=(1,.3,.1)):
    n=int(d*SR);t=np.arange(n)/SR;return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*env(n,k)*np.minimum(1,np.arange(n)/150)
rng=np.random.default_rng(7)
def noise(d,k,hp=True):
    n=int(d*SR);z=rng.normal(size=n);z=np.diff(z,prepend=0) if hp else np.convolve(z,np.ones(30)/30,'same')*4
    return z*env(n,k)
def sweep(f0,f1,d,k): 
    n=int(d*SR);f=np.linspace(f0,f1,n);return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,k)
SFX=dict(pop=lambda:sweep(420,980,.12,22)*.5,whoosh=lambda:noise(.28,9,False)*np.sin(np.linspace(0,np.pi,int(.28*SR)))*.55,
 tick=lambda:tone(1500,.05,70)*.35,ding=lambda:(tone(880,1.1,4)+np.pad(tone(1320,1.0,4),(int(.1*SR),0))[:int(1.1*SR)])*.3,
 thud=lambda:sweep(170,55,.22,14)*.9,down=lambda:sweep(700,220,.3,7)*.35,rocket=lambda:noise(1.0,2.5,False)*.6,
 cheer=lambda:sum(np.pad(tone(f,.7,4),(int(i*.09*SR),int((3-i)*.09*SR)+4))[:int(.95*SR)] for i,f in enumerate((523,659,784,1047)))*.28,
 beep=lambda:tone(740,.12,16)*.4)
def audio(path,dur,sfx,bpm=120,root=220,mus=.5,stop=None):
    n=int(dur*SR);a=np.zeros(n+SR*2);b=60/bpm
    def put(t,s,g=1):
        i=int(t*SR)
        if 0<=i<n: a[i:i+len(s)]+=s*g
    pr=[0,-3,-7,-5];sc=[0,4,7,12,7,4,7,12]
    k=0
    while k*b/2<(stop or dur):
        t=k*b/2;ch=pr[(k//8)%4]
        if k%2==0: put(t,sweep(130,48,.16,18),.75*mus);
        else: put(t,noise(.04,90),.10*mus)
        if k%4==2: put(t,noise(.12,28),.16*mus)
        put(t,tone(root/2*2**(ch/12),b*.45,5,(1,.4,.2)),.30*mus)
        put(t,tone(root*2*2**((ch+sc[k%8])/12),.3,9,(1,0,.25)),.22*mus);k+=1
    for t,nm,*g in sfx: put(t,SFX[nm](),g[0] if g else 1)
    a=np.tanh(a[:n]*1.15)*.85;f=int(.03*SR);a[-f:]*=np.linspace(1,0,f)
    with wave.open(path,'w') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype('<i2').tobytes())
def frame(bg,draw,t):
    s=C.ImageSurface(1,W,H);x=C.Context(s);x.set_source_surface(bg);x.paint();draw(x,t);s.flush()
    return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,s.get_stride()//4,4)[:,:W],cv2.COLOR_BGRA2RGB)
def render(name,bg,draw,dur,**au):
    os.makedirs('out',exist_ok=True);wv=f'out/{name}.wav';audio(wv,dur,**au);tmp=f'out/{name}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',wv,'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
    for i in range(round(dur*FPS)): p.stdin.write(frame(bg,draw,i/FPS).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,f'out/{name}.mp4');os.remove(wv)
def stills(name,bg,draw,ts):
    os.makedirs('out',exist_ok=True)
    ims=[cv2.resize(frame(bg,draw,t),(432,768),interpolation=cv2.INTER_AREA) for t in ts]
    cv2.imwrite(f'out/{name}.jpg',cv2.cvtColor(np.hstack(ims),cv2.COLOR_RGB2BGR),[1,90])
