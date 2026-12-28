import json
L={i:(q,t) for i,q,t in json.load(open('lineas.json'))};D=json.load(open('dur.json'))
# toma: [(linea, espera antes)], cola
S=[('regla',[('a1',.12)],.08),('vecinos',[('a2',.02)],.1),('menosyo',[('a3',.1)],.55),('beto',[('b',.05)],.2),('iglesia',[('c',.05)],.2),('luna',[('d',.05)],.35),('abuela',[('e',.05)],.45),
('busco',[('f0',.05)],.1),('banca',[('f1',.02),('f1g',.12)],.12),('sombra',[('f2',.02),('f2g',.12)],.12),('tamal',[('f3',.02),('f3g',.12)],.25),('perro',[('g',.05)],.4),
('tio',[('h',.35)],.25),('caja',[('i1',.1),('i2',.4)],.5),('corre',[('j',.05)],.25),('tope',[('k',.05)],.6),('apartada',[('l',.25)],.9),('pueblo',[('m1',.35)],.35),('llave',[('m2',.05)],.8),
('cuarto',[('n',.4)],.4),('cama',[('o',.3)],.9),('final',[],3.4)]
t=0;T=[];V=[]
for n,ls,c in S:
    a=t;ev={}
    for i,g in ls:
        t+=g;ev[i]=round(t-a,3);V.append(dict(id=i,t=round(t,3),d=D[i],texto=L[i][1],quien=L[i][0]));t+=D[i]
    t+=c;T.append(dict(n=n,t=round(a,3),d=round(t-a,3),ev=ev))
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
json.dump(dict(dur=round(t,3),tomas=T,voz=V,subs=subs),open('tiempo.json','w'),ensure_ascii=False);print(round(t,2),[(x['n'],x['t'],x['d']) for x in T])
