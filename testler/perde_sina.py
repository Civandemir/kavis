import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
# Yazılan notalar gerçekten o perdede mi çalıyor? Her çalgı tek tek 3 notayla denenir, temel ses ölçülür.

import numpy as np, calgi as C
from ayarlar import CALGILAR
kot=[]
for c,v in CALGILAR.items():
    if v[2]=="vurmali": continue
    s=[]
    for q in (.2,.5,.8):
        p=int(v[3]+(v[4]-v[3])*q); y=C.cal(c,[dict(t=.0,s=1.6,p=p,v=.6,a=0.)],C.SR*2,1,.5).mean(1)[int(.12*C.SR):int(1.5*C.SR)]
        N=1<<18; S=np.abs(np.fft.rfft(y*np.hanning(len(y)),N)); f=np.arange(len(S))*C.SR/N
        def g(m): h=440*2**((m-69)/12); return sum(S[np.abs(f-h*k)<h*.012].max()/k**.5 for k in range(1,7) if h*k<20000)
        def tek(m): h=440*2**((m-69)/12); return sum(S[np.abs(f-h*k)<h*.012].max() for k in (1,3,5) if h*k<20000)
        d={k:g(p+k) for k in range(-7,8)}; e=max(d,key=d.get); ok=tek(p)/(S.max()+1e-9); alt=tek(p-12)/(tek(p)+1e-9)
        s.append((p,e,round(ok,2),round(alt,2)))
    if any(x[1]!=0 or x[2]<.25 or x[3]>.8 for x in s): kot.append((c,s))
print("şüpheli:",*kot,sep="\n  "); print("denenen",sum(v[2]!="vurmali" for v in CALGILAR.values()))
sys.exit(1 if [k for k in kot if k[0]!="boru_can"] else 0)      # boru çanın tınısı doğal olarak uyumsuzdur
