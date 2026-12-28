import json,subprocess,wave,sys,os
from piper import PiperVoice, SynthesisConfig
V={k:PiperVoice.load(f'voz/{k}.onnx') for k in ('es_MX-claude-high','es_MX-ald-medium')}
# voz, tono, velocidad final, volumen
P={'tiog':('es_MX-ald-medium',.9,.95,1.5),'abuela':('es_MX-claude-high',.88,.95,1.1),'toño':('es_MX-claude-high',1.07,1.24,1),'bajo':('es_MX-claude-high',1.05,.97,.8),'grito':('es_MX-claude-high',1.16,.95,1.5),'vecino':('es_MX-ald-medium',1.0,1.1,1.3),'tia':('es_MX-claude-high',.92,1.1,1.3),'tio':('es_MX-ald-medium',.86,1.0,1.1)}
os.makedirs('w',exist_ok=True);D={}
for i,q,t in json.load(open('lineas.json')):
    v,p,s,g=P[q]
    with wave.open(f'w/{i}_r.wav','wb') as w: V[v].synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1.0))
    sr=wave.open(f'w/{i}_r.wav').getframerate()
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'w/{i}_r.wav','-af',f'asetrate={int(sr*p)},aresample=44100,atempo={s/p:.4f},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-17:TP=-2,volume={g}','-ar','44100','-ac','1',f'w/{i}.wav'],check=True)
    w=wave.open(f'w/{i}.wav');D[i]=round(w.getnframes()/w.getframerate(),2)
json.dump(D,open('dur.json','w'));print(D,round(sum(D.values()),1))
