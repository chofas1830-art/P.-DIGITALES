import json
L={i:(q,t) for i,q,t in json.load(open('lineas.json'))};D=json.load(open('dur.json'))
# toma: [(linea, espera antes)], cola
S=[('regla',[('a1',.1)],.05),('beto',[('b',.03)],.12),('abuela',[('e',.03)],.15),('aparta',[('h',.03),('hg',.1)],.35),('reloj',[('h2',.03)],.15),('gana',[('r',.03)],.35),
('mia',[('p1',.03),('p1g',.08)],.3),('tinaco',[('p2',.03),('p2g',.08)],.3),('alberca',[('p3',.03),('p3b',.3)],.4),('grua',[('p4',.05)],1.5),('torre',[('t1',.03)],.15),('salir',[('t2',.03),('t2g',.12)],.35),
('gano',[('w',.03)],.35),('sale',[('x',.1)],1.5),('trae',[('y',.05)],.2),('dice',[('z1',.35),('z2',.35)],.5),('voltea',[],2.7),('llave',[('m2',.1)],1.2),('coche',[],3.7)]
# golpes: toma -> [(linea o None, desfase, fuerza, explosion)]; con linea, desde que empieza; 'fin:x' desde que acaba
H=dict(regla=[(None,.28,.5,0)],aparta=[('hg',.1,1,1)],reloj=[(None,.75,.5,0)],gana=[(None,.35,.3,0),(None,.85,.6,0),(None,1.45,1,1)],mia=[('p1g',.12,1,1)],tinaco=[('p2g',.12,1.2,1)],alberca=[('fin:p3',.12,1.3,1)],grua=[('fin:p4',.55,2.2,1)],sale=[('fin:x',.12,2,1)],voltea=[],coche=[(None,.95,.5,0)])
LENTAS={'dice':1.5,'voltea':1.5,'llave':1.4,'coche':1.0}
t=0;T=[];V=[]
for n,ls,c in S:
    a=t;ev={}
    for i,g in ls:
        t+=g;ev[i]=round(t-a,3);V.append(dict(id=i,t=round(t,3),d=D[i],texto=L[i][1],quien=L[i][0]));t+=D[i]
    t+=c;d=t-a;g0=[(round((0 if l is None else ev[l[4:]]+D[l[4:]] if l.startswith('fin:') else ev[l])+o,3),f,x) for l,o,f,x in H.get(n,[])];nc=max(1,round(d/LENTAS.get(n,.95)))
    T.append(dict(hit=g0,cor=[round(d*k/nc,3) for k in range(nc)],n=n,t=round(a,3),d=round(t-a,3),ev=ev))
subs=[]
for v in V:
    P=v['texto'].split();G=[];g=[]
    for p in P:
        g.append(p)
        if len(g)==3 or len(' '.join(g))>13 or p[-1] in '.,?!:': G.append(' '.join(g));g=[]
    if g:G.append(' '.join(g))
    n=sum(len(x)+2 for x in G);a=v['t']
    for x in G:
        d=v['d']*(len(x)+2)/n;subs.append([round(a,3),round(a+d,3),x,v['quien']]);a+=d
json.dump(dict(dur=round(t,3),tomas=T,voz=V,subs=subs),open('tiempo.json','w'),ensure_ascii=False);print('cortes/min',round(60*sum(len(x['cor']) for x in T)/t,1),'golpes',sum(len(x['hit']) for x in T));print(round(t,2),[(x['n'],x['t'],x['d']) for x in T])
