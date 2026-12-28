import json,wave,numpy as np
from scipy.signal import lfilter
SR=44100;TL=json.load(open('tiempo.json'));N=int(TL['dur']*SR);rng=np.random.default_rng(3)
voz=np.zeros(N);mus=np.zeros(N);fx=np.zeros(N)
def pon(b,x,t,g=1):
    i=int(t*SR)
    if i<0 or i>=N:return
    n=min(len(x),N-i);b[i:i+n]+=x[:n]*g
def lee(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
for v in TL['voz']: pon(voz,lee(f"w/{v['id']}.wav"),v['t'])
T={x['n']:x for x in TL['tomas']};tt=lambda n:np.arange(int(n*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def cobre(m,d,g=1): # tuba o trompeta sencilla
    t=tt(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*t+.3*k)/k**1.3 for k in range(1,9));return g*x*np.minimum(1,t/.02)*np.exp(-t*2.2)*np.minimum(1,(d-t)/.04)
def cuerda(m,d=2.2):
    n=int(SR/hz(m));e=np.zeros(int(d*SR));e[:n]=rng.uniform(-1,1,n);a=np.zeros(n+2);a[0]=1;a[n]=-.4975;a[n+1]=-.4975;return lfilter([1],a,e)
def golpe(f0=150,f1=45,d=.35): t=tt(d);return np.sin(2*np.pi*(f1*t+(f0-f1)*(1-np.exp(-t*22))/22))*np.exp(-t*11)
def ruido(d,k): t=tt(d);return rng.normal(0,1,len(t))*np.exp(-t*k)
def toc(p=1): t=tt(.4);return (.7*np.sin(2*np.pi*310*p*t)*np.exp(-t*19)+.45*np.sin(2*np.pi*742*p*t)*np.exp(-t*30)+.25*np.sin(2*np.pi*1290*p*t)*np.exp(-t*42))+.25*np.pad(ruido(.02,150),(0,len(t)-int(.02*SR)))
def fium(d=.3): t=tt(d);x=rng.normal(0,1,len(t));y=lfilter([.12],[1,-.88],x);return y*np.sin(np.pi*t/d)**2
def cloc(): t=tt(.13);return sum(np.sin(2*np.pi*(620+500*t/.13)*k*t)/k for k in(1,2,3))*np.sin(np.pi*t/.13)**2
# banda alegre: hasta el tio, y otra vez en la corrida
def banda(a,b,bpm=132,tr=0):
    q=60/bpm;AC=[(48,[60,64,67]),(43,[59,62,67]),(43,[59,62,65]),(48,[60,64,67])];ME=[72,76,79,76,74,71,74,79,77,74,71,74,72,76,72,None];i=0;t=a
    while t<b-.05:
        r,ch=AC[(i//4)%4];k=i%2
        if k==0:pon(mus,cobre(r-12+tr+(7 if i%4==2 else 0),q*.9,.5),t);pon(mus,golpe(110,50),t,.45)
        else:
            for m in ch:pon(mus,cobre(m+tr,q*.45,.13),t)
            pon(mus,ruido(.09,45),t,.09)
        m=ME[i%16]
        if m:pon(mus,cobre(m+tr,q*.8,.15),t)
        t+=q;i+=1
a=T['tio']['t'];banda(.05,a-.1);banda(T['corre']['t'],T['tope']['t']+1.2,176,2)
for i,(d,m) in enumerate([(0.2,45),(.9,52),(1.6,57),(2.3,60),(3.0,59),(3.7,52),(4.4,45),(5.1,53),(5.8,57),(6.5,60),(7.1,57)]):pon(mus,cuerda(m),a+d,.5)
n=T['llave']['t'];sec=[60,64,67,72,71,67,64,60,65,69,72,69,67,64,60,64,67,72,76,72,67]
for i,m in enumerate(sec):
    t0=n+1.4+i*.52
    if t0<T['final']['t']-.3:pon(mus,cuerda(m-(0 if t0<T['cuarto']['t'] else 0),2.6),t0,.33)
def explo(f=1):
    d=1.5;t=tt(d);x=np.zeros(len(t));s0=np.sin(2*np.pi*(38*t+95*(1-np.exp(-t*14))/14))*np.exp(-t*4.2);r=lfilter([.09],[1,-.91],rng.normal(0,1,len(t)))*np.exp(-t*5)*2.6;k=rng.normal(0,1,len(t))*np.exp(-t*60)*.5;return np.tanh((s0*1.3+r+k)*1.6)*f
# efectos
V={v['id']:v['t'] for v in TL['voz']};c=lambda n:T[n]['t']
pon(fx,toc(.8),c('regla')+.3,1.1);pon(fx,golpe(),c('regla')+.3,.7)
for i in range(0,34,2):pon(fx,toc(1+.02*i),c('regla')+1.38+i*.035,.22)
for i in range(5):pon(fx,toc(1+.08*i),c('vecinos')+.38+i*.09,.4)
for i in range(14):pon(fx,toc(1.1+.04*i),c('iglesia')+.48+i*.07,.28)
pon(fx,toc(.55),c('luna')+.63,1);pon(fx,golpe(120,40,.5),c('luna')+.63,.6)
for k,e in(('banca','f1g'),('sombra','f2g'),('tamal','f3g')):pon(fx,fium(.2),V[e]-.1,.5);pon(fx,toc(.9),V[e]+.16,.9);pon(fx,golpe(),V[e]+.16,.7)
pon(fx,toc(1),c('perro')+.68,.7);pon(fx,toc(1.35),c('perro')+2.23,.9)
def motor(d,f=52): t=tt(d);return np.tanh(2.2*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.5*t)+.3*rng.normal(0,1,len(t))))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.12)*.5
pon(fx,motor(T['tio']['d']),c('tio'),.22);pon(fx,motor(T['caja']['d'],60),c('caja'),.2)
for i in range(2):pon(fx,golpe(130,60,.25),c('tio')+2.88+i*.15,.5)
for i in range(int(T['corre']['d']/.185)):pon(fx,golpe(200,90,.09),c('corre')+i*.185,.35)
for i in range(13):pon(fx,cloc(),c('corre')+.4+i*.26+rng.uniform(0,.1),.2)
pon(fx,motor(1.4,75),c('tope'),.25)
for i in range(4):
    t=tt(.35);pon(fx,np.sin(2*np.pi*(240+70*np.sin(2*np.pi*3*t))*t)*np.sin(np.pi*t/.35),c('tope')+1.3+i*.45,.16)
L=V['l'];pon(fx,fium(.35),L-.2,.8);pon(fx,explo(),L+.18,.9);pon(fx,toc(.75),L+.18,1.3);pon(fx,golpe(180,38,.8),L+.18,1.3);pon(fx,ruido(.9,5),L+.18,.10)
pon(fx,motor(2.4,46),c('pueblo')-.1,.12);t=tt(.05);pon(fx,ruido(.03,120),V['m2']+1.45,.6);pon(fx,ruido(.03,120),V['m2']+1.53,.4)
f=c('final');pon(fx,toc(.8),f+1.35,.75)
# eco del grito y musica que se agacha con la voz
for k,g in((.17,.35),(.34,.18),(.51,.09)):pon(voz,lee('w/l.wav'),L+k,g)
e=np.abs(voz);e=lfilter([.0006],[1,-.9994],e);duck=1/(1+9*e)
def nor(x,p):return x/np.max(np.abs(x)+1e-9)*p
y=voz*.95+nor(mus,.42)*duck+nor(fx,.62)*(.35+.65*duck)
y=np.tanh(y*1.15);w=wave.open('audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((nor(y,.92)*32767).astype(np.int16).tobytes());w.close();print('audio ok',round(N/SR,2))
