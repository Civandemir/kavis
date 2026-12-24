# Besteyi dener: her havada 12 parça + rastgele uç ayarlarla 300 parça. Notalar çalgının sınırları içinde mi, kapatılan çalgı susuyor mu?
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import random, time, collections
import ayarlar as A, beste as B
t=time.time(); hata=0; n=0
for h in A.HAVALAR:
    ls=[]
    for tohum in range(1,13):
        i=A.tamamla(dict(hava=h,sure=[60,20,180,10][tohum%4],tohum=dict(akor=tohum,ezgi=tohum,ritim=tohum,calgi=tohum)))
        b=B.Beste(i); n+=1; ls.append(len(b.notalar)/i["sure"])
        for x in b.notalar:
            c=A.CALGILAR[x["c"]]
            assert 0<=x["t"]<i["sure"] and x["s"]>0 and (c[2]=="vurmali" or c[3]<=x["p"]<=c[4]),x
        assert b.notalar
        if tohum==4: g=collections.Counter(x["g"] for x in b.notalar); o=b.ozet()
    print(f"{h:11s} nota/sn {min(ls):.1f}-{max(ls):.1f} | {dict(g)} | {o['ton']} {o['tempo']} {[x['ad'] for x in o['bolumler']]}")
r=random.Random(5)
for q in range(300):                                    # rastgele uç ayarlar
    ay={x["id"]:(r.choice([x["alt"],x["ust"],r.uniform(x["alt"],x["ust"])]) if x["tur"]=="kaydirac" else r.choice(x["secenekler"])[0] if x["tur"]=="secim" else r.random()<.5) for x in A.AYARLAR}
    ist=dict(hava=r.choice(list(A.HAVALAR)),sure=r.choice([10,17,33,60,240]),ayar=ay,cizgi=[[r.random(),r.random()] for _ in range(r.randint(1,7))],yasak=r.sample(list(A.CALGILAR),r.choice([0,5,30,50])),
      olaylar=[dict(t=r.uniform(0,60),tur=r.choice(["sus","vurus","kabarma"]),sn=r.uniform(.3,5)) for _ in range(r.randint(0,4))],gorevler={g:dict(durum=r.choice(["oto","hep","kapali"]),calgi=r.sample(list(A.CALGILAR),2)) for g in A.GOREVLER},tohum=dict(akor=q,ezgi=q,ritim=q,calgi=q))
    try:
        b=B.Beste(A.tamamla(ist)); y=set(ist["yasak"])
        assert not [x for x in b.notalar if x["c"] in y and x["g"]!="vurus"], "yasak"
        for o in A.tamamla(ist)["olaylar"]:
            if o["tur"]=="sus": assert not [x for x in b.notalar if o["t"]-.03<=x["t"]<o["t"]+o["sn"]-.05 and not x.get("bitis")],"sus"
    except Exception as e:
        hata+=1
        if hata<4: import traceback; traceback.print_exc()
print("rastgele 300, hata",hata,"| toplam",n,"beste",round(time.time()-t,1),"sn")
sys.exit(1 if hata else 0)
