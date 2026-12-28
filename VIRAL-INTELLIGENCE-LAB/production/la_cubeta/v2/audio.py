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
def explo(f=1):
    d=1.5;t=tt(d);x=np.zeros(len(t));s0=np.sin(2*np.pi*(38*t+95*(1-np.exp(-t*14))/14))*np.exp(-t*4.2);r=lfilter([.09],[1,-.91],rng.normal(0,1,len(t)))*np.exp(-t*5)*2.6;k=rng.normal(0,1,len(t))*np.exp(-t*60)*.5;return np.tanh((s0*1.3+r+k)*1.6)*f
def sube(d=.45): t=tt(d);x=lfilter([.2],[1,-.8],rng.normal(0,1,len(t)));return x*(t/d)**3+.25*np.sin(2*np.pi*(200*t+700*t**2))*(t/d)**2
def motor(d,f=52): t=tt(d);return np.tanh(2.2*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.5*t)+.3*rng.normal(0,1,len(t))))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.12)*.5
V={v['id']:v['t'] for v in TL['voz']};c=lambda n:T[n]['t']
# banda: cada pelea mas rapida; se corta en seco cuando la abuela sale
banda(.05,c('aparta'),138);banda(c('aparta'),c('reloj'),150,1);banda(c('gana'),c('grua'),168,2);banda(c('grua'),c('salir'),184,3);banda(c('gano'),c('sale')-.02,184,5)
for i,(d,m) in enumerate([(0,52),(.4,45),(.8,52),(1.2,45)]):pon(mus,cobre(m-12,.4,.6),c('reloj')+d)
for i,m in enumerate([60,64,67,72,71,67,64,67,69,72,76,72]):
    t0=c('trae')+.2+i*.42
    if t0<V['z2']:pon(mus,cuerda(m,2.4),t0,.4)
for i,m in enumerate([60,67,72,76]):pon(mus,cuerda(m,3),c('voltea')+.95+i*.16,.5)
for i,m in enumerate([72,67,64,60,64,67]):pon(mus,cuerda(m,2.4),c('llave')+.2+i*.45,.35)
banda(c('coche')+.02,c('coche')+1.0,176,2)
for x in TL['tomas']:
    for i,k in enumerate(x['cor']):
        if x['n'] not in('dice','voltea','llave') and x['t']+k>.3:pon(fx,fium(.16),x['t']+k-.09,.32)
    for h,f,b in x['hit']:
        q=x['t']+h
        if b:pon(fx,sube(.45),q-.45,.4);pon(fx,explo(),q,.75+.3*f);pon(fx,toc(.6),q,1)
        else:pon(fx,toc(.85),q,1);pon(fx,golpe(),q,.8)
for i in range(0,34,2):pon(fx,toc(1+.02*i),c('regla')+1.38+i*.035,.25)
pon(fx,motor(.85,60),c('reloj'),.4);pon(fx,motor(.9,75),c('coche'),.4)
for q in(c('reloj')+.62,c('coche')+.8):
    t=tt(.3);pon(fx,np.sin(2*np.pi*(1500-600*t)*t+3*np.sin(2*np.pi*90*t))*np.exp(-t*7),q,.18)
for i in range(3):pon(fx,toc(1.3+.2*i),c('reloj')+1.1+i*.25,.35)
t=tt(.5);pon(fx,np.sin(2*np.pi*(700*t+900*t*t))*np.exp(-t*5),c('voltea')+.15,.18);pon(fx,toc(.8),c('voltea')+.9,.8)
pon(fx,ruido(.03,120),V['m2']+1.45,.6)
for q in(1.75,2.05,2.85):
    t=tt(.17);pon(fx,np.tanh(3*np.sin(2*np.pi*(430-900*t)*t))*np.sin(np.pi*t/.17),c('coche')+q,.45)
# eco del grito y musica que se agacha con la voz
for i in('hg','p1g','p2g'):
    for k,g in((.17,.3),(.34,.14)):pon(voz,lee(f'w/{i}.wav'),V[i]+k,g)
e=np.abs(voz);e=lfilter([.0006],[1,-.9994],e);duck=1/(1+9*e)
def nor(x,p):return x/np.max(np.abs(x)+1e-9)*p
y=voz*.95+nor(mus,.38)*duck+nor(fx,.85)*(.45+.55*duck)
y=np.tanh(y*1.15);w=wave.open('audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((nor(y,.92)*32767).astype(np.int16).tobytes());w.close();print('audio ok',round(N/SR,2))
