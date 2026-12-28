"""Reels da semana de 28/12/2026 (curiosidades #034 a #040 e desafios #041 a #047).
Uso: python semana_2026_12_28.py s [chave ...]  -> quadros de conferencia em out/
     python semana_2026_12_28.py r [chave ...]  -> videos em out/
     python semana_2026_12_28.py p              -> grava docs/<fila>/NNN/ (reel.mp4 + post.json)
"""
from motor import *
import random,shutil
R={};P={}
SIGA='Siga @quebra.cuca.diario para 1 desafio novo por dia 🧩'
def sil(x,n,cx,cy,s,c='#1a1a2e',a=1,rot=0):
    """emoji como silhueta (mascara)"""
    if s<2 or a<=0:return
    b=max(32,int(math.ceil(s/64)*64));im=emo_s(n,b)
    x.save();x.translate(cx,cy);x.rotate(rot);x.scale(s/b,s/b);x.set_source_rgba(*hx(c),a);x.mask_surface(im,-b/2,-b/2);x.restore()
def bar(x,t,t0,t1,y,c1,c2='#ffffff'):
    f=1-cl((t-t0)/(t1-t0));box(x,140,y,800,30,15,c2,.25);box(x,140,y,max(30,800*f),30,15,c1)

# =============================================================== C034 qual bolinha chega primeiro (fisica)
# Tres trilhos com o mesmo comeco e o mesmo fim. Tempo calculado por conservacao de energia (sem atrito).
L34,H34=700,180;XA34=230
def cyc_theta(ratio):
    lo,hi=.1,2*math.pi-.01
    for _ in range(80):
        m=(lo+hi)/2;f=(m-math.sin(m))/(1-math.cos(m))
        lo,hi=(m,hi) if f<ratio else (lo,m)
    return (lo+hi)/2
TH34=cyc_theta(L34/H34);RC34=H34/(1-math.cos(TH34))
def path34(k,n=600):
    if k==0: return [(L34*i/n,H34*i/n) for i in range(n+1)]                       # reta
    if k==1: return [(RC34*(th-math.sin(th)),RC34*(1-math.cos(th))) for th in np.linspace(0,TH34,n+1)]  # curva (cicloide)
    rr_=70;pts=[(0,H34*i/n) for i in range(n//3)]                                     # degrau: desce reto e segue plano
    for a in np.linspace(math.pi,math.pi*1.5,n//3): pts.append((rr_+rr_*math.cos(a),H34-rr_-rr_*math.sin(a)))
    pts+= [(rr_+(L34-rr_)*i/(n//3),H34) for i in range(1,n//3+1)]
    return pts
def tempos34(p):
    t=[0.0]
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        v=math.sqrt(2*max(1e-6,(y0+y1)/2));t.append(t[-1]+math.hypot(x1-x0,y1-y0)/v)
    return np.array(t)
PT34=[path34(k) for k in range(3)];TT34=[tempos34(p) for p in PT34]
ORD34=sorted(range(3),key=lambda k:TT34[k][-1])
NM34=['Reta','Curva','Degrau'];LETRA34=['A','B','C'];COR34=['#38BDF8','#FF4F81','#FFD23F']
LANE34=[(0,0),(2,1),(1,2)]   # (trilho, faixa): A=reta, B=degrau, C=curva
SC34=2.4/TT34[ORD34[0]][-1]*1.0  # o mais rapido leva 2,4 s
S34=2.8
def pos34(k,tt):
    t=tt/SC34 if SC34 else 0;T=TT34[k]
    if t>=T[-1]: return PT34[k][-1],True
    i=int(np.searchsorted(T,t));i=max(1,i);f=(t-T[i-1])/max(1e-9,T[i]-T[i-1])
    (x0,y0),(x1,y1)=PT34[k][i-1],PT34[k][i];return (x0+(x1-x0)*f,y0+(y1-y0)*f),False
WIN34=ORD34[0];LAST34=ORD34[-1]
def y34(f): return 590+f*255
def d34(x,t):
    u=t-S34;fim=SC34*TT34[LAST34][-1]
    if u<fim+.2: txt(x,'Qual bolinha',540,300,118,ol='#3b0764',ow=24);txt(x,'chega primeiro?',540,425,104,'#FFD23F',ol='#3b0764',ow=22)
    else:
        e=u-fim-.2;txt(x,'A CURVA!',540,300,140,'#FF4F81',ol='#3b0764',ow=28,scale=pop(e/.3))
        txt(x,'O caminho mais curto não é o mais rápido',540,420,46,maxw=960,black=False,a=cl(e/.4))
    for k,fx in LANE34:
        y0=y34(fx);ox=XA34
        x.move_to(ox+PT34[k][0][0],y0+PT34[k][0][1])
        for px,py in PT34[k][::6]: x.line_to(ox+px,y0+py)
        x.line_to(ox+PT34[k][-1][0],y0+PT34[k][-1][1]);x.set_line_width(14);x.set_line_cap(1);x.set_line_join(1);x.set_source_rgba(1,1,1,.85);x.stroke()
        # chegada
        box(x,ox+L34+28,y0+H34-70,12,90,6,'#ffffff',.9)
        x.arc(120,y0+H34/2-20,46,0,7);fill(x,COR34[k]);txt(x,LETRA34[fx],120,y0+H34/2-20,60,'#2a0a4a')
        if u<0: (px,py),ok=PT34[k][0],False;py-=4*abs(math.sin(t*8+fx))
        else: (px,py),ok=pos34(k,u)
        nx,ny=0,-1
        x.arc(ox+px,y0+py-26,26,0,7);fill(x,COR34[k]);x.arc(ox+px-8,y0+py-35,8,0,7);fill(x,'#ffffff',.6)
        if ok and u>0:
            ordem=ORD34.index(k)+1;s=pop((u-SC34*TT34[k][-1])/.3)
            x.arc(ox+L34+95,y0+H34-40,40*s,0,7);fill(x,'#ffffff');txt(x,f'{ordem}º',ox+L34+95,y0+H34-40,44,'#2a0a4a',scale=s)
    if 0<=t<S34:
        n=3-int(t/(S34/3));txt(x,str(max(1,n)),540,1560,90,'#FFD23F',scale=1.2-.2*((t/(S34/3))%1))
    if u>fim+1.4: cta(x,u-fim-1.4,'Você acertou?','Salve e mande pra quem vai errar',y=1500)
    handle(x,1660)
def dc34(x):
    r=random.Random(4)
    for _ in range(60): x.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(2,6),0,7);fill(x,'#ffffff',r.uniform(.1,.35))
F34=S34+SC34*TT34[LAST34][-1]
R['c034_qual_bolinha']=dict(bg=lambda:grad('#5b21b6','#1e1b4b',dc34),draw=d34,dur=F34+.2+3.6,ts=[.5,1.6,S34+1.2,S34+2.6,F34+2.5],
 au=dict(bpm=124,root=233,sfx=[(0,'beep'),(S34/3,'beep'),(2*S34/3,'beep'),(S34,'whoosh',1.2)]+[(S34+SC34*TT34[k][-1],'ding' if k==WIN34 else 'pop') for k in range(3)]+[(F34+1.6,'pop')]))
P['c034_qual_bolinha']=dict(fila='curiosidades',num=34,desafio='fisica',
 resposta=f"{LETRA34[dict(LANE34)[WIN34]]}, a curva (a reta chega por último)",
 legenda="A reta é o caminho mais curto, mas não o mais rápido 🤯 Em qual você apostou? Comenta e salva pra mostrar pra alguém.\n\nFonte: MacTutor, Universidade de St Andrews, sobre a curva de descida mais rápida (https://mathshistory.st-andrews.ac.uk/HistTopics/Brachistochrone.html)",
 tags='#fisica #ciencia #curiosidades #desafio #vocesabia')

# =============================================================== C035 ache o peixe diferente
r35=random.Random(21);F35=[]
for row in range(5):
    for col in range(4):
        F35.append((180+col*240+r35.uniform(-40,40)+(60 if row%2 else 0)-30,700+row*165+r35.uniform(-20,20),r35.uniform(0,6.28)))
INT35=13
T35A,T35B=1.0,7.0
def d35(x,t):
    if t<T35B: txt(x,'Ache o peixe',540,300,124,ol='#0c4a6e',ow=26);txt(x,'diferente!',540,425,110,'#FFE14D',ol='#0c4a6e',ow=24)
    else: txt(x,'Achou?',540,330,140,'#FFE14D',ol='#0c4a6e',ow=28,scale=pop((t-T35B)/.3))
    rv=ease((t-T35B)/.4)
    for i,(fx,fy,ph) in enumerate(F35):
        cx=fx+28*math.sin(t*1.3+ph);cy=fy+14*math.sin(t*2.1+ph*1.7)
        a=1-.75*rv if i!=INT35 else 1
        emo(x,'tropical-fish',cx,cy,135,sy=(-1 if i==INT35 else 1),rot=.08*math.sin(t*3+ph),a=a)
        if i==INT35 and rv>0:
            x.arc(cx,cy,100+8*math.sin(t*8),0,7);x.set_line_width(12);x.set_source_rgba(*hx('#FFE14D'),rv);x.stroke()
    if T35A<=t<T35B: bar(x,t,T35A,T35B,1540,'#FFE14D')
    if T35B+.4<t<T35B+1.3: txt(x,'Ele está de cabeça pra baixo!',540,1535,56,'#ffffff',a=cl((t-T35B-.4)/.3),maxw=960)
    if t>T35B+1.3: cta(x,t-T35B-1.3,'Achou em quantos segundos?','Comenta e desafie um amigo',y=1500)
    handle(x,1660)
def dc35(x):
    r=random.Random(8)
    for _ in range(40): x.arc(r.uniform(0,W),r.uniform(500,H),r.uniform(6,18),0,7);x.set_line_width(3);x.set_source_rgba(1,1,1,.25);x.stroke()
    for i in range(7):
        x.move_to(60+i*160,H);x.curve_to(30+i*160,1750,100+i*160,1700,70+i*160,1600);x.set_line_width(22);x.set_line_cap(1);x.set_source_rgba(*hx('#16a34a'),.55);x.stroke()
R['c035_peixe_diferente']=dict(bg=lambda:grad('#0ea5e9','#075985',dc35),draw=d35,dur=T35B+4.2,ts=[.5,3,6.5,T35B+.8,T35B+3],
 au=dict(bpm=108,root=247,sfx=[(T35A+i,'tick') for i in range(6)]+[(T35B,'ding'),(T35B+1.3,'pop')]))
P['c035_peixe_diferente']=dict(fila='curiosidades',num=35,desafio='intruso',resposta='O peixe de cabeça pra baixo (4ª fileira)',
 legenda="Tem um peixe diferente nesse cardume 🐠 Em quantos segundos você achou? Comenta e manda pra quem se acha bom de olho.",
 tags='#desafio #achaodiferente #testedeatencao #quebracabeca #jogomental')

# =============================================================== C036 pause no 2027 (31/12)
r36=random.Random(2027);SQ36=[]
while len(SQ36)<200:
    b=[n for n in range(2000,2100) if n!=2027];r36.shuffle(b);b=b[:13]+[2027];SQ36+=b
D36=10.0;CT36=7.6
def num36(t): return SQ36[int(t*30)//2]
def d36(x,t):
    txt(x,'Pause no 2027!',540,300,128,'#FFD23F',ol='#1e1b4b',ow=24,scale=1+.02*math.sin(t*7))
    txt(x,'Segure a tela pra pausar',540,425,62,black=False)
    box(x,110,640,860,560,80,'#000000',.35);box(x,110,626,860,560,80,'#151238')
    x.set_line_width(8);rr(x,110,626,860,560,80);x.set_source_rgba(*hx('#FFD23F'),.6+.3*math.sin(t*6));x.stroke()
    n=num36(t);txt(x,str(n),540,905,300,'#ffffff',maxw=760)
    for i in range(14):
        a=i/14*6.283+t*1.2;x.arc(540+330*math.cos(a)*1.25,905+230*math.sin(a),7,0,7);fill(x,'#FFD23F',.5+.5*math.sin(t*5+i))
    if t<CT36: txt(x,'Deu quanto? Comenta!',540,1330,74,'#FFD23F',a=.9)
    else: cta(x,t-CT36,'Que número você pegou?','Manda pra alguém tentar também',y=1370)
    handle(x,1660)
def dc36(x):
    r=random.Random(31)
    for _ in range(140): x.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(1.5,4.5),0,7);fill(x,'#ffffff',r.uniform(.2,.8))
R['c036_pause_2027']=dict(bg=lambda:grad('#1e1b4b','#4c1d95',dc36),draw=d36,dur=D36,ts=[.5,2.03,5,8.5],
 au=dict(bpm=140,root=262,mus=.6,sfx=[(i*.25,'tick',.35) for i in range(int(CT36*4))]+[(CT36,'pop')]))
P['c036_pause_2027']=dict(fila='curiosidades',num=36,desafio='pause',resposta='Sem resposta certa (o 2027 aparece várias vezes)',
 legenda="Consegue pausar bem no 2027? 🎆 Comenta o número que você pegou e manda pra alguém tentar antes da virada!",
 tags='#2027 #anonovo #reveillon #desafio #brincadeira')

# =============================================================== C037 adivinhe pela silhueta
S37=[('flamingo','Flamingo'),('kangaroo','Canguru'),('sloth','Bicho-preguiça')];ST37=3.6
def d37(x,t):
    k=min(2,int(t/ST37));u=t-k*ST37
    if t<3*ST37: txt(x,'Adivinhe',540,290,112,'#1e293b');txt(x,'pela sombra!',540,410,112,'#ea580c')
    else: txt(x,'Quantas acertou?',540,330,118,'#ea580c',scale=pop((t-3*ST37)/.3))
    for i in range(3):
        x.arc(390+i*150,515,24,0,7);fill(x,'#ea580c' if i<=k else '#1e293b',1 if i<=k else .2)
    if t<3*ST37:
        n,nm=S37[k];sp=pop(u/.3)
        x.arc(540,930,330,0,7);fill(x,'#ffffff',.75);x.arc(540,930,330,0,7);x.set_line_width(10);x.set_source_rgba(*hx('#ea580c'),.5);x.stroke()
        rot=.07*math.sin(t*4);sz=470*sp*(1+.03*math.sin(t*6))
        if u<2.4:
            sil(x,n,540,930,sz,'#1e293b',rot=rot)
            f=1-u/2.4;x.arc(540,1340,46,-math.pi/2,-math.pi/2+6.283*f);x.line_to(540,1340);x.close_path();fill(x,'#ea580c')
            txt(x,'?',540,1450,90,'#1e293b')
        else:
            e=u-2.4;emo(x,n,540,930,sz*(1+.12*math.sin(math.pi*cl(e/.3))),rot=rot)
            txt(x,nm,540,1400,110,'#ea580c',ol='#ffffff',ow=20,scale=pop(e/.3))
    else:
        e=t-3*ST37
        for i,(n,nm) in enumerate(S37): emo(x,n,240+i*300,880,240*pop((e-i*.1)/.3),rot=.06*math.sin(t*5+i))
        cta(x,e-.5,'Comenta: 0, 1, 2 ou 3?','e manda pra alguém tentar',y=1320,bg='#1e293b',fg='#ffffff')
    handle(x,1660,'#1e293b')
def dc37(x):
    for i in range(14):
        x.save();x.translate(540,930);x.rotate(i*math.pi/7);x.move_to(0,0);x.line_to(1400,-120);x.line_to(1400,120);x.close_path();fill(x,'#ffffff',.18);x.restore()
R['c037_silhueta']=dict(bg=lambda:grad('#fdba74','#fde68a',dc37),draw=d37,dur=3*ST37+2.6,ts=[.5,2.9,5,9.5,3*ST37+1.8],
 au=dict(bpm=116,root=220,sfx=[(i*ST37,'whoosh') for i in range(3)]+[(i*ST37+2.4,'ding') for i in range(3)]+[(3*ST37+.5,'pop')]))
P['c037_silhueta']=dict(fila='curiosidades',num=37,desafio='silhueta',resposta='Flamingo, canguru e bicho-preguiça',
 legenda="Quantas sombras você acertou de primeira? 🐾 Comenta seu placar e manda pra alguém da família tentar.",
 tags='#desafio #adivinhe #animais #quebracabeca #brincadeira')

# =============================================================== C038 corrida de baloes
C38=['#EF4444','#3B82F6','#FACC15','#22C55E'];N38=['Vermelho','Azul','Amarelo','Verde'];X38=[210,430,650,870]
kf38={0:([0,1,2,3,4,5,6,7,7.6,9],[0,.12,.25,.38,.51,.64,.77,.9,.99,1.0]),
      1:([0,1,2,3,4,5,6,7,7.75,9],[0,.2,.27,.48,.52,.71,.76,.93,.985,1.0]),
      2:([0,1,2,3,3.6,4.2,9],[0,.22,.45,.66,.72,.73,.73]),
      3:([0,2,4,6,7,9],[0,.08,.2,.36,.5,.62])}
tb38=np.arange(0,9,1/60);PP38={}
for k,(a,b) in kf38.items():
    z=np.interp(tb38,a,b);g=np.exp(-np.linspace(-2.5,2.5,19)**2/2);g/=g.sum();PP38[k]=np.convolve(np.pad(z,9,'edge'),g,'valid')
def p38(k,u): return float(np.interp(u,tb38,PP38[k]))
def fin38(k):
    i=np.argmax(PP38[k]>=.97);return tb38[i] if PP38[k][i]>=.97 else 99
WIN38=min(range(4),key=fin38);S38=2.2;YF38=640;Y038=1290
TW38=S38+fin38(WIN38)
def balao(x,cx,cy,c,s=1,a=1):
    x.save();x.translate(cx,cy);x.scale(s,s)
    x.move_to(0,85);x.curve_to(-14,130,14,170,-6,230);x.set_line_width(4);x.set_source_rgba(1,1,1,.8*a);x.stroke()
    x.save();x.scale(.82,1);x.arc(0,0,95,0,7);x.restore();fill(x,c,a)
    x.move_to(-12,92);x.line_to(12,92);x.line_to(0,78);x.close_path();fill(x,c,a)
    x.save();x.scale(.5,1);x.arc(-70,-38,22,0,7);x.restore();fill(x,'#ffffff',.45*a);x.restore()
def d38(x,t):
    u=t-S38
    if u<0: txt(x,'Qual balão',540,290,116,ol='#0c4a6e',ow=24);txt(x,'chega primeiro?',540,410,96,'#FFE14D',ol='#0c4a6e',ow=22)
    elif t<TW38: txt(x,'Qual balão chega primeiro?',540,330,80,ol='#0c4a6e',ow=18)
    else: txt(x,'O VERMELHO!' if WIN38==0 else N38[WIN38].upper()+'!',540,330,130,C38[WIN38],ol='#ffffff',ow=26,scale=pop((t-TW38)/.3))
    # linha de chegada
    for i in range(27): x.rectangle(i*40,YF38-95,40,20);fill(x,'#111111' if i%2 else '#ffffff',.9)
    for k in range(4):
        p=p38(k,max(0,u));cy=Y038-(Y038-YF38)*p
        sw=14*math.sin(t*2.2+k*1.3)
        balao(x,X38[k]+sw,cy,C38[k],.9)
        if u<0:
            box(x,X38[k]-100,1440,200,70,35,C38[k]);txt(x,N38[k],X38[k],1475,36,'#ffffff',maxw=176)
    if u>3.6:  # amarelo preso na nuvem
        cx=X38[2]+10*math.sin(t*1.5);cy=Y038-(Y038-YF38)*.73-95
        for dx,r in((-80,60),(-20,80),(55,66),(110,48)): x.arc(cx+dx,cy+20,r,0,7);fill(x,'#ffffff',.97)
    if u>5.0 and u<7.5:  # vento
        for q in range(3):
            yy=900+q*60;xx=-200+((u-5)*900+q*150)%1400;x.move_to(xx,yy);x.curve_to(xx+80,yy-20,xx+160,yy+20,xx+240,yy);x.set_line_width(6);x.set_line_cap(1);x.set_source_rgba(1,1,1,.5);x.stroke()
    if 0<=t<S38:
        n=3-int(t/(S38/3));x.arc(540,880,90,0,7);fill(x,'#E0202F');txt(x,str(max(1,n)),540,880,120)
    if t>TW38+.9: cta(x,t-TW38-.9,'Qual você escolheu?','Comenta e manda pra alguém jogar',y=1450)
    handle(x,1680)
def dc38(x):
    for cx,cy,s in((180,700,1),(860,560,1.3),(520,1150,.8),(150,1300,.9)):
        for dx,r in((-60,44),(0,64),(62,46)): x.arc(cx+dx*s,cy,r*s,0,7);fill(x,'#ffffff',.35)
    x.rectangle(0,1540,W,H-1540);fill(x,'#4ade80');x.rectangle(0,1540,W,20);fill(x,'#22c55e')
R['c038_corrida_baloes']=dict(bg=lambda:grad('#38bdf8','#e0f2fe',dc38),draw=d38,dur=TW38+3.4,ts=[.5,S38+1.5,S38+4.5,S38+7,TW38+2.2],
 au=dict(bpm=144,root=262,sfx=[(0,'beep'),(S38/3,'beep'),(2*S38/3,'beep'),(S38,'ding'),(S38+3.6,'thud'),(S38+5,'whoosh'),(TW38,'cheer'),(TW38+.9,'pop')]))
P['c038_corrida_baloes']=dict(fila='curiosidades',num=38,desafio='corrida',resposta=N38[WIN38],
 legenda="Escolha 1 balão ANTES de soltar e não mude 🎈 Comenta qual você escolheu e manda pra alguém jogar também.",
 tags='#desafio #corrida #quemganha #diversao #jogos')

# =============================================================== C039 verdade ou mentira
V39=[('octopus','O polvo tem','3 corações',True,'Dois deles cuidam das brânquias'),
     ('octopus','O sangue do','polvo é vermelho',False,'É azul!'),
     ('speaker-high-volume','O som anda mais rápido','na água do que no ar',True,'Água: 1.500 m/s. Ar: 340 m/s')]
IT39=3.9;RV39=2.3
def d39(x,t):
    k=min(2,int(t/IT39));u=t-k*IT39
    txt(x,'Verdade ou mentira?',540,300,104,'#ffffff',ol='#134e4a',ow=22)
    txt(x,f'{k+1}/3',540,410,60,'#99f6e4')
    em,l1,l2,ok,ex=V39[k];sp=pop(u/.3)
    box(x,90,500,900,930,70,'#000000',.25);box(x,90,486,900,930,70,'#ffffff')
    emo(x,em,540,690,250*sp,rot=.08*math.sin(t*4))
    txt(x,l1,540,900,74,'#134e4a',maxw=820,scale=sp);txt(x,l2,540,990,74,'#134e4a',maxw=820,scale=sp)
    for j,(lab,c) in enumerate((('VERDADE','#16a34a'),('MENTIRA','#dc2626'))):
        bx=310+j*460;s=1+.05*math.sin(t*8+j*3)
        if u>RV39:
            e=u-RV39;certo=(j==0)==ok;s=1+.25*pop(e/.3) if certo else 1-.15*cl(e/.3)
            a=1 if certo else .25
        else: a=1
        x.save();x.translate(bx,1150);x.scale(s,s);box(x,-195,-62,390,124,62,c,a);txt(x,lab,0,0,58,'#ffffff',a=a);x.restore()
    if u<RV39: box(x,190,1270,700,22,11,'#134e4a',.2);box(x,190,1270,max(22,700*(1-u/RV39)),22,11,'#0d9488')
    else: txt(x,ex,540,1300,52,'#134e4a',maxw=820,black=False,scale=pop((u-RV39)/.3))
    if t>3*IT39-.5: cta(x,t-3*IT39+.5,'Acertou as 3?','Salve e mande pra alguém testar',y=1560,bg='#FFD23F')
    else: handle(x,1600)
R['c039_verdade_mentira']=dict(bg=lambda:grad('#14b8a6','#0f766e'),draw=d39,dur=3*IT39+1.7,ts=[.5,1.8,IT39+2.8,2*IT39+1.2,3*IT39+1.2],
 au=dict(bpm=120,root=247,sfx=[(i*IT39,'whoosh') for i in range(3)]+[(i*IT39+RV39,'ding' if V39[i][3] else 'down') for i in range(3)]+[(3*IT39-.5,'pop')]))
P['c039_verdade_mentira']=dict(fila='curiosidades',num=39,desafio='verdade_mentira',resposta='Verdade, mentira (o sangue é azul) e verdade',
 legenda="Quantas você acertou? 🐙 Comenta seu placar e salve pra testar alguém depois.\n\nFontes: Smithsonian Magazine (https://www.smithsonianmag.com/science-nature/ten-wild-facts-about-octopuses-they-have-three-hearts-big-brains-and-blue-blood-7625828/) e NOAA (https://oceanservice.noaa.gov/facts/sound.html)",
 tags='#verdadeoumentira #curiosidades #vocesabia #ciencia #polvo')

# =============================================================== C040 diga a direcao da seta
DIR40={'DIREITA':0,'BAIXO':90,'ESQUERDA':180,'CIMA':270}
WS40=[('ESQUERDA','DIREITA'),('CIMA','BAIXO'),('DIREITA','CIMA'),('BAIXO','ESQUERDA'),('ESQUERDA','CIMA'),('DIREITA','BAIXO'),('CIMA','ESQUERDA'),('BAIXO','DIREITA'),('ESQUERDA','BAIXO'),('CIMA','DIREITA')]  # (palavra, direcao)
wd40=[1.9,1.2,1.05,.95,.86,.78,.72,.66,.62,.6];ws40=[0]
for d in wd40: ws40.append(ws40[-1]+d)
E40=ws40[-1]
def seta(x,cx,cy,ang,c):
    x.save();x.translate(cx,cy);x.rotate(math.radians(ang))
    x.move_to(-250,-80);x.line_to(60,-80);x.line_to(60,-170);x.line_to(270,0);x.line_to(60,170);x.line_to(60,80);x.line_to(-250,80);x.close_path()
    x.set_source_rgba(0,0,0,.25);x.save();x.translate(0,0);x.restore();fill(x,c);x.restore()
def d40(x,t):
    txt(x,'Diga a DIREÇÃO,',540,300,112);txt(x,'não a palavra!',540,425,104,'#0f172a')
    if t<E40:
        k=max(i for i in range(10) if t>=ws40[i]);w,d=WS40[k];u=t-ws40[k]
        s=1 if k==0 else .85+.15*pop(u/.16)
        x.save();x.translate(540,900);x.scale(s,s);x.translate(-540,-900)
        x.save();x.translate(540,900);x.scale(1.3,1.3);x.translate(-540,-900);seta(x,540,900,DIR40[d],'#ffffff');x.restore()
        box(x,330,845,420,110,55,'#0f172a');txt(x,w,540,900,74,'#FFD23F',maxw=380);x.restore()
        for i in range(10): x.arc(540+(i-4.5)*76,1325,20 if i!=k else 28,0,7);fill(x,'#0f172a' if i<=k else '#ffffff',1 if i<=k else .35)
        txt(x,'EM VOZ ALTA' if k<2 else ('mais rápido…' if k<7 else 'NÃO PARA!'),540,1440,62,'#ffffff')
    else:
        e=t-E40;emo(x,'face-with-spiral-eyes',540,880,400*pop(e/.35),rot=.08*math.sin(e*9))
        cta(x,e-.35,'Errou em qual?','Desafie alguém a chegar na 10',y=1330,bg='#0f172a',fg='#ffffff')
    handle(x,1620)
def dc40(x):
    for i in range(-10,20): x.move_to(i*120,0);x.line_to(i*120+900,H);x.set_line_width(40);x.set_source_rgba(1,1,1,.06);x.stroke()
R['c040_direcao_seta']=dict(bg=lambda:grad('#fb923c','#f43f5e',dc40),draw=d40,dur=E40+2.8,ts=[.5,2.3,5,ws40[8]+.2,E40+1.8],
 au=dict(bpm=128,root=208,mus=.45,sfx=[(a,'beep') for a in ws40[1:-1]]+[(E40,'down'),(E40+.4,'pop')]))
P['c040_direcao_seta']=dict(fila='curiosidades',num=40,desafio='stroop',resposta=', '.join(d.capitalize() for _,d in WS40),
 legenda="Fale para onde a seta aponta, não o que está escrito ⬅️➡️ Em qual você travou? Comenta e desafie alguém a chegar na 10.",
 tags='#desafio #cerebro #testedeatencao #jogomental #quebracabeca')

# =============================================================== M041 quantos fogos dourados (31/12)
CF41={'ouro':'#FFD23F','rosa':'#FF4FA3','azul':'#38BDF8','verde':'#4ADE80','roxo':'#B07CFF'}
B41=[(.6,300,820,'rosa'),(1.1,760,760,'ouro'),(1.7,520,1000,'azul'),(2.3,250,700,'ouro'),(2.6,820,1050,'verde'),(3.2,540,720,'roxo'),
     (3.8,780,880,'ouro'),(4.2,280,1080,'rosa'),(4.7,560,860,'azul'),(5.2,320,760,'ouro'),(5.5,830,700,'roxo'),(6.1,600,1080,'verde'),
     (6.6,240,930,'azul'),(6.9,800,940,'ouro'),(7.5,520,700,'rosa'),(8.0,300,1000,'roxo'),(8.4,760,1070,'ouro'),(8.9,540,880,'verde')]
OURO41=sum(1 for b in B41 if b[3]=='ouro');E41=9.9
def d41(x,t):
    if t<E41: txt(x,'Quantos fogos',540,290,118,ol='#0b1026',ow=24);txt(x,'DOURADOS?',540,415,124,'#FFD23F',ol='#0b1026',ow=26)
    else: txt(x,'Quantos você contou?',540,330,96,'#FFD23F',ol='#0b1026',ow=22,scale=pop((t-E41)/.3))
    for i,(tl,bx,by,c) in enumerate(B41):
        col=CF41[c];u=t-tl
        if 0<u<.55:
            f=ease(u/.55);yy=1500+(by-1500)*f;x.arc(bx,yy,8,0,7);fill(x,col)
            x.move_to(bx,yy);x.line_to(bx,min(1500,yy+120));x.set_line_width(5);x.set_source_rgba(*hx(col),.45);x.stroke()
        e=u-.55
        if 0<e<1.5:
            rad=200*(1-(1-cl(e/.9))**3);a=1-cl((e-.5)/1.0);gy=70*e*e
            for q in range(26):
                an=q/26*6.283;px=bx+rad*math.cos(an);py=by+rad*math.sin(an)+gy
                x.move_to(bx+rad*.75*math.cos(an),by+rad*.75*math.sin(an)+gy*.8);x.line_to(px,py);x.set_line_width(7);x.set_line_cap(1);x.set_source_rgba(*hx(col),a);x.stroke()
                x.arc(px,py,7,0,7);fill(x,'#ffffff' if q%3==0 else col,a)
            if e<.15: x.arc(bx,by,60*(1-e/.15),0,7);fill(x,'#ffffff',.6)
    if t>E41:
        r=random.Random(77);e=t-E41
        for _ in range(60):
            cx=r.uniform(0,W)+30*math.sin(e*2+r.uniform(0,6));cy=r.uniform(-600,500)+e*r.uniform(250,450)+500
            x.arc(cx,cy,r.uniform(3,7),0,7);fill(x,'#ffffff',.5+.4*math.sin(e*6+r.uniform(0,6)))
    if t>E41+.6: cta(x,t-E41-.6,'Comenta o seu número!','A resposta sai amanhã nos comentários',y=1300)
    txt(x,'Feliz 2027!',540,1560,64,'#FFD23F',a=.9,scale=1+.04*math.sin(t*5));handle(x,1660)
def dc41(x):
    r=random.Random(9)
    for _ in range(120): x.arc(r.uniform(0,W),r.uniform(0,1400),r.uniform(1.2,3.5),0,7);fill(x,'#ffffff',r.uniform(.2,.7))
    xx=0
    while xx<W:
        w=r.uniform(70,150);h=r.uniform(120,330);x.rectangle(xx,1500-h,w,H);fill(x,'#0f1430')
        for wy in range(int(1500-h+20),1500,40):
            for wx in range(int(xx+12),int(xx+w-20),30):
                if r.random()<.35: x.rectangle(wx,wy,12,18);fill(x,'#FFD23F',.5)
        xx+=w+r.uniform(4,16)
    x.rectangle(0,1500,W,H-1500);fill(x,'#0a0d22')
R['m041_fogos_dourados']=dict(bg=lambda:grad('#05061a','#1b1f4d',dc41),draw=d41,dur=E41+3.0,ts=[.5,2.0,4.5,7.4,E41+2.2],
 au=dict(bpm=120,root=262,mus=.55,sfx=[(b[0],'whoosh',.6) for b in B41]+[(b[0]+.55,'thud',.7) for b in B41]+[(E41+.6,'pop')]))
P['m041_fogos_dourados']=dict(fila='media',num=41,desafio='contagem',resposta=f'{OURO41} fogos dourados',
 solucao=f'foram {OURO41} fogos dourados! 🎆',
 legenda="Conte só os fogos DOURADOS 🎆 Comenta o seu número e manda pra quem vai contar junto na virada. A solução sai amanhã nos comentários.",
 tags='#anonovo #reveillon #desafio #testedeatencao #quebracabeca')

# =============================================================== M042 siga a perola
X42=[220,540,860];BY42=1150
sw42=[(0,1),(1,2),(0,2),(0,1),(1,2),(0,2),(1,2),(0,1),(0,2),(1,2),(0,1),(0,2),(1,2),(0,1)]
ds42=[.6,.55,.5,.46,.42,.38,.36,.34,.32,.3,.3,.28,.28,.3]
T042=1.9;st42=[];tt=T042
for i,(a,d) in enumerate(zip(sw42,ds42)):
    st42.append((tt,d,a));tt+=d+(.35 if i==6 else .04)
T142=tt
perm=[0,1,2];sq42=[]
for (t0,d,(a,b)) in st42: sq42.append((t0,d,a,b,perm[a],perm[b]));perm[a],perm[b]=perm[b],perm[a]
RESP42=perm.index(1)+1
def concha(x,cx,by,s=1,c='#F9A8D4'):
    x.save();x.translate(cx,by);x.scale(s,s)
    x.move_to(-150,-10)
    for i in range(9):
        a0=math.pi+i*math.pi/9;a1=a0+math.pi/9;am=(a0+a1)/2
        x.curve_to(160*math.cos(a0+.05),-10+170*math.sin(a0+.05)*1.05,185*math.cos(am),-10+190*math.sin(am),150*math.cos(a1),-10+150*math.sin(a1)*1.18)
    x.close_path();fill(x,c)
    for i in range(1,9):
        a=math.pi+i*math.pi/9;x.move_to(0,20);x.line_to(150*math.cos(a),-10+165*math.sin(a));x.set_line_width(7);x.set_source_rgba(1,1,1,.45);x.stroke()
    box(x,-50,-12,100,44,16,'#F472B6');x.restore()
def d42(x,t):
    p=[0,1,2];pos={}
    for t0,d,a,b,ha,hb in sq42:
        if t>=t0+d: p[a],p[b]=p[b],p[a]
    for i,h in enumerate(p): pos[h]=(X42[i],0,1)
    for t0,d,a,b,ha,hb in sq42:
        if t0<=t<t0+d:
            u=ease((t-t0)/d);sn=math.sin(math.pi*u)
            pos[ha]=(X42[a]+(X42[b]-X42[a])*u,-110*sn,1+.08*sn);pos[hb]=(X42[b]+(X42[a]-X42[b])*u,60*sn,1-.08*sn)
    if 3*.0<=t<T142 and abs(t-(st42[6][0]+st42[6][1]+.17))<.17:  # sacudida
        for h in pos: px,dy,s=pos[h];pos[h]=(px+10*math.sin(t*60),dy,s)
    lift=(1-ease((t-1.0)/.45))*200
    if t<1.5:
        x.arc(540,BY42-30,44,0,7);fill(x,'#ffffff');x.arc(526,BY42-44,13,0,7);fill(x,'#ffffff',.9)
        x.arc(540,BY42-30,44,0,7);x.set_line_width(4);x.set_source_rgba(.8,.85,.95,1);x.stroke()
    for h in sorted(pos,key=lambda h:-pos[h][1]):
        px,dy,s=pos[h];up=lift if h==1 else 0
        x.save();x.translate(px,BY42+30+dy*.3);x.scale(1,.15);x.arc(0,0,150,0,7);fill(x,'#0c4a6e',.35);x.restore()
        concha(x,px,BY42+dy-up,s)
    e=t-T142-.1
    if e<0: txt(x,'Siga a pérola',540,300,124,ol='#083344',ow=26);txt(x,'e não pisque!',540,425,80,'#FDE68A',ol='#083344',ow=20)
    else:
        txt(x,'Onde está a pérola?',540,330,104,ol='#083344',ow=24,scale=pop(e/.3))
        for i in range(3):
            s=pop((e-.15-i*.13)/.3)
            if s>0: x.arc(X42[i],720,80*s,0,7);fill(x,'#FDE68A');txt(x,str(i+1),X42[i],720,100,'#083344',scale=s)
        cta(x,e-.7,'Comenta: 1, 2 ou 3?','A resposta sai amanhã nos comentários',y=1470)
    handle(x,1650)
def dc42(x):
    r=random.Random(12)
    for _ in range(45): x.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(5,16),0,7);x.set_line_width(3);x.set_source_rgba(1,1,1,.22);x.stroke()
    x.move_to(0,1280);x.curve_to(300,1230,700,1330,W,1260);x.line_to(W,H);x.line_to(0,H);x.close_path();fill(x,'#fcd9a0')
    for i in range(6):
        bx=80+i*190;x.move_to(bx,1300);x.curve_to(bx-40,1150,bx+40,1050,bx-10,900+r.uniform(0,80));x.set_line_width(18);x.set_line_cap(1);x.set_source_rgba(*hx('#15803d'),.45);x.stroke()
R['m042_siga_a_perola']=dict(bg=lambda:grad('#0e7490','#155e75',dc42),draw=d42,dur=T142+3.6,ts=[.5,1.2,3.4,T142-.8,T142+2.2],
 au=dict(bpm=134,root=247,sfx=[(1.45,'thud')]+[(a,'whoosh',.8) for a,_,_ in st42]+[(T142+.1,'ding'),(T142+.8,'pop')]))
P['m042_siga_a_perola']=dict(fila='media',num=42,desafio='siga',resposta=f'Concha {RESP42}',
 solucao=f'a pérola parou na concha {RESP42}! 🦪',
 legenda="Siga a pérola sem piscar 👀 Comenta 1, 2 ou 3 e manda pra quem diz que tem olho de águia. A solução sai amanhã nos comentários.",
 tags='#desafio #sigaobjeto #testedeatencao #quebracabeca #jogomental')

# =============================================================== M043 o que mudou
O43=['alarm-clock','potted-plant','blue-book','teddy-bear','red-apple','camera','sunflower','headphone','hourglass-done']
MUD43=('blue-book','orange-book');O43b=[MUD43[1] if n==MUD43[0] else n for n in O43]
A43,B43=4.4,5.6
def d43(x,t):
    if t<A43+.3: txt(x,'Memorize a estante!',540,300,104,'#3f1d0b');txt(x,'Uma coisa vai mudar',540,420,70,'#ffffff',ol='#3f1d0b',ow=14)
    else: txt(x,'O que mudou?',540,340,140,'#3f1d0b',scale=pop((t-B43+.2)/.3) if t>B43-.2 else 0)
    box(x,90,560,900,940,40,'#000000',.18);box(x,90,548,900,940,40,'#8B5A2B');box(x,120,578,840,880,24,'#F5E6C8')
    for r_ in range(3): box(x,110,850+r_*290,860,30,8,'#8B5A2B')
    L=O43 if t<A43+.4 else O43b
    for i,n in enumerate(L):
        cx=250+(i%3)*290;cy=740+(i//3)*290
        emo(x,n,cx,cy+4*math.sin(t*3+i),190,rot=.04*math.sin(t*4+i*1.3))
    k=ease((t-A43)/.35) if t<A43+.5 else 1-ease((t-B43)/.4)
    if k>0:
        x.save();rr(x,120,578,840,880,24);x.clip()
        for j in range(8):
            x.rectangle(120,578+j*110,840,110*k);fill(x,'#5b3a1a' if j%2 else '#6b4423')
        x.restore()
    if t<A43: bar(x,t,0,A43,1545,'#FFD23F','#3f1d0b')
    if t>B43+3.0: txt(x,'Comenta o que mudou!',540,1550,78,'#3f1d0b',scale=pop((t-B43-3)/.3))
    elif t>B43+.3:
        n=3-int((t-B43-.3)/.9);txt(x,str(max(1,n)),540,1550,96,'#3f1d0b',scale=1.25-.25*(((t-B43-.3)/.9)%1))
    handle(x,1660,'#3f1d0b')
R['m043_o_que_mudou']=dict(bg=lambda:grad('#fde68a','#f59e0b'),draw=d43,dur=B43+5.1,ts=[.5,2.5,A43+.2,B43+1.4,B43+4.2],
 au=dict(bpm=112,root=233,sfx=[(i*.9+.4,'tick') for i in range(5)]+[(A43,'whoosh',1.2),(B43,'whoosh',1.2)]+[(B43+.3+i*.9,'beep') for i in range(3)]+[(B43+3,'ding')]))
P['m043_o_que_mudou']=dict(fila='media',num=43,desafio='memoria',resposta='O livro azul virou laranja',
 solucao='o livro azul virou laranja! 📙',
 legenda="Você tem 4 segundos pra memorizar a estante 👀 O que mudou? Comenta e manda pra quem jura que tem memória boa. A solução sai amanhã nos comentários.",
 tags='#desafio #memoria #testedememoria #enigma #quebracabeca')

# =============================================================== M044 de quem e a pipa amarela
KX44=[230,540,850];KC44=[('#FACC15','amarela'),('#EF4444','vermelha'),('#3B82F6','azul')]
PX44=[260,540,820];PE44=['girl','boy','child']
MAP44={0:2,1:0,2:1}   # pipa -> crianca (indice)
CP44={0:[(700,1180),(-80,980)],1:[(980,1180),(120,950)],2:[(150,1210),(1060,960)]}  # pontos de controle (de baixo para cima)
ALVO44=0;RESP44=MAP44[ALVO44]+1
def bez(p0,p1,p2,p3,n=60):
    return [((1-s)**3*p0[0]+3*(1-s)**2*s*p1[0]+3*(1-s)*s*s*p2[0]+s**3*p3[0],(1-s)**3*p0[1]+3*(1-s)**2*s*p1[1]+3*(1-s)*s*s*p2[1]+s**3*p3[1]) for s in np.linspace(0,1,n)]
def kite44(k,t): return (KX44[k]+22*math.sin(t*1.6+k*2),700+16*math.sin(t*2.3+k))
def pipa(x,cx,cy,c,rot):
    x.save();x.translate(cx,cy);x.rotate(rot)
    x.move_to(0,-110);x.line_to(80,0);x.line_to(0,110);x.line_to(-80,0);x.close_path();fill(x,c)
    x.move_to(0,-110);x.line_to(0,110);x.move_to(-80,0);x.line_to(80,0);x.set_line_width(4);x.set_source_rgba(1,1,1,.6);x.stroke()
    for i in range(3): x.move_to(0,110+i*30);x.curve_to(-20,120+i*30,20,130+i*30,0,140+i*30)
    x.set_line_width(5);x.set_source_rgba(*hx(c),.9);x.stroke();x.restore()
T44=7.6
def d44(x,t):
    if t<T44: txt(x,'De quem é a',540,300,112,ol='#0c4a6e',ow=24);txt(x,'pipa AMARELA?',540,420,112,'#FACC15',ol='#0c4a6e',ow=24)
    else: txt(x,'Comenta: 1, 2 ou 3?',540,330,104,'#FACC15',ol='#0c4a6e',ow=24,scale=pop((t-T44)/.3));txt(x,'A resposta sai amanhã nos comentários',540,440,46,black=False,a=cl((t-T44)/.4),maxw=960)
    for k in range(3):
        kx,ky=kite44(k,t);j=MAP44[k];hx_,hy_=PX44[j]+40,1300
        c1,c2=CP44[k];c1=(c1[0]+12*math.sin(t*1.2+k),c1[1]);c2=(c2[0]+16*math.sin(t*1.5+k),c2[1])
        pts=bez((hx_,hy_),c1,c2,(kx,ky+20))
        x.move_to(*pts[0])
        for q in pts[1:]: x.line_to(*q)
        x.set_line_width(6);x.set_line_cap(1);x.set_source_rgba(1,1,1,.95);x.stroke()
    for k in range(3):
        kx,ky=kite44(k,t);pipa(x,kx,ky,KC44[k][0],.12*math.sin(t*1.6+k*2))
    for j in range(3):
        emo(x,PE44[j],PX44[j],1380+6*math.sin(t*3+j),190)
        x.arc(PX44[j],1520,40,0,7);fill(x,'#ffffff');txt(x,str(j+1),PX44[j],1520,54,'#0c4a6e')
    if t<T44: bar(x,t,.6,T44,1585,'#FACC15')
    handle(x,1665)
def dc44(x):
    for cx,cy,s in((200,560,1),(860,520,1.2),(540,1000,.7)):
        for dx,r in((-60,44),(0,64),(62,46)): x.arc(cx+dx*s,cy,r*s,0,7);fill(x,'#ffffff',.55)
    x.move_to(0,1360);x.curve_to(300,1300,700,1400,W,1330);x.line_to(W,H);x.line_to(0,H);x.close_path();fill(x,'#65a30d')
R['m044_pipa_amarela']=dict(bg=lambda:grad('#7dd3fc','#e0f2fe',dc44),draw=d44,dur=T44+3.0,ts=[.5,2.5,5,7,T44+2],
 au=dict(bpm=118,root=262,sfx=[(1+i,'tick') for i in range(6)]+[(T44,'ding'),(T44+.4,'pop')]))
P['m044_pipa_amarela']=dict(fila='media',num=44,desafio='emaranhado',resposta=f'Criança {RESP44}',
 solucao=f'a pipa amarela é da criança {RESP44}! 🪁',
 legenda="Siga a linha com os olhos 🪁 De quem é a pipa amarela? Comenta 1, 2 ou 3 e manda pra alguém tentar. A solução sai amanhã nos comentários.",
 tags='#desafio #testedeatencao #enigma #quebracabeca #jogomental')

# =============================================================== M045 corrida no mar
N45=['speedboat','ferry','canoe','sailboat'];NM45=['Lancha','Balsa','Canoa','Veleiro'];CB45=['#F87171','#FBBF24','#34D399','#A78BFA']
kf45={0:([0,.5,1.5,2.5,3.2,3.6,9],[0,.12,.42,.62,.66,.665,.665]),
      1:([0,9],[0,.62]),
      2:([0,2,4,6,7.2,8.1,9],[0,.2,.42,.66,.82,.94,1.02]),
      3:([0,2,4.4,5.0,6.2,7.2,7.75,9],[0,.04,.08,.12,.42,.78,1.0,1.12])}
tb45=np.arange(0,9.5,1/60);PP45={}
for k,(a,b) in kf45.items():
    z=np.interp(tb45,a,b);g=np.exp(-np.linspace(-2.5,2.5,19)**2/2);g/=g.sum();PP45[k]=np.convolve(np.pad(z,9,'edge'),g,'valid')
def p45(k,u): return float(np.interp(u,tb45,PP45[k]))
def fin45(k):
    i=np.argmax(PP45[k]>=1.0);return tb45[i] if PP45[k][i]>=1.0 else 99
WIN45=min(range(4),key=fin45);S45=2.3;TW45=S45+fin45(WIN45)
XA45,XB45=150,870
def d45(x,t):
    u=t-S45
    if u<0: txt(x,'Quem vence a',540,300,116,ol='#1e3a8a',ow=24);txt(x,'corrida no mar?',540,420,104,'#FDE047',ol='#1e3a8a',ow=22)
    elif t<TW45: txt(x,'Quem vence?',540,380,124,ol='#1e3a8a',ow=26)
    else: txt(x,f'O {NM45[WIN45].upper()}!',540,380,140,'#FDE047',ol='#1e3a8a',ow=28,scale=pop((t-TW45)/.3))
    for i in range(4):
        y=700+i*200;p=p45(i,max(0,u));px=XA45+(XB45-XA45)*p
        for q in range(9):
            wx=(q*130+t*60*(1+i*.2))%1200-60;x.move_to(wx,y+60);x.curve_to(wx+20,y+48,wx+40,y+48,wx+60,y+60);x.set_line_width(5);x.set_source_rgba(1,1,1,.35);x.stroke()
        bob=6*math.sin(t*5+i)
        if u>0 and abs(p45(i,u+.03)-p45(i,u-.03))>.001:
            for q in range(4): x.arc(px-90-q*30,y+40+4*math.sin(t*30+q),14-q*3,0,7);fill(x,'#ffffff',.7-.15*q)
        emo(x,N45[i],px,y+bob,160,flip=True,rot=.04*math.sin(t*4+i))
        if i==0 and u>3.6:
            emo(x,'fuel-pump',px+30,y-110-6*math.sin(t*5),70);txt(x,'?',px+95,y-120,70,'#ffffff')
        if i==3 and 4.4<u<7.9:
            for q in range(4):
                yy=y-60+q*35;xx=px-260-((u*700+q*90)%220);x.move_to(xx,yy);x.curve_to(xx+60,yy-14,xx+120,yy+14,xx+180,yy);x.set_line_width(6);x.set_line_cap(1);x.set_source_rgba(1,1,1,.8);x.stroke()
        if u<0: box(x,320,y-42,360,84,42,CB45[i],.96);txt(x,NM45[i],500,y,48,'#1e293b')
    if 0<=t<S45:
        r=S45-t;n=math.ceil(r/.6)
        if n<=3: x.arc(860,1520,100,0,7);fill(x,'#E0202F');txt(x,str(n),860,1520,130)
    if S45<=t<S45+.6: txt(x,'JÁ!',540,1000,260,'#FDE047',ol='#1e3a8a',ow=40,scale=pop((t-S45)/.2))
    if t>TW45+.7: cta(x,t-TW45-.7,'Quem você escolheu?','Comenta e manda pra alguém jogar',y=1525)
    handle(x,1660)
def dc45(x):
    for i in range(4):
        y=700+i*200;box(x,-40,y-95,W+80,190,0,'#1d4ed8' if i%2 else '#2563eb')
        for q in range(30): x.arc(18+q*37,y-95,8,0,7);fill(x,'#ef4444' if q%2 else '#ffffff')
    x.rectangle(900,600,14,800);fill(x,'#ffffff')
    for r in range(16): x.rectangle(914,600+r*50,34,25+(r%2)*25);fill(x,'#111111' if r%2 else '#ffffff')
R['m045_corrida_mar']=dict(bg=lambda:grad('#0284c7','#0c4a6e',dc45),draw=d45,dur=TW45+3.2,ts=[.5,S45+1.6,S45+4.2,S45+6.7,TW45+2],
 au=dict(bpm=150,root=247,sfx=[(.5,'beep'),(1.1,'beep'),(1.7,'beep'),(S45,'ding'),(S45+3.5,'down'),(S45+4.4,'whoosh',1.2),(S45+6,'whoosh',1.2),(TW45,'cheer'),(TW45+.7,'pop')]))
P['m045_corrida_mar']=dict(fila='media',num=45,desafio='corrida',resposta=NM45[WIN45],
 legenda="Escolha 1 barco antes da largada e não mude ⛵ Comenta quem você escolheu e manda pra alguém jogar também.",
 tags='#desafio #corrida #quemganha #diversao #jogos')

# =============================================================== M046 tire um print: seu superpoder
C46=[('wing','Voar'),('ghost','Ficar','invisível'),('crystal-ball','Ler','pensamentos'),('stopwatch','Parar','o tempo'),('high-voltage','Super','velocidade'),
     ('flexed-biceps','Super força'),('dog-face','Falar com','os animais'),('cyclone','Teletransporte'),('brain','Lembrar','de tudo'),('water-wave','Respirar','debaixo d’água'),
     ('cook','Cozinhar','qualquer prato'),('sleeping-face','Nunca sentir','sono'),('rainbow','Mudar','o tempo lá fora'),('magic-wand','Arrumar a casa','num estalo')]
r46=random.Random(46);SQ46=[]
while len(SQ46)<90:
    b=C46[:];r46.shuffle(b)
    if SQ46 and b[0]==SQ46[-1]: b.append(b.pop(0))
    SQ46+=b
def d46(x,t):
    txt(x,'Tire um PRINT!',540,300,132,'#ffffff',ol='#111111',ow=28,scale=1+.025*math.sin(t*7.5));txt(x,'Seu superpoder vai ser:',540,430,74,'#111111')
    x.save();x.translate(540,960);x.rotate(.025*math.sin(t*3));x.translate(-540,-960)
    box(x,124,594,860,760,50,'#111111');box(x,110,580,860,760,50,'#ffffff');rr(x,110,580,860,760,50);x.set_line_width(10);x.set_source_rgb(0,0,0);x.stroke()
    e,*l=SQ46[int(round(t*30))//4]
    emo(x,e,540,810,320)
    if len(l)==1: txt(x,l[0],540,1150,112,'#dc2626',maxw=760)
    else: txt(x,l[0],540,1095,100,'#dc2626',maxw=760);txt(x,l[1],540,1215,100,'#dc2626',maxw=760)
    x.restore()
    txt(x,'Qual saiu? Comenta!',540,1450,74,'#111111');txt(x,'e mande pra alguém tirar o dele',540,1535,46,'#111111',black=False);handle(x,1650,'#111111')
def dc46(x):
    for yy in range(0,H,36):
        for xx in range(0,W,36): x.arc(xx+(18 if (yy//36)%2 else 0),yy,7,0,7);fill(x,'#ffffff',.25)
    for i in range(16):
        a=i/16*6.283;x.move_to(540,960);x.line_to(540+1600*math.cos(a),960+1600*math.sin(a));x.line_to(540+1600*math.cos(a+.15),960+1600*math.sin(a+.15));x.close_path();fill(x,'#ffffff',.12)
R['m046_print_superpoder']=dict(bg=lambda:grad('#FDE047','#F97316',dc46),draw=d46,dur=8,ts=[.5,1.2,2.6,4.1],
 au=dict(bpm=120,root=262,mus=.7,sfx=[(i*.5,'tick',.6) for i in range(16)]))
P['m046_print_superpoder']=dict(fila='media',num=46,desafio='print',resposta='Sem resposta certa',
 legenda="Tire um print: qual superpoder saiu pra você? ⚡ Comenta e manda pra alguém tirar o dele também.",
 tags='#tireumprint #superpoder #brincadeira #diversao #desafio')

# =============================================================== M047 ilusao: quem anda mais rapido
PX0,PX1,PY0,PY1=90,990,620,1330;SW47=40;BW47=160
V47=170.0;XL47,XR47=PX0+30,PX1-30-BW47
def bx47(t):
    span=XR47-XL47;d=(V47*t)%(2*span);return XL47+(d if d<span else 2*span-d)
S1_,S2_,S3_=5.0,9.0,9.9
def d47(x,t):
    st=1-ease((t-S1_)/.6)+ease((t-S2_)/.5)
    st=cl(st)
    if t<S1_+.3: txt(x,'Quem anda',540,290,120);txt(x,'mais rápido?',540,415,120,'#FDE047')
    elif t<S2_: txt(x,'Sem as listras…',540,290,96,a=cl((t-S1_-.3)/.3));txt(x,'andam JUNTOS!',540,415,112,'#FDE047',scale=pop((t-S1_-1.2)/.3))
    else: txt(x,'A mesma velocidade!',540,290,100,'#FDE047');txt(x,'São as listras que enganam',540,415,60,black=False)
    box(x,PX0,PY0,PX1-PX0,PY1-PY0,30,'#7f7f7f')
    if st>0:
        x.save();rr(x,PX0,PY0,PX1-PX0,PY1-PY0,30);x.clip()
        for i in range(int((PX1-PX0)/SW47)+1):
            x.rectangle(PX0+i*SW47,PY0,SW47,PY1-PY0);fill(x,'#000000' if i%2 else '#ffffff',st)
        x.restore()
    bxp=bx47(t)
    if S1_+.6<t<S2_:
        for yy in range(PY0+20,PY1-20,40): x.rectangle(bxp+BW47/2-3,yy,6,20);fill(x,'#ff2d55',.9)
    box(x,bxp,830,BW47,80,6,'#FFE600');box(x,bxp,1050,BW47,80,6,'#0a1a6b')
    if t<S1_: txt(x,'Olhe para o meio, entre os dois',540,1430,50,black=False,a=.9)
    if t>S3_: cta(x,t-S3_,'Seu olho foi enganado!','Salve e mande pra alguém testar',y=1470)
    handle(x,1660)
R['m047_ilusao_passos']=dict(bg=lambda:grad('#334155','#0f172a'),draw=d47,dur=S3_+2.9,ts=[.5,2.6,S1_+1.6,S2_+.6,S3_+1.5],
 au=dict(bpm=96,root=220,mus=.5,sfx=[(S1_,'whoosh'),(S1_+1.2,'ding'),(S2_,'whoosh'),(S3_,'pop')]))
P['m047_ilusao_passos']=dict(fila='media',num=47,desafio='ilusao',resposta='Os dois andam na mesma velocidade, sempre juntos',
 legenda="Parece que eles andam aos trancos, um de cada vez 👣 Mas olha sem as listras! Salve e mande pra quem não vai acreditar.",
 tags='#ilusaodeotica #cerebro #desafio #curiosidades #ciencia')

def grava_posts(aqui):
    raiz=os.path.join(aqui,'..')
    for k,m in P.items():
        pasta=os.path.join(raiz,'docs',m['fila'],f"{m['num']:03d}");os.makedirs(pasta,exist_ok=True)
        shutil.copy(os.path.join('out',k+'.mp4'),os.path.join(pasta,'reel.mp4'))
        post=dict(num=m['num'],tipo='reel',desafio=m['desafio'],arquivos=['reel.mp4'],resposta=m['resposta'],
                  legenda=f"{m['legenda']}\n\n{SIGA}\n\n{m['tags']}")
        if m['fila']=='curiosidades': post['serie']='curiosidades'
        if m.get('solucao'): post['solucao']=m['solucao']
        json.dump(post,open(os.path.join(pasta,'post.json'),'w'),ensure_ascii=False,indent=2);print(pasta,post['resposta'],post.get('solucao',''))
if __name__=='__main__':
    m=sys.argv[1]
    print('fisica tempos',[round(TT34[k][-1],1) for k in range(3)],'ordem',[NM34[k] for k in ORD34],'| perola',RESP42,'| pipa',RESP44,'| ouro',OURO41,'| balao',N38[WIN38],'| mar',NM45[WIN45])
    if m=='p': grava_posts(os.path.dirname(os.path.abspath(__file__)));sys.exit()
    for k,v in R.items():
        if len(sys.argv)>2 and not any(a in k for a in sys.argv[2:]): continue
        bg=v['bg']()
        if m=='s': stills(k,bg,v['draw'],v['ts'])
        else: render(k,bg,v['draw'],v['dur'],**v['au']);print(k,round(v['dur'],2),flush=True)
