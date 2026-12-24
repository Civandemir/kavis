# -*- coding: utf-8 -*-
"""Kavis'in beyni: isteği alır, notaları yazar. Hazır ezgi ya da parça yoktur; her şey tohumdan ve ayarlardan kurulur.
Çıktı: notalar listesi -> dict(g=görev, c=çalgı, t=sn, s=süre sn, p=MIDI perde, v=0..1 güç, a=atak sn)"""
import math, random, itertools
from ayarlar import CALGILAR, GOREVLER, DIZILER, HAVALAR, KOKLER

OLCU = {"4/4": (4, [0, 2]), "3/4": (3, [0]), "6/8": (3, [0, 1.5]), "5/4": (5, [0, 3]), "7/8": (3.5, [0, 2])}      # (vuruş, güçlü yerler)

class Beste:
    def __init__(self, ist):
        self.i = ist; self.a = a = ist["ayar"]; T = ist["tohum"]
        self.R = {k: random.Random(T[k] * 7919 + n) for n, k in enumerate(("akor", "ezgi", "ritim", "calgi"), 1)}
        self.uyari = []; self.notalar = []
        self.dizi = DIZILER[a["dizi"]][1]
        self.kok = int(a["kok"]) if a["kok"] != "oto" else self.R["akor"].choice([0, 2, 3, 4, 5, 7, 9, 10])
        self.vurus_say, self.guclu = OLCU[a["olcu"]]
        self.zaman_kur(); self.bolum_kur(); self.calgi_sec(); self.armoni(); self.yaz(); self.olaylar(); self.bitir(); self.sus()

    # ------------------------------------------------------------ zaman
    def zaman_kur(self):
        a, sure = self.a, self.i["sure"]
        self.kuyruk = 0. if a["dongu"] else (.4 if a["kapanis"] == "kes" else min(5., sure * .12))
        net = sure - self.kuyruk; ol = self.vurus_say * 60 / a["tempo"]
        self.n = max(2, round(net / ol)); y = 0 if a["dongu"] else a["yavaslama"] / 100
        w = [1.] * self.n; w[-1] += .45 * y
        if self.n > 4: w[-2] += .2 * y; w[-3] += .07 * y
        k = net / sum(w); self.bas_t = [0.]
        for x in w: self.bas_t.append(self.bas_t[-1] + x * k)
        self.tempo = 60 * self.vurus_say / k
    def T(self, olcu, vurus=0.):
        """ölçü + vuruş -> saniye"""
        x = olcu + vurus / self.vurus_say; n = int(math.floor(x)); n = max(0, min(self.n - 1, n))
        return self.bas_t[n] + (x - n) * (self.bas_t[n + 1] - self.bas_t[n])
    def E(self, t):
        """çizginin o andaki yüksekliği"""
        x = min(1., max(0., t / self.i["sure"])); c = self.i["cizgi"]
        if x <= c[0][0]: return c[0][1]
        for (x0, y0), (x1, y1) in zip(c, c[1:]):
            if x <= x1: return y0 + (y1 - y0) * ((x - x0) / (x1 - x0) if x1 > x0 else 1)
        return c[-1][1]

    # ------------------------------------------------------------ bölümler
    def bolum_kur(self):
        L = int(self.a["bolum"])
        if not L: L = 4 if self.n < 24 else 8 if self.n < 110 else 16
        L = min(L, max(2, self.n)); bas = list(range(0, self.n, L))
        if len(bas) > 1 and self.n - bas[-1] < max(2, L // 2): bas.pop()
        r = self.R["akor"]; d = self.a["degisim"] / 100; harf = []; yeni = 0
        for k in range(len(bas)):
            if k == 0: harf.append(0)
            elif k == len(bas) - 1 and k > 1 and r.random() < .7: harf.append(0)             # sonda başa dönüş
            elif harf[-1] == 0 and k % 2 == 1 and r.random() > d: harf.append(0)
            elif yeni == 0 or r.random() < d * .55: yeni += 1; harf.append(yeni)
            else: harf.append(r.choice([h for h in range(yeni + 1) if h != harf[-1]] or [0]))
        self.bolum = []
        for k, b in enumerate(bas):
            son = bas[k + 1] if k + 1 < len(bas) else self.n
            es = [self.E(self.T(o, self.vurus_say / 2)) for o in range(b, son)]
            self.bolum.append(dict(b=b, s=son, harf=harf[k], e=sum(es) / len(es), tepe=max(es), sira=k, tekrar=harf[:k].count(harf[k])))
        for k, B in enumerate(self.bolum): B["trans"] = 2 if self.a["ton_degis"] and len(self.bolum) > 1 and k >= len(self.bolum) - max(1, len(self.bolum) // 4) else 0

    # ------------------------------------------------------------ çalgı seçimi
    def calgi_sec(self):
        r = self.R["calgi"]; h = HAVALAR[self.i["hava"]]["calgi"]; yasak = set(self.i["yasak"]); self.C = {}
        kac = {"akor": 3, "ezgi": 2, "nabiz": 3, "vurus": 3, "doku": 2, "ostinato": 2}
        for g, m in GOREVLER.items():
            G = self.i["gorevler"][g]
            if G["durum"] == "kapali" or (g == "ezgi" and self.a["ezgi_miktar"] < 1 and G["durum"] != "hep") or (g == "nabiz" and self.a["nabiz_tur"] == "yok"): continue
            if G["calgi"]: sec = [c for c in G["calgi"] if c not in yasak]
            else:
                hav = [c for c in h.get(g, []) if c not in yasak]
                if not hav:                                                                 # havanın çalgıları yasaklandıysa benzerini bul
                    lo, hi = m[5] or (60, 60)
                    hav = [c for c, v in CALGILAR.items() if v[2] in m[6] and c not in yasak and v[3] <= lo + 6 and v[4] >= hi - 8]
                    if g in ("nabiz", "vurus"): hav = [c for c in hav if c not in ("zil_yay", "ruzgar_cani", "zil_kabarma", "davul_tremolo", "timpani_tremolo")]
                    if g == "doku": hav = [c for c in hav if CALGILAR[c][2] == "uzun"]
                    hav = r.sample(hav, min(2, len(hav)))
                k = kac.get(g, 1)
                if g in ("ezgi", "ostinato", "doku") and self.i["sure"] < 40: k = 1
                sec = hav[:k] if g in ("akor", "nabiz", "vurus") else r.sample(hav, min(k, len(hav)))
            if sec: self.C[g] = sec
            else: self.uyari.append(f"“{m[0]}” için uygun çalgı kalmadı, bu görev çalmıyor.")
        bol = self.a["yogunluk"] / 100; ince = self.a["nefes"] / 100
        for B in self.bolum:                                                               # hangi görev hangi bölümde çalıyor
            akt = set()
            for g in self.C:
                D = self.i["gorevler"][g]["durum"]; esik = GOREVLER[g][2] + (.5 - bol) * .7
                if D == "hep" or B["tepe"] >= esik: akt.add(g)
            oto = [g for g in akt if self.i["gorevler"][g]["durum"] == "oto"]
            if B["sira"] == 0 and len(self.bolum) > 2:                                      # giriş: önce ortam, sonra ezgi
                for g in ("ezgi", "karsi", "nabiz"):
                    if g in oto and r.random() < .7 - B["e"] * .5: akt.discard(g)
            for g in ("ostinato", "nabiz", "doku", "akor", "bas", "ezgi"):
                if g in oto and g in akt and len(akt) > 3 and r.random() < ince * (.42 if g != "ezgi" else .3) * (1.25 - B["e"]): akt.discard(g)
            if not akt & {"akor", "ostinato", "ezgi", "zemin"}: akt |= {g for g in ("akor", "zemin", "ostinato", "ezgi") if g in self.C and self.i["gorevler"][g]["durum"] != "kapali"} and {next(g for g in ("akor", "zemin", "ostinato", "ezgi") if g in self.C)}
            B["akt"] = akt; B["calgi"] = {g: self.C[g][(B["harf"] + B["tekrar"] // 2) % len(self.C[g])] for g in akt}

    # ------------------------------------------------------------ armoni
    def uclu(self, d):
        D = self.dizi; n = len(D); ad = 2 if n >= 6 else 2
        return [(D[(d + ad * k) % n] - D[d]) % 12 for k in range(3)]
    def ilerleme(self, kac, harf):
        """Akor yürüyüşü: ağırlıklı rastgele yürür; her dizinin kendine özgü akoruna yer açar."""
        r = self.R["akor"]; n = len(self.dizi); nitelik = {}
        for d in range(n):
            u = self.uclu(d); nitelik[d] = 1. if u in ([0, 4, 7], [0, 3, 7]) else .55 if n < 7 else .1
        ozel = {"dorian": 3, "miksolidyen": 6, "lidyen": 1, "frigyen": 1, "hicaz": 1, "armonik": 4, "minor": 5, "major": 5}.get(self.a["dizi"])
        adim = {0: 0, 1: .9, 2: .8, 3: 1.6, 4: 1.4, 5: 1.2, 6: .8} if n == 7 else {k: 1 for k in range(1, n)} | {0: 0}
        d = 0 if harf == 0 else r.choices(range(n), [nitelik[k] * (0 if k == 0 else 1.6 if k in (3, 5) else 1) for k in range(n)])[0]
        yol = [d]
        while len(yol) < kac:
            son = len(yol) == kac - 1; w = []
            for k in range(n):
                x = nitelik[k] * adim.get((k - d) % n, .5) * (1.7 if k == ozel else 1) * (.35 if k in yol else 1)
                if son: x *= 1.8 if k in (3, 4, 6) else (.15 if k == 0 else 1)              # son akor başa dönmek istesin
                w.append(x + 1e-6)
            d = r.choices(range(n), w)[0]; yol.append(d)
        return yol
    KUME = [(.2, [0, 3, 7, 10]), (.3, [0, 3, 7, 8]), (.35, [0, 5, 7, 10]), (.45, [0, 2, 3, 7]), (.5, [0, 3, 6, 9]), (.55, [0, 1, 7, 8]), (.62, [0, 3, 6, 11]), (.68, [0, 6, 7, 10]), (.75, [0, 1, 6, 8]), (.82, [0, 1, 6, 7]), (.9, [0, 6, 7, 11]), (.96, [0, 1, 2, 6]), (1., [0, 1, 6, 11])]
    def armoni(self):
        r, a = self.R["akor"], self.a; u = a["uyumsuz"] / 100; ah = float(a["akor_hizi"]); self.akor = []; yol = {}
        for B in self.bolum:
            if B["harf"] not in yol:
                y = self.ilerleme(4, B["harf"]); kum = []
                for _ in range(4):
                    ad = [(math.exp(-((z - u) / .13) ** 2), k) for z, k in self.KUME]
                    kum.append((r.random() < min(1, max(0, (u - .18) * 1.55)), r.choices([k for _, k in ad], [w + 1e-6 for w, _ in ad])[0], r.choice([0, 0, 1, 6, 8] if u > .5 else [0, 0, 5, 7])))
                yol[B["harf"]] = (y, kum, [r.random() for _ in range(4)], [r.random() for _ in range(4)])
            y, kum, renk, ped = yol[B["harf"]]; pos = float(B["b"]); k = 0
            while pos < B["s"] - 1e-6:
                son = min(B["s"], pos + ah); d = y[k % 4]; kume, tip, kay = kum[k % 4]
                kk = self.kok + B["trans"]
                if kume:
                    bas = kk + (kay if ped[k % 4] > a["pedal"] / 100 else 0); pcs = [(kk + (kay if u > .5 and k % 4 == 3 else 0) + x) % 12 for x in tip]
                else:
                    kd = self.dizi[d]; pcs = [(kk + kd + x) % 12 for x in self.uclu(d)]; z = a["renk"] / 100; n = len(self.dizi)
                    if n >= 7 and renk[k % 4] < z * .8: pcs.append((kk + self.dizi[(d + 6) % n]) % 12)
                    if n >= 7 and renk[(k + 1) % 4] < z * .55:
                        dok = (self.dizi[(d + 1) % n] - kd) % 12
                        if dok == 2: pcs.append((kk + kd + 2) % 12)
                    bas = kk + (0 if ped[k % 4] < a["pedal"] / 100 else kd)
                self.akor.append(dict(b=pos, s=son, pcs=list(dict.fromkeys(pcs)), bas=bas % 12, kok=(pcs[0]), kume=kume)); pos = son; k += 1
        if not a["dongu"] and a["kapanis"] == "cozul":                                       # son ölçü ana akora
            kk = self.kok + self.bolum[-1]["trans"]; S = self.akor[-1]
            if S["b"] < self.n - 1: S["s"] = self.n - 1; self.akor.append(dict(S, b=self.n - 1, s=self.n))
            son = self.akor[-1]; uc = self.uclu(0) if u < .7 else [0, 7]
            son.update(pcs=[(kk + x) % 12 for x in uc], bas=kk % 12, kok=kk % 12, kume=False)
    def akor_da(self, olcu):
        for A in self.akor:
            if A["b"] - 1e-6 <= olcu < A["s"] - 1e-6: return A
        return self.akor[-1]
    def dizi_sesleri(self, trans=0): return {(self.kok + trans + x) % 12 for x in self.dizi}

    # ------------------------------------------------------------ nota ekleme
    def ekle(self, g, c, t, s, p, v, a=0., kaydir=True, rr="ritim"):
        r = self.R[rr]; h = self.a["insan"] / 100
        if kaydir: t += r.gauss(0, .016 * h); v += r.gauss(0, .07 * h)
        if CALGILAR[c][2] != "vurmali":
            lo, hi = CALGILAR[c][3], CALGILAR[c][4]
            while p < lo: p += 12
            while p > hi: p -= 12
        if s > .02: self.notalar.append(dict(g=g, c=c, t=max(0., t), s=s, p=int(p), v=min(1., max(.04, v)), a=a))
    def guc(self, t, taban=.32, acik=.6): return taban * .72 + acik * 1.18 * self.E(t)

    # ------------------------------------------------------------ yazım
    def yaz(self):
        self.motif = {}; self.son_ses = None; self.son_ezgi = None; self.desenler = {}; self.nabiz_kalip = {}
        for g in ("zemin", "akor", "doku", "bas", "ostinato", "ezgi", "karsi", "nabiz"):
            if g not in self.C: continue
            for B in self.bolum:
                if g in B["akt"]: getattr(self, "y_" + g)(B)
        if "vurus" in self.C: self.y_vurus()

    def y_zemin(self, B):
        c = B["calgi"]["zemin"]; lo = 28 if CALGILAR[c][3] < 34 else 36; ilk = None
        for A in [x for x in self.akor if B["b"] <= x["b"] < B["s"]]:
            p = lo + (A["bas"] - lo) % 12
            if ilk and ilk[0] == p and self.T(A["s"]) - ilk[1] < 14: ilk[2] = A["s"]
            else:
                if ilk: self._zem(c, ilk)
                ilk = [p, self.T(A["b"]), A["s"], A["b"]]
        if ilk: self._zem(c, ilk)
    def _zem(self, c, x):
        t0 = x[1]; t1 = self.T(x[2]) if x[2] < self.n else self.bas_t[-1]
        self.ekle("zemin", c, t0, t1 - t0 + .25, x[0], self.guc((t0 + t1) / 2, .4, .45), a=.7)
        bes = (x[0] + 7) % 12; pcs = {q for A in self.akor if x[3] - 1e-6 <= A["b"] < x[2] - 1e-6 for q in A["pcs"]}
        if self.a["uyumsuz"] < 60 and x[0] + 7 <= 48 and self.E(t0) > .35 and not {(bes + 1) % 12, (bes - 1) % 12} & pcs: self.ekle("zemin", c, t0, t1 - t0 + .25, x[0] + 7, self.guc((t0 + t1) / 2, .22, .35), a=.9)

    def seslendir(self, A, kac, lo, hi):
        """Akoru seslere dağıt: önceki akordan en az hareketle git (ses yürütme)."""
        onc = self.son_ses; pcs = A["pcs"]; ad = [p for p in range(lo, hi + 1) if p % 12 in pcs]; en = None
        kac = min(kac, len(ad)); aralik = 1 if A["kume"] else 3
        for k in itertools.combinations(ad, kac):
            ar = [b - a_ for a_, b in zip(k, k[1:])]
            if ar and (min(ar) < aralik or max(ar) > 12): continue
            if ar and ar[0] < 4 and k[0] < 52: continue
            c = 5. * len(set(pcs[:min(kac, len(pcs))]) - {p % 12 for p in k}) + abs(sum(k) / kac - (lo + hi) / 2 + 1) * .35
            if onc: c += sum(min(abs(p - q) for q in onc) for p in k) * .9 + abs(k[-1] - onc[-1]) * .7
            c += self.R["akor"].random() * .8
            if en is None or c < en[0]: en = (c, k)
        k = en[1] if en else tuple(ad[:kac]); self.son_ses = k; return k
    def y_akor(self, B):
        a = self.a; cs = self.C["akor"]; lo, hi = GOREVLER["akor"][5]; acik = []
        for A in [x for x in self.akor if B["b"] <= x["b"] < B["s"]]:
            t0, t1 = self.T(A["b"]), self.T(A["s"]); e = self.E((t0 + t1) / 2); kac = 3 + (e > .45) + (a["yogunluk"] > 70 and e > .7)
            ses = self.seslendir(A, kac, lo, hi if e < .7 else hi + 5); yeni = []
            for k, p in enumerate(ses):
                c = min(cs, key=lambda q: abs((CALGILAR[q][3] + CALGILAR[q][4]) / 2 - (46 + 11 * k)) + (0 if CALGILAR[q][3] <= p <= CALGILAR[q][4] else 60)); kisa = CALGILAR[c][2] == "kisa"
                es = next((x for x in acik if x["p"] == p and x["c"] == c), None)
                if es and not kisa and t1 - es["t"] < 9 and self.R["akor"].random() < .7: es["s"] = t1 - es["t"] + .12; yeni.append(es); continue       # ortak ses bağlanır
                n = len(self.notalar); self.ekle("akor", c, t0 + (k * .035 if kisa else 0), t1 - t0 + .12, p, self.guc((t0 + t1) / 2, .26, .55) * (1.05 if k == len(ses) - 1 else .95), a=min(.6, (t1 - t0) * .16), rr="akor")
                if len(self.notalar) > n: yeni.append(self.notalar[-1])
            acik = yeni
    def y_doku(self, B):
        r = self.R["calgi"]; c = B["calgi"]["doku"]; lo, hi = GOREVLER["doku"][5]; o = B["b"]; adim = 4 if self.T(1) < 3 else 2
        while o < B["s"]:
            son = min(B["s"], o + adim); t0, t1 = self.T(o), self.T(son)
            if r.random() > self.a["nefes"] / 100 * .55:
                if CALGILAR[c][2] == "vurmali": self.ekle("doku", c, t0 + r.random() * (t1 - t0) * .4, t1 - t0, 60, self.guc(t0, .25, .4))
                else:
                    A = self.akor_da(o); ort = set(A["pcs"])
                    for x in self.akor:
                        if o < x["b"] < son: ort = (ort & set(x["pcs"])) or ort
                    if self.a["uyumsuz"] < 45:                                             # tatlı havada akorlara sürtünmeyen sesi seç, yoksa sus
                        hep = {q for x in self.akor if x["b"] < son and x["s"] > o for q in x["pcs"]}; ort = {q for q in ort if not {(q + 1) % 12, (q - 1) % 12} & hep}
                    ad = [p for p in range(max(lo, CALGILAR[c][3]), min(hi, CALGILAR[c][4]) + 1) if p % 12 in ort]
                    if ad:
                        p = r.choice(ad); self.ekle("doku", c, t0, t1 - t0, p, self.guc((t0 + t1) / 2, .2, .5), a=min(2.2, (t1 - t0) * .35))
                        if self.a["uyumsuz"] > 65 and p + 1 <= CALGILAR[c][4]: self.ekle("doku", c, t0 + (t1 - t0) * .3, (t1 - t0) * .7, p + 1, self.guc(t1, .18, .45), a=min(2.5, (t1 - t0) * .4))
                        elif r.random() < .4: self.ekle("doku", c, t0 + .1, t1 - t0, r.choice(ad), self.guc(t0, .15, .4), a=1.5)
            o = son
    def y_bas(self, B):
        r = self.R["ritim"]; c = B["calgi"]["bas"]; kisa = CALGILAR[c][2] == "kisa"; V = self.vurus_say; lo = 28 if CALGILAR[c][3] < 33 else 36
        kal = self.nabiz_kalip.setdefault(("bas", B["harf"]), (r.random(), r.random(), r.random()))
        for A in [x for x in self.akor if B["b"] <= x["b"] < B["s"]]:
            p = lo + (A["bas"] - lo) % 12; bes = p + 7
            if not kisa: self.ekle("bas", c, self.T(A["b"]), (self.T(A["s"]) - self.T(A["b"])) * .97, p, self.guc(self.T(A["b"]), .35, .5), a=.12); continue
            o = A["b"]
            while o < A["s"] - 1e-6:
                b0 = (o % 1) * V; son = min(math.floor(o + 1e-6) + 1, A["s"]); e = self.E(self.T(o)); yer = [b0]
                if self.a["nabiz_tur"] == "yuruyus" or e * self.a["artis"] / 100 + kal[0] * .4 > .72: yer += [x for x in range(1, int(V)) if x > b0]
                elif kal[1] < .75: yer += [x for x in self.guclu if x > b0]
                if kal[2] < self.a["senkop"] / 100: yer += [V - .5]
                for q, x in enumerate(sorted(set(yer))):
                    if math.floor(o + 1e-6) + x / V >= son - 1e-6: continue
                    t = self.T(math.floor(o + 1e-6), x); self.ekle("bas", c, t, .5 * 60 / self.tempo + .15, bes if q and q % 2 and r.random() < .35 and not A["kume"] else p, self.guc(t, .4, .5) * (1 if q == 0 else .82))
                o = son

    # --- tekrar eden desen
    def y_ostinato(self, B):
        r, a = self.R["ritim"], self.a; c = B["calgi"]["ostinato"]; V = self.vurus_say
        if B["harf"] not in self.desenler:
            tur = a["desen"] if a["desen"] != "oto" else r.choice(["kirik", "zikzak", "tek", "inen", "cift"])
            ad = 8; diz = {"kirik": [0, 1, 2, 3, 2, 1, 2, 1], "zikzak": [0, 2, 1, 3, 0, 2, 1, 2], "tek": [0] * 8, "inen": [3, 2, 1, 0, 3, 2, 1, 0], "cift": [0, 1, 0, 1, 0, 2, 0, 1]}[tur][:]
            if tur != "tek":
                for _ in range(r.randint(0, 2)): i = r.randrange(1, ad); diz[i] = r.randrange(0, 4)
            else:
                for i in r.sample(range(2, 8), r.randint(0, 2)): diz[i] = 1
            self.desenler[B["harf"]] = (diz, [r.random() for _ in range(16)], r.choice([0, 0, 12]) if CALGILAR[c][4] > 80 else 0)
        diz, maske, okt = self.desenler[B["harf"]]; lo, hi = GOREVLER["ostinato"][5]
        lo = max(lo + okt, CALGILAR[c][3]); 
        if CALGILAR[c][0] == "Yaylılar": lo = max(40, lo - 8)
        for o in range(B["b"], B["s"]):
            if not a["dongu"] and o == self.n - 1: break
            e = self.E(self.T(o, V / 2)); hz = a["desen_hiz"] / 100 + (e - .5) * a["artis"] / 100 * .5; sn = 60 / self.tempo
            bol = 1 if hz < .22 else 2 if hz < .72 else 4
            while bol > 1 and sn / bol < .115: bol //= 2
            adim = int(round(V * bol)); A = None; kay = (o - B["b"]) % 2 * adim if adim < 8 else 0
            for i in range(adim):
                x = i / bol; pos = o + x / V; A2 = self.akor_da(pos)
                if A2 is not A:
                    A = A2; tab = lo + (A["kok"] - lo) % 12; ses = sorted({tab + (q - A["kok"]) % 12 for q in A["pcs"]}); ses = (ses + [s + 12 for s in ses])[:max(4, len(ses) + 1)]
                j = (i + kay) % 8; m = maske[(i + kay) % 16]; vur = abs(x - round(x)) < 1e-6
                if not vur and m < .10 + (1 - min(1, hz + .25)) * .35: continue
                if vur and i and m < a["senkop"] / 100 * .45: continue
                k = diz[j]
                if (o - B["b"]) % 4 == 3 and x >= V / 2: k = diz[(j + 3) % 8] if maske[15] < .5 else 3 - min(3, k)       # her dördüncü ölçü başka biter
                elif B["tekrar"] and (o - B["b"]) % 2 == 1 and maske[(i + 5) % 16] < .3: k = (k + 1) % 4               # bölüm geri gelince ufak değişiklik
                p = ses[min(k, len(ses) - 1)]
                v = self.guc(self.T(o, x), .3, .5) * (.9 + .16 * math.sin(math.pi * ((o - B["b"]) % 4 + x / V) / 4)) * (1.12 if x in self.guclu else .95 if vur else .78)
                self.ekle("ostinato", c, self.T(o, x), sn / bol * (1.6 if CALGILAR[c][0] in ("Tuşlular", "Telliler", "Çan ve metal") else .9), p, v)

    # --- ezgi: iki ölçülük bir fikir (motif) bulunur, cümleler ondan türetilir
    def ritim_bol(self, r, uz, dol):
        """bir uzunluğu müzikal parçalara böler"""
        if uz <= .5 or (uz <= 1 and r.random() > dol * .75) or (uz <= 2 and r.random() > .35 + dol * .75): return [uz]
        if uz > 2: ilk = r.choice([2, 2, 1.5, 3, 1] if uz >= 3 else [1.5, 2, 1, 1])
        elif uz > 1: ilk = r.choice([1, 1, 1.5, .5] if uz == 2 else [1, .5])
        else: ilk = .5
        ilk = min(ilk, uz - .5) if uz - ilk < .5 else ilk
        return self.ritim_bol(r, ilk, dol * .8) + self.ritim_bol(r, uz - ilk, dol)
    def yeni_motif(self, r):
        dol = self.a["ezgi_miktar"] / 100; atl = self.a["ezgi_atlama"] / 100; V = self.vurus_say; rit = []; adim = []
        for o in range(2):
            b = 0
            for x in self.ritim_bol(r, V, dol * .95 if o == 0 else dol * .6): rit.append((o * V + b, x)); b += x
        if len(rit) > 3 and r.random() < .35: rit.pop(0)                                    # vuruş dışı başlangıç
        yon = r.choice([1, 1, -1]); tepe = r.uniform(.35, .7) * len(rit)
        for k in range(len(rit)):
            y = yon if k < tepe else -yon; b = r.choices([0, 1, 2, 3, 4], [.35, 2.2 - atl, .3 + atl * 1.6, .08 + atl, atl * .8])[0]
            adim.append(0 if k == 0 else (y if r.random() < .78 else -y) * b)
        return rit, adim
    def y_ezgi(self, B):
        r, a = self.R["ezgi"], self.a; V = self.vurus_say; tek = a["ezgi_tekrar"] / 100; c = B["calgi"]["ezgi"]
        h = B["harf"]
        if h not in self.motif: self.motif[h] = self.yeni_motif(r) if h == 0 or r.random() > tek * .5 else self.cevir(r, self.motif.get(0) or self.yeni_motif(r))
        lo, hi = GOREVLER["ezgi"][5]; kay = int(a["ezgi_yer"]) * 9; lo += kay; hi += kay; lo = max(lo, CALGILAR[c][3]); hi = min(hi, CALGILAR[c][4])
        if hi - lo < 10: lo, hi = CALGILAR[c][3], min(CALGILAR[c][4], CALGILAR[c][3] + 20)
        dz = [p for p in range(lo, hi + 1) if p % 12 in self.dizi_sesleri(B["trans"])]; orta = (lo + hi) / 2
        if self.son_ezgi is None or not lo <= self.son_ezgi <= hi: self.son_ezgi = orta
        uz = 4 if B["s"] - B["b"] >= 4 else 2; o = B["b"]
        while o < B["s"]:
            if o > B["b"] and r.random() < a["ezgi_bosluk"] / 100 * .62: o += r.choice([2, uz]) if a["ezgi_bosluk"] > 50 else 2; continue
            parca = [(o, self.motif[h])]
            if o + 2 < B["s"]:
                m2 = self.motif[h] if r.random() < tek * .6 else self.cevir(r, self.motif[h]); parca.append((o + 2, m2))
            bas = min(dz, key=lambda p: abs(p - (orta + (self.son_ezgi - orta) * .5 + (self.E(self.T(o)) - .5) * 6)) + (0 if p % 12 in self.akor_da(o)["pcs"] else 5))
            i = dz.index(bas); hepsi = []
            for q, (ob, (rit, adim)) in enumerate(parca):
                if q: i = max(0, min(len(dz) - 1, i + r.choice([-2, -1, 1, 1, 2])))
                for (b, s), d in zip(rit, adim):
                    if ob + b / V >= min(B["s"], self.n - (0 if a["dongu"] else 1)): break
                    i += d
                    if i < 0: i = -i
                    if i >= len(dz): i = 2 * (len(dz) - 1) - i
                    i = max(0, min(len(dz) - 1, i)); A = self.akor_da(ob + b / V)
                    if (s >= 1 or (b % V) in self.guclu) and dz[i] % 12 not in A["pcs"]:
                        ad = [j for j in range(len(dz)) if dz[j] % 12 in A["pcs"]]
                        if ad: i = min(ad, key=lambda j: (abs(j - i), r.random()))
                    hepsi.append([ob, b, s, dz[i]])
            if hepsi:                                                                       # cümlenin son notası uzar ve nefes alır
                son = hepsi[-1]; son[2] = max(son[2], min(V, 2)); n = len(hepsi)
                for k, (ob, b, s, p) in enumerate(hepsi):
                    t = self.T(ob, b); t2 = self.T(ob, b + s); kemer = math.sin(math.pi * (k + .7) / (n + .6)); uzun = CALGILAR[c][2] == "uzun"
                    self.ekle("ezgi", c, t, (t2 - t) * (1.03 if uzun and k < n - 1 else .9), p, self.guc(t, .34, .4) + .14 * kemer, a=.05 if uzun else 0, rr="ezgi")
                self.son_ezgi = hepsi[-1][3]
            o += uz
    def cevir(self, r, m):
        """motifin akrabası: ritmi korur, yönü ya da kuyruğu değişir"""
        rit, adim = list(m[0]), list(m[1]); q = r.random()
        if q < .3: adim = [-x for x in adim]
        elif q < .75:
            y = self.yeni_motif(r); n = max(1, len(rit) // 2); V = self.vurus_say; kes = rit[n][0] if n < len(rit) else V
            ek = [(z, d) for z, d in zip(*y) if z[0] >= kes]; rit, adim = rit[:n] + [z for z, _ in ek], adim[:n] + [d for _, d in ek]
            if n < len(rit) and n: rit[n - 1] = (rit[n - 1][0], max(.5, rit[n][0] - rit[n - 1][0]))
        else: adim = adim[:-1] + [adim[-1] + r.choice([-1, 1])]
        return rit, adim
    def y_karsi(self, B):
        r = self.R["ezgi"]; c = B["calgi"]["karsi"]; lo, hi = GOREVLER["karsi"][5]; lo = max(lo, CALGILAR[c][3]); hi = min(hi, CALGILAR[c][4]); onc = (lo + hi) // 2; yon = r.choice([-1, 1])
        for A in [x for x in self.akor if B["b"] <= x["b"] < B["s"]]:
            ad = [p for p in range(lo, hi + 1) if p % 12 in A["pcs"]]
            if not ad: continue
            p = min(ad, key=lambda q: abs(q - onc - 2 * yon) + (4 if q == onc else 0) + r.random()); t0, t1 = self.T(A["b"]), self.T(A["s"]); onc = p
            if p > hi - 4: yon = -1
            if p < lo + 4: yon = 1
            if r.random() < self.a["nefes"] / 100 * .35: continue
            ez = [n["p"] for n in self.notalar if n["g"] == "ezgi" and n["t"] < t1 and n["t"] + n["s"] > t0]
            if any(abs(q - p) in (1, 2) for q in ez): continue                               # ezgiyle çarpışma
            gec = [q for q in ad if 0 < abs(q - p) <= 4]
            if gec and t1 - t0 > 2.5 and r.random() < .5: self.ekle("karsi", c, t0, (t1 - t0) * .5, p, self.guc(t0, .3, .45), a=.2, rr="ezgi"); self.ekle("karsi", c, (t0 + t1) / 2, (t1 - t0) * .48, r.choice(gec), self.guc(t1, .3, .45), a=.1, rr="ezgi")
            else: self.ekle("karsi", c, t0, (t1 - t0) * .97, p, self.guc(t0, .3, .45), a=.25, rr="ezgi")

    # --- nabız
    def y_nabiz(self, B):
        r, a = self.R["ritim"], self.a; tur = a["nabiz_tur"]; V = self.vurus_say; cs = self.C["nabiz"]; kalin = {"buyuk_davul": 0, "bas_davul": 0, "cerceve_davul": 1, "cerceve_kuru": 2, "metal_kece": 3, "ors": 3, "kucuk_cerceve": 4, "metal_tik": 5, "cabasa": 6, "cingirak": 6}
        cs = sorted(cs, key=lambda c: kalin.get(c, 3)); pes, tiz = cs[0], cs[-1]; ort = cs[len(cs) // 2]
        k = self.nabiz_kalip.setdefault(B["harf"], [r.random() for _ in range(32)]); mik = a["nabiz_miktar"] / 100
        for o in range(B["b"], B["s"]):
            if not a["dongu"] and o == self.n - 1: break
            e = self.E(self.T(o, V / 2)); m = min(1, max(0, mik + (e - .5) * a["artis"] / 100 * .8)); sn = 60 / self.tempo
            def vur(c, b, v):
                if 0 <= b < V: self.ekle("nabiz", c, self.T(o, b), 1., 60, self.guc(self.T(o, b), .25, .55) * v)
            if tur == "kalp":
                her = 4 if m < .22 and V >= 4 else 2 if m < .75 else 1; x = 0
                while x < V: vur(pes, x, 1.); vur(pes, x + min(.5, .28 / sn), .62); x += her
                if m > .5 and len(cs) > 1:
                    for x in range(int(V)): vur(tiz, x + .5, .45)
            elif tur == "saat":
                adim = 1 if m < .62 else .5; x = 0; i = 0
                while x < V - 1e-6: vur(tiz if i % 2 == 0 else ort, x, .8 if x == 0 else .55 if i % 2 == 0 else .45); x += adim; i += 1
                if m > .5: vur(pes, 0, .8)
            elif tur == "yuruyus":
                for x in range(int(math.ceil(V))): vur(pes if x % 2 == 0 else ort, x, 1. if x == 0 else .72)
                if m > .4: vur(tiz, V - .5, .5); m > .7 and vur(tiz, V - .25, .42)
            elif tur == "davul":
                n = int(V * 4)
                for i in range(n):
                    x = i / 4; gucl = x in self.guclu; vurusta = i % 4 == 0; yarim = i % 2 == 0; z = k[i % 32]
                    if gucl: vur(pes, x, 1.)
                    elif vurusta and z < m * 1.1: vur(ort, x, .72)
                    elif yarim and z < m * (.55 + a["senkop"] / 200): vur(ort if z > .2 else pes, x, .58)
                    elif not yarim and sn / 4 > .1 and z < (m - .45) * .9: vur(tiz, x, .42)
                if (o - B["b"]) % 4 == 3 and m > .45 and sn / 4 > .09:
                    for q in range(3): vur(ort, V - .75 + q * .25, .5 + q * .14)
            elif tur == "akan":
                bol = 2 if m < .6 or sn / 4 < .11 else 4
                for i in range(int(V * bol)):
                    x = i / bol; vur(tiz, x, .8 if i % bol == 0 else .5 if i % 2 == 0 or bol == 2 else .34)
                if m > .35 and len(cs) > 1:
                    for x in self.guclu: vur(pes, x, .7)

    # --- büyük vuruşlar ve geçişler
    def agir(self, t, v):
        cs = [c for c in self.C.get("vurus", []) if "tremolo" not in c] or self.C.get("vurus") or ["buyuk_davul"]
        for k, c in enumerate(cs[:2] if v > .6 else [self.R["calgi"].choice(cs)]):
            if CALGILAR[c][2] == "vurmali": self.ekle("vurus", c, t, 5., 60, v * (1 if k == 0 else .8), kaydir=False)
            else: A = self.akor_da(self._olcu(t)); self.ekle("vurus", c, t, 6., 60 + A["kok"], v, kaydir=False)
    def _olcu(self, t):
        for k in range(self.n):
            if t < self.bas_t[k + 1]: return k + (t - self.bas_t[k]) / (self.bas_t[k + 1] - self.bas_t[k])
        return self.n - 1e-3
    def kabar(self, t, sn, v):
        if "zil_kabarma" not in self.i["yasak"]: self.notalar.append(dict(g="vurus", c="zil_kabarma", t=t, s=sn, p=60, v=min(1, v), a=0., bitis=True))
        tr = [c for c in ("davul_tremolo", "timpani_tremolo") if c not in self.i["yasak"]]
        if v > .6 and tr and t - sn >= 0: self.notalar.append(dict(g="vurus", c=tr[0], t=max(0, t - sn), s=min(sn, t), p=60, v=v * .7, a=sn * .85))
    def y_vurus(self):
        g = self.a["gecis"] / 100; r = self.R["ritim"]
        for k, B in enumerate(self.bolum):
            if "vurus" not in B["akt"] or g < .02: continue
            t = self.T(B["b"]); onc = self.bolum[k - 1]["e"] if k else B["e"]; ar = B["e"] - onc; e = self.E(t + .1)
            if k == 0 and not (e > .55 or self.i["gorevler"]["vurus"]["durum"] == "hep"): continue
            if r.random() < g * (.65 + 2 * max(0, ar) + e * .3): self.agir(t, .3 + .45 * e + .35 * g)
            if k and t > 2.5 and ar > -.03 and r.random() < g * 1.1: self.kabar(t, min(3.5, t), .3 + .4 * g + .3 * e)

    # ------------------------------------------------------------ kullanıcının işaretlediği anlar
    def olaylar(self):
        for O in self.i["olaylar"]:
            t = O["t"]
            if O["tur"] == "vurus":
                self.agir(t, .95); A = self.akor_da(self._olcu(t)); z = self.C.get("zemin")
                if z: self.ekle("vurus", z[0], t, 2.5, 28 + (A["bas"] - 28) % 12, .9, kaydir=False)
            elif O["tur"] == "kabarma": self.kabar(t, max(1.5, O["sn"]), .95)

    # ------------------------------------------------------------ bitiş
    def bitir(self):
        a = self.a; sure = self.i["sure"]; tb = self.T(self.n - 1); ts = self.bas_t[-1]
        if not a["dongu"]:
            if a["kapanis"] == "kes": self.notalar = [n for n in self.notalar if n["t"] < ts - .02]
            else:
                for n in self.notalar:                                                       # son akor kuyruğa doğru uzar
                    if CALGILAR[n["c"]][2] == "uzun" and n["t"] + n["s"] > ts - .5 and not n.get("kes"): n["s"] = max(.2, sure - .25 * self.kuyruk - n["t"])
                g = next((x for x in ("ostinato", "ezgi") if x in self.bolum[-1]["akt"]), None)
                if g and a["kapanis"] == "cozul":
                    A = self.akor[-1]; c = self.bolum[-1]["calgi"][g]; lo = max(48 if g == "ostinato" else 62, CALGILAR[c][3])
                    p = lo + (A["kok"] - lo) % 12; self.ekle(g, c, tb, sure - tb - .3, p, self.guc(tb, .35, .4), a=.05)
                    if g == "ostinato": self.ekle(g, c, tb + .04, sure - tb - .3, p + 7, self.guc(tb, .28, .35))
        self.notalar = sorted((n for n in self.notalar if n["t"] < sure), key=lambda n: n["t"])
    def sus(self):
        """işaretlenen sessizlikler: üst üste binenler birleşir, sonra hepsi notalardan kesilir"""
        ar = []
        for O in self.i["olaylar"]:
            if O["tur"] != "sus": continue
            if ar and O["t"] <= ar[-1][1] + .3: ar[-1][1] = max(ar[-1][1], O["t"] + O["sn"])
            else: ar.append([O["t"], O["t"] + O["sn"]])
        for t0, t1 in ar:
            yeni = []
            for n in self.notalar:
                if n.get("bitis"): yeni += [n] if not t0 < n["t"] <= t1 else []; continue
                if t0 - .03 <= n["t"] < t1 - .03:
                    if n["t"] + n["s"] > t1 + 1 and CALGILAR[n["c"]][2] == "uzun": yeni.append(dict(n, t=t1, s=n["t"] + n["s"] - t1))
                    continue
                if n["t"] < t0 < n["t"] + n["s"] or (n["t"] < t0 and CALGILAR[n["c"]][2] != "uzun"):
                    son = n["t"] + n["s"]; yeni.append(dict(n, s=max(.03, min(n["s"], t0 - n["t"])), kes=t0))
                    if son > t1 + 1 and CALGILAR[n["c"]][2] == "uzun": yeni.append(dict(n, t=t1, s=son - t1, a=.2))
                else: yeni.append(n)
            self.notalar = yeni
        self.notalar.sort(key=lambda n: n["t"])
    def ozet(self):
        return dict(ton=f"{KOKLER[self.kok]} · {DIZILER[self.a['dizi']][0]}", tempo=round(self.tempo, 1), olcu=self.n, nota=len(self.notalar), uyari=self.uyari,
                    calgilar=sorted({CALGILAR[n["c"]][1] for n in self.notalar}), bolumler=[dict(t=round(self.T(B["b"]), 2), ad=chr(65 + B["harf"] % 26)) for B in self.bolum])
