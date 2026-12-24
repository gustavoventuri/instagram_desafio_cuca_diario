"""Reels #034 a #040 (dez/2026): exemplos do estilo novo.
Uso: python exemplos.py s [num ...]  -> quadros de conferencia em out/
     python exemplos.py r [num ...]  -> videos em out/
"""
from motor import *
import random
R={}
# 1 ------------------------------------------------ siga o presente
def snow(x):
    r=random.Random(3)
    for _ in range(90): x.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(3,9),0,7);fill(x,'#ffffff',r.uniform(.12,.4))
    x.move_to(0,1130);x.curve_to(300,1060,700,1190,W,1090);x.line_to(W,H);x.line_to(0,H);x.close_path();fill(x,'#eaf4ff')
def gorro(x,cx,by,s=1,tilt=0):
    x.save();x.translate(cx,by);x.rotate(tilt);x.scale(s,s)
    x.move_to(-125,-50);x.curve_to(-110,-230,-40,-330,40,-335);x.curve_to(110,-330,150,-260,140,-190);x.curve_to(110,-230,90,-235,80,-220);x.curve_to(110,-160,120,-100,125,-50);x.close_path();fill(x,'#E0202F')
    x.move_to(-60,-70);x.curve_to(-50,-200,0,-290,50,-300);x.set_line_width(16);x.set_line_cap(1);x.set_source_rgba(1,1,1,.18);x.stroke()
    box(x,-148,-80,296,86,43,'#ffffff');box(x,-148,-30,296,36,18,'#cfdcf0',.6)
    x.arc(142,-180,38,0,7);fill(x,'#ffffff');x.arc(150,-170,26,0,7);fill(x,'#dbe5f5',.6);x.restore()
X3=[200,540,880]
sw=[(1,2),(0,1),(0,2),(1,2),(0,1),(0,2),(0,1),(1,2),(0,2),(0,1),(1,2),(0,2),(1,2)]
ds=[.62,.56,.5,.46,.42,.38,.35,.32,.3,.3,.28,.28,.3]
T0=1.75;st=[];tt=T0
for a,d in zip(sw,ds): st.append((tt,d,a));tt+=d+.03
T1=tt
perm=[0,1,2] # hat id em cada posicao
seq=[]
for (t0,d,(a,b)) in st: seq.append((t0,d,a,b,perm[a],perm[b]));perm[a],perm[b]=perm[b],perm[a]
RESP1=perm.index(1)+1
def d1(x,t):
    BY=1230
    pos={}
    p=[0,1,2]
    for t0,d,a,b,ha,hb in seq:
        if t>=t0+d: p[a],p[b]=p[b],p[a]
    for i,h in enumerate(p): pos[h]=(X3[i],0,1)
    for t0,d,a,b,ha,hb in seq:
        if t0<=t<t0+d:
            u=ease((t-t0)/d);sn=math.sin(math.pi*u)
            pos[ha]=(X3[a]+(X3[b]-X3[a])*u,95*sn,1+.10*sn);pos[hb]=(X3[b]+(X3[a]-X3[b])*u,-95*sn,1-.10*sn)
    lift=(1-ease((t-1.0)/.4))*230+ (10*math.sin(t*6) if t<1 else 0)
    if t<1.5:
        x.save();x.translate(540,BY-5);x.scale(1,.18);x.arc(0,0,130,0,7);fill(x,'#7b93b8',.4);x.restore()
        emo(x,'wrapped-gift',540,BY-90,170*(1+.05*math.sin(t*12)))
    for h in sorted(pos,key=lambda h:pos[h][1]):
        px,dy,s=pos[h]
        up=lift if h==1 else (0 if t>1.4 else 0)
        if up<40:
            x.save();x.translate(px,BY+dy);x.scale(1,.16);x.arc(0,0,155,0,7);fill(x,'#7b93b8',.35);x.restore()
        gorro(x,px,BY+dy-up,s,0 if h!=1 else -.10*up/230)
    e=t-T1-.1
    if e<0: txt(x,'Siga o presente',540,360,118,ol='#0b2a5b',ow=26);txt(x,'e não pisque!',540,490,76,'#FFD23F',ol='#0b2a5b',ow=20)
    else:
        txt(x,'Onde ele está?',540,360,122,ol='#0b2a5b',ow=26,scale=pop(e/.3))
        for i in range(3):
            s=pop((e-.15-i*.13)/.3)
            if s>0: x.arc(X3[i],700,82*s,0,7);fill(x,'#FFD23F');txt(x,str(i+1),X3[i],700,100,'#0b2a5b',scale=s)
        cta(x,e-.7,'Comenta: 1, 2 ou 3?','Assista de novo se tiver dúvida',y=1455)
    handle(x,1620,'#0b2a5b')
D1=T1+3.4
R['034_siga_o_presente']=dict(bg=lambda:grad('#0f3b8c','#6db5ff',snow),draw=d1,dur=D1,ts=[.5,1.2,3.1,T1-1,T1+2],
 au=dict(bpm=132,root=262,sfx=[(1.35,'thud')]+[(a,'whoosh',.8) for a,_,_ in st]+[(T1+.1,'ding'),(T1+.8,'pop')]))
# 2 ------------------------------------------------ cor x palavra
CO={'AZUL':'#3BA7FF','VERMELHO':'#FF3B4E','VERDE':'#2BD96B','AMARELO':'#FFD91A','ROSA':'#FF7AC8','LARANJA':'#FF8A1F','BRANCO':'#ffffff'}
WS=[('AZUL','VERMELHO'),('VERDE','AMARELO'),('ROSA','AZUL'),('AMARELO','VERDE'),('VERMELHO','BRANCO'),('BRANCO','ROSA'),('VERDE','VERMELHO'),('LARANJA','AZUL'),('AZUL','AMARELO'),('AMARELO','ROSA'),('ROSA','VERDE'),('VERMELHO','LARANJA')]
wd=[1.75,1.15,1.05,.95,.88,.82,.76,.7,.66,.62,.58,.58];ws=[0]
for d in wd: ws.append(ws[-1]+d)
E2=ws[-1]
def d2(x,t):
    txt(x,'Fale a COR,',540,330,128);txt(x,'não a palavra!',540,470,104,'#FFD23F')
    if t<E2:
        k=max(i for i in range(12) if t>=ws[i]);w,c=WS[k];u=(t-ws[k])
        box(x,60,680,960,430,70,'#000000',.38)
        txt(x,w,540,895,230,CO[c],maxw=860,scale=(1 if k==0 else .8+.2*pop(u/.16)))
        f=1-u/wd[k];box(x,140,1160,800,26,13,'#ffffff',.18);box(x,140,1160,max(26,800*f),26,13,CO[c])
        for i in range(12): x.arc(540+(i-5.5)*68,1270,20 if i!=k else 28,0,7);fill(x,'#FFD23F' if i<=k else '#ffffff',1 if i<=k else .22)
        txt(x,'EM VOZ ALTA' if k<2 else ('mais rápido…' if k<8 else 'NÃO PARA!'),540,1400,62,a=.95)
    else:
        e=t-E2;emo(x,'exploding-head',540,880,430*pop(e/.35),rot=.06*math.sin(e*9))
        cta(x,e-.35,'Travou em qual número?','Desafie alguém a chegar no 12',y=1330)
    handle(x)
def dc2(x):
    for i in range(9):
        x.arc(540,895,200+i*150,0,7);x.set_line_width(60);x.set_source_rgba(1,1,1,.025);x.stroke()
R['035_fale_a_cor']=dict(bg=lambda:grad('#2a0a4a','#120424',dc2),draw=d2,dur=E2+2.8,ts=[.5,2.2,6,ws[9]+.3,E2+1.8],
 au=dict(bpm=128,root=196,mus=.45,sfx=[(a,'beep') for a in ws[1:-1]]+[(E2,'down'),(E2+.4,'pop')]))
# 3 ------------------------------------------------ corrida
N3=['rabbit','dog','turtle','snail'];NM=['Coelho','Cachorro','Tartaruga','Caracol'];CB=['#FF9EC7','#FFC24B','#6EDC8C','#9FB4FF']
S3=2.3
kf={0:([0,.6,1.6,2.6,3.2,8,9.5],[0,.10,.48,.74,.78,.78,.78]),
    1:([0,1,2,3.4,4.4,5.0,5.4,6.3,7.6,9.5],[0,.07,.20,.55,.83,.86,.80,.56,.56,.72]),
    2:([0,2,4,6,7,7.6,8.2,9.5],[0,.13,.33,.62,.78,.87,.945,.975]),
    3:([0,2,4,6,6.6,7.0,7.5,8.05,9.5],[0,.04,.09,.14,.155,.17,.52,1.0,1.10])}
tb=np.arange(0,9.5,1/60);g=np.exp(-np.linspace(-2.5,2.5,19)**2/2);g/=g.sum()
PP={}
for k,(a,b) in kf.items():
    z=np.interp(tb,a,b);PP[k]=np.convolve(np.pad(z,9,'edge'),g,'valid')
def pr(k,u): return float(np.interp(u,tb,PP[k]))
XA,XB=135,860
TW=S3+8.05
def d3(x,t):
    u=t-S3
    if u<0: txt(x,'Quem vai ganhar?',540,330,118,ol='#14532d',ow=26);txt(x,'Escolha 1 e não mude!',540,455,72,'#FFE14D',ol='#14532d',ow=18)
    elif t<TW: txt(x,'Quem vai ganhar?',540,380,118,ol='#14532d',ow=26)
    else: txt(x,'O CARACOL?!',540,380,140,'#FFE14D',ol='#14532d',ow=28,scale=pop((t-TW)/.3))
    for i in range(4):
        y=700+i*200
        p=pr(i,max(0,u));px=XA+(XB-XA)*p
        mv=u>0 and abs(pr(i,u+.03)-pr(i,u-.03))>.0012
        bob=abs(math.sin(t*(16 if i==0 else 14 if i==1 else 8)+i))*(26 if i<2 else 7) if mv else 0
        dirn=pr(i,u+.05)<pr(i,u-.05)-.002 if u>0 else False
        if u<0: bob=14*abs(math.sin(t*7+i*.8))
        if i==1 and u>4.75:  # osso
            bx=XA+(XB-XA)*.56
            if u<6.3: emo(x,'bone',bx,y+20,84,rot=.3)
        if i==3 and 6.5<u<8.6:
            for q in range(5):
                x.arc(px-110-q*34-10*math.sin(t*40+q),y+30+6*math.sin(t*50+q*2),30-q*4,0,7);fill(x,['#FFF3B0','#FFD23F','#FF9A1F','#FF5A2A','#999999'][q],.9-.13*q)
            emo(x,'rocket',px-62,y+28,120,rot=math.pi/4)
        x.save();x.translate(px,y+78);x.scale(1,.18);x.arc(0,0,70,0,7);fill(x,'#000000',.18);x.restore()
        sl=(i==0 and u>3.1)
        emo(x,N3[i],px,y-bob+(8 if sl else 0),165 if i<3 else 140,flip=not dirn,rot=(.0 if not mv else .05*math.sin(t*14+i)))
        if sl:
            emo(x,'zzz',px+85,y-65-10*math.sin(t*3),84)
        if i==1 and 6.3<u<7.7: emo(x,'red-heart',px+30,y-105-8*math.sin(t*6),56)
        if u<0:
            s=pop((t+.4-i*.08)/.3);box(x,300,y-42,400,84,42,CB[i],.96);txt(x,NM[i],500,y,48,'#14361f')
    if 0<=t<S3:
        r=S3-t
        n=math.ceil(r/.6)
        if n<=3: 
            f=(r/.6)%1;x.arc(860,1000,118,0,7);fill(x,'#E0202F');txt(x,str(n),860,1000,150,scale=.8+.25*f)
    if S3<=t<S3+.6: txt(x,'JÁ!',540,1000,260,'#FFE14D',ol='#14532d',ow=40,scale=pop((t-S3)/.2),a=1)
    if t>TW:
        e=t-TW;r=random.Random(5)
        for _ in range(70):
            cx=r.uniform(0,W);cy=r.uniform(-900,300)+e*r.uniform(500,900);x.save();x.translate(cx,cy);x.rotate(e*r.uniform(-6,6));x.rectangle(-13,-8,26,16);fill(x,r.choice(['#FFD23F','#FF4F81','#38BDF8','#ffffff','#9b6bff']));x.restore()
        cta(x,e-.7,'Quem você escolheu?','Mande pra alguém tentar também',y=1500)
    handle(x,1650)
def dc3(x):
    for i in range(12): x.rectangle(0,i*160,W,80);fill(x,'#ffffff',.045)
    for i in range(4):
        y=700+i*200;box(x,-40,y-92,W+80,184,0,'#C98B4E' if i%2 else '#D79A5B')
        x.set_line_width(5);x.set_source_rgba(1,1,1,.7);x.move_to(0,y-92);x.line_to(W,y-92);x.stroke()
    x.move_to(0,1392);x.line_to(W,1392);x.set_source_rgba(1,1,1,.7);x.stroke()
    q=23
    for r in range(int(800/q)+1):
        for c in range(3):
            hh=min(q,1392-(608+r*q))
            if hh>0: x.rectangle(925+c*q,608+r*q,q,hh);fill(x,'#111111' if (r+c)%2 else '#ffffff')
R['036_quem_vai_ganhar']=dict(bg=lambda:grad('#3FBF62','#1c7f3c',dc3),draw=d3,dur=TW+3.2,ts=[.5,4.6,7.2,9.6,TW+1.8],
 au=dict(bpm=150,root=262,sfx=[(.5,'beep'),(1.1,'beep'),(1.7,'beep'),(S3,'ding'),(S3+3.1,'down'),(S3+4.8,'pop'),(S3+6.4,'pop'),(S3+6.6,'rocket',1.3),(TW,'cheer'),(TW+.7,'pop')]))
# 4 ------------------------------------------------ o que sumiu
O4=['watermelon','bicycle','guitar','octopus','top-hat','key','cactus','pizza','soccer-ball']
MISS='key';OR=['pizza','octopus','bicycle','cactus','soccer-ball','watermelon','guitar','top-hat']
def grid(x,L,t,t0):
    for i,n in enumerate(L):
        cx=250+(i%3)*290;cy=790+(i//3)*265
        if len(L)==8 and i>=6: cx=395+(i-6)*290
        emo(x,n,cx,cy,205*pop((t-t0+.4-i*.03)/.3),rot=.05*math.sin(t*5+i))
A4,B4=4.6,5.7
def d4(x,t):
    if t<A4+.35: txt(x,'Memorize tudo!',540,330,122);txt(x,'Um deles vai sumir',540,455,72,'#0d3b3a')
    else: txt(x,'O que sumiu?',540,380,146,scale=pop((t-B4+.2)/.3) if t>B4-.2 else 0)
    box(x,70,620,940,850,60,'#000000',.14);box(x,70,608,940,850,60,'#FFF8E7')
    if t<A4+.4: grid(x,O4,t,0)
    else: grid(x,OR,t,0)
    # cortina
    k=ease((t-A4)/.4) if t<A4+.6 else 1-ease((t-B4)/.45)
    if k>0:
        x.save();rr(x,70,608,940,850,60);x.clip()
        for s in(-1,1):
            for j in range(6):
                wj=470*k/6;x0=70+j*wj if s<0 else 1010-(j+1)*wj
                x.rectangle(x0,600,wj+1,870);fill(x,'#D7263D' if j%2 else '#B81D33')
        x.restore()
    if t<A4: 
        f=1-t/A4;box(x,140,1510,800,34,17,'#0d3b3a',.35);box(x,140,1510,max(34,800*f),34,17,'#FFD23F')
    if t>B4+3.1: txt(x,'Comenta o que sumiu!',540,1545,80,'#FFE14D',scale=pop((t-B4-3.1)/.3))
    elif t>B4+.4:
        n=3-int((t-B4-.4)/.9);txt(x,str(max(1,n)),540,1540,96,scale=1.25-.25*(((t-B4-.4)/.9)%1))
    handle(x,1650)
R['037_o_que_sumiu']=dict(bg=lambda:grad('#16BDB0','#0b7f86'),draw=d4,dur=B4+5.3,ts=[.5,3,A4+.25,B4+1.5,B4+4.5],
 au=dict(bpm=112,root=233,sfx=[(i*.9+.5,'tick') for i in range(5)]+[(A4,'whoosh',1.2),(B4,'whoosh',1.2)]+[(B4+.4+i*.9,'beep') for i in range(3)]+[(B4+3.1,'ding')]))
# 5 ------------------------------------------------ ilusao
P5=2.6;RA=395;CY=930
CB5=['#FF4F81','#FF9A1F','#FFD23F','#2BD96B','#22d3ee','#3B82F6','#9b6bff','#f472d0']
D5=P5*5
def d5(x,t):
    x.arc(540,CY,RA+48,0,7);fill(x,'#ffffff',.07)
    A,B=3.6,7.1;C_=D5-.45
    one=ease((t-A)/.4)*(1-ease((t-B)/.4)); lin=ease((t-B)/.5)*(1-ease((t-C_)/.4))
    if t<A or t>C_: txt(x,'Isso está girando?',540,300,112);txt(x,'Olhe com calma…',540,415,64,'#FFD23F',black=False)
    elif t<B: txt(x,'Olhe SÓ a amarela',540,300,112,'#FFD23F',scale=pop((t-A)/.3))
    else: txt(x,'Nada gira aqui!',540,290,124,scale=pop((t-B)/.3));txt(x,'Cada bolinha só vai e volta em linha reta',540,410,48,'#FFD23F',maxw=960,black=False)
    for i in range(8):
        th=i*math.pi/8;p=RA*math.cos(2*math.pi*t/P5-th);cx=540+p*math.cos(th);cy=CY+p*math.sin(th)
        la=lin*.55+(one if i==2 else 0)
        if la>0:
            x.move_to(540-RA*math.cos(th),CY-RA*math.sin(th));x.line_to(540+RA*math.cos(th),CY+RA*math.sin(th));x.set_line_width(7);x.set_line_cap(1);x.set_source_rgba(*hx(CB5[i]),la);x.stroke()
    for i in range(8):
        th=i*math.pi/8;p=RA*math.cos(2*math.pi*t/P5-th);cx=540+p*math.cos(th);cy=CY+p*math.sin(th)
        a=1 if i==2 else 1-.82*one
        x.arc(cx,cy,42,0,7);fill(x,CB5[i],a);x.arc(cx-12,cy-14,11,0,7);fill(x,'#ffffff',.55*a)
    if t>B+1.3 and t<C_: cta(x,t-B-1.3,'Seu cérebro foi enganado','Mande pra quem não vai acreditar',y=1520)
    handle(x,1680)
R['038_isso_esta_girando']=dict(bg=lambda:grad('#0b1026','#1a1f4d'),draw=d5,dur=D5,ts=[.5,2.2,5,7.8,10.5],
 au=dict(bpm=60/P5*4,root=220,sfx=[(3.6,'pop'),(7.1,'ding'),(8.4,'pop')]))
# 6 ------------------------------------------------ onibus
PE=['man-walking-facing-right-medium-skin-tone','woman-walking-facing-right-light-skin-tone','person-walking-facing-right-dark-skin-tone','woman-walking-facing-right-medium-dark-skin-tone','man-walking-facing-right-light-skin-tone']
EV=[(1.3,3,0),(2.9,0,1),(3.9,2,0),(5.2,0,2),(6.3,3,1),(7.9,0,2),(8.9,1,0)]  # entra, sai
IN6=sum(e[1] for e in EV)-sum(e[2] for e in EV)
wk=[];q=0
for (t0,i,o) in EV:
    for j in range(i): wk.append((t0+j*.27,1,PE[q%5]));q+=1
    for j in range(o): wk.append((t0+j*.27+.1,-1,PE[(q+2)%5]));q+=1
E6=10.4
def bus(x,ox,oy):
    x.save();x.translate(ox,oy)
    x.save();x.translate(0,232);x.scale(1,.07);x.arc(0,0,390,0,7);fill(x,'#000000',.28);x.restore()
    box(x,-370,-230,740,420,60,'#FFB703');box(x,-370,90,740,46,0,'#F08C00')
    for wx in(-190,-60,70): box(x,wx,-175,112,130,20,'#23395d');box(x,wx+10,-165,30,110,12,'#ffffff',.10)
    box(x,-345,-175,120,345,18,'#5b3a00');box(x,-335,-165,100,330,12,'#2b1b00')   # porta entrada
    box(x,200,-175,152,345,18,'#5b3a00');box(x,212,-165,60,330,12,'#2b1b00')   # porta saida / frente
    box(x,284,-165,62,140,12,'#9bd8ff');emo(x,'cowboy-hat-face',316,-85,66)
    for wx in(-150,130):
        x.arc(wx,190,62,0,7);fill(x,'#1b1b1f');x.arc(wx,190,28,0,7);fill(x,'#c9ced6')
    x.arc(368,110,16,0,7);fill(x,'#fff3b0');txt(x,'QUEBRA-CUCA',-10,40,58,'#5b3a00',maxw=330);x.restore()
def d6(x,t):
    if t<E6: txt(x,'Quantos ficam',540,320,122,ol='#0c4a6e',ow=26);txt(x,'no ônibus?',540,455,122,'#FFE14D',ol='#0c4a6e',ow=26)
    else: txt(x,'Quantos ficaram?',540,380,122,'#FFE14D',ol='#0c4a6e',ow=26,scale=pop((t-E6)/.3))
    ox=540+(-900*(1-ease((t+.75)/1.35)) if t<.6 else 0)
    if t>E6-.15: ox+=2600*max(0,t-E6+.15)**2
    oy=1010+4*math.sin(t*18)
    if ox<1600: bus(x,ox,oy)
    for (t0,s,n) in wk:
        u=(t-t0)/.62
        if 0<u<1:
            if s>0: px=-90+(255+90)*u;cy=1135;a=1-ease((u-.8)/.2);
            else: px=782+(400)*u;cy=1135;a=ease(u/.12)
            emo(x,n,px,cy-20*abs(math.sin(u*9)),250,a=a)
    if t>E6+.8: cta(x,t-E6-.8,'Comenta sua conta!','E aí, o motorista entra na conta?',y=1010)
    handle(x,1600)
def dc6(x):
    for cx,cy,s in((200,640,1),(820,590,1.2),(560,700,.7)):
        for dx,r in((-60,44),(0,64),(62,46)): x.arc(cx+dx*s,cy,r*s,0,7);fill(x,'#ffffff',.75)
    x.rectangle(0,1200,W,H-1200);fill(x,'#4b5563');x.rectangle(0,1185,W,26);fill(x,'#cbd5e1')
    for i in range(6): box(x,20+i*190,1420,110,18,6,'#ffffff',.75)
R['039_quantos_no_onibus']=dict(bg=lambda:grad('#38BDF8','#bae6fd',dc6),draw=d6,dur=E6+3.1,ts=[.5,1.75,4.2,6.6,E6+2],
 au=dict(bpm=126,root=247,sfx=[(a+.35,'pop' if s>0 else 'down',.8) for a,s,_ in wk]+[(E6,'whoosh',1.3),(E6+.5,'ding')]))
# 7 ------------------------------------------------ print 2027
C7=[('airplane','A viagem','dos sonhos'),('money-bag','Dinheiro','sobrando'),('red-heart','Um amor','de verdade'),('house','Casa nova'),('sleeping-face','Dormir 8h','por noite'),('trophy','Uma grande','vitória'),('graduation-cap','Aprender','algo novo'),('automobile','Carro novo'),('beach-with-umbrella','Férias','na praia'),('flexed-biceps','A melhor','forma da vida'),('dog-face','Um pet novo'),('party-popper','Muita festa'),('handshake','Um amigo','pra vida toda'),('briefcase','O emprego','dos sonhos'),('laptop','Seu próprio','negócio')]
r7=random.Random(11);SEQ=[]
while len(SEQ)<90:
    b=C7[:];r7.shuffle(b)
    if SEQ and b[0]==SEQ[-1]: b.append(b.pop(0))
    SEQ+=b
def d7(x,t):
    txt(x,'Tire um PRINT!',540,320,132,'#FFD23F',scale=1+.025*math.sin(t*7.5));txt(x,'Seu 2027 vai ter:',540,460,86)
    box(x,110,604,860,760,80,'#000000',.3);box(x,110,590,860,760,80,'#ffffff')
    e,*l=SEQ[int(round(t*30))//4]
    emo(x,e,540,825,330)
    if len(l)==1: txt(x,l[0],540,1150,118,'#1d1147',maxw=760)
    else: txt(x,l[0],540,1095,108,'#1d1147',maxw=760);txt(x,l[1],540,1225,108,'#1d1147',maxw=760)
    txt(x,'Saiu o quê? Comenta!',540,1450,70,'#FFD23F');txt(x,'e mande pra alguém tirar o dela',540,1535,46,black=False);handle(x,1650)
def dc7(x):
    r=random.Random(2)
    for _ in range(110):
        x.save();x.translate(r.uniform(0,W),r.uniform(0,H));x.rotate(r.uniform(0,6));x.rectangle(-12,-7,24,14);fill(x,r.choice(['#FFD23F','#FF4F81','#38BDF8','#ffffff']),.4);x.restore()
R['040_print_2027']=dict(bg=lambda:grad('#7b1fa2','#d81b60',dc7),draw=d7,dur=8,ts=[.5,1.2,2.6,4.1],
 au=dict(bpm=120,root=262,mus=.7,sfx=[(i*.5,'tick',.6) for i in range(16)]))
if __name__=='__main__':
    m=sys.argv[1]
    print('resp hat',RESP1,'dur hat',D1,'bus',IN6,len(wk))
    for k,v in R.items():
        if len(sys.argv)>2 and k[:3] not in sys.argv[2:]: continue
        bg=v['bg']()
        if m=='s': stills(k,bg,v['draw'],v['ts'])
        else: render(k,bg,v['draw'],v['dur'],**v['au']);print(k,v['dur'],flush=True)
