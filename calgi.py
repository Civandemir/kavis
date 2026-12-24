# -*- coding: utf-8 -*-
"""Notaları insanların kaydettiği gerçek enstrüman sesleriyle çalar, dengeler, odaya koyar ve bitirir. Yalnızca numpy, scipy, soundfile."""
import os, json, math, random, threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, oaconvolve, butter, sosfilt, sosfiltfilt, lfilter
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from ayarlar import CALGILAR, GOREVLER

SR = 48000
KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sesler")
DIZIN = json.load(open(os.path.join(KLASOR, "dizin.json"), encoding="utf-8"))
ISCI = max(2, min(6, (os.cpu_count() or 4) // 2))
_ham, _hazir, _kilit = {}, {}, threading.Lock()

def _sakla(d, k, v, sinir):
    with _kilit:
        while d and sum(x.nbytes for x in d.values()) > sinir: d.pop(next(iter(d)))
        d[k] = v
    return v
def _oku(yol):
    x = _ham.get(yol)
    return x if x is not None else _sakla(_ham, yol, sf.read(os.path.join(KLASOR, yol), dtype="float32", always_2d=True)[0], 700e6)
def _perdele(o, fark):
    """kaydı istenen perdeye taşır (en yakın kayıttan, çoğunlukla 1-2 yarım ses)"""
    k = (o["d"], round(fark, 2)); x = _hazir.get(k)
    if x is not None: return x
    h = _oku(o["d"])
    if abs(fark) > .015:
        r = Fraction(2 ** (-fark / 12)).limit_denominator(160); h = resample_poly(h, r.numerator, r.denominator, axis=0).astype(np.float32)
    return _sakla(_hazir, k, h, 900e6)
def _sec(c, p, v, r, son):
    l = DIZIN[c]; kat = 1 + max(o["k"] for o in l); k = min(kat - 1, int(v * kat))
    ad = [o for o in l if o["k"] == k] or l
    if CALGILAR[c][2] == "vurmali": return r.choice([o for o in ad if o["d"] != son.get(c)] or ad)
    en = min(abs(o["m"] - p) for o in ad)
    if en > 2.6:                                                                             # bu güçte yakın kayıt yok: başka katmana bak
        e2 = min(abs(o["m"] - p) for o in l)
        if e2 < en - 1: ad = l; en = e2
    yk = [o for o in ad if abs(o["m"] - p) <= en + .3]
    return r.choice([o for o in yk if o["d"] != son.get(c)] or yk)

def _uzat(x, L):
    """uzun nota: sesin oturmuş kısmını eş güçlü geçişle ileri-geri bağlar"""
    n = len(x); a, b = int(n * .3), int(n * .8); xf = min(int(.45 * SR), (b - a) // 3)
    if b - a < 2000: return x[:L]
    w = np.sin(np.linspace(0, math.pi / 2, xf, dtype=np.float32))[:, None]; g = np.cos(np.linspace(0, math.pi / 2, xf, dtype=np.float32))[:, None]
    par = x[a:b]; out = np.zeros((L + n, 2), np.float32); out[:b] = x[:b]; u = b; ters = True
    while u < L + xf:
        s = par[::-1] if ters else par; ters = not ters
        out[u - xf:u] = out[u - xf:u] * g + s[:xf] * w; m = min(len(s) - xf, len(out) - u); out[u:u + m] = s[xf:xf + m]; u += m
        if m <= 0: break
    return out[:L]

def cal(c, notalar, N, tohum, genislik):
    """bir çalgının bütün notalarını çalar"""
    r = random.Random(tohum); son = {}; y = np.zeros((N, 2), np.float32); _, _, tur, _, _, pan, birak, _ = CALGILAR[c]
    pan *= .25 + 1.15 * genislik; pan = max(-.9, min(.9, pan)); pl, pr = math.cos((pan + 1) * math.pi / 4) * 1.414, math.sin((pan + 1) * math.pi / 4) * 1.414
    ort = np.median([o["r"] for o in DIZIN[c]])
    for n in notalar:
        o = _sec(c, n["p"], n["v"], r, son); son[c] = o["d"]
        x = _perdele(o, n["p"] - o["m"] if tur != "vurmali" else 0.)
        if n.get("bitis"):                                                                   # kabarma: tepesi tam ana denk gelir
            z = np.abs(x).max(1); tp = int(np.argmax(uniform_filter1d(z, 4800))); t0 = n["t"] - tp / SR; kir = int(max(0, -t0) * SR)
            x = x[kir:].copy(); i = int(max(0, t0) * SR); x[:min(len(x), 9600)] *= np.linspace(0, 1, min(len(x), 9600))[:, None]; g = .2 + .8 * n["v"]
        else:
            i = int(n["t"] * SR); br = birak
            if n.get("kes"): br = min(br, .09)
            if tur == "vurmali" and not n.get("kes"): L = len(x) if "tremolo" not in c else int((n["s"] + br) * SR); r0 = L if "tremolo" not in c else int(n["s"] * SR)
            else: r0 = int(n["s"] * SR); L = r0 + int(br * SR)
            x = _uzat(x, L) if (tur == "uzun" or "tremolo" in c) and L > len(x) * .8 else x[:L].copy()
            if len(x) > r0: x[r0:] *= (np.exp(-np.linspace(0, 6.5, len(x) - r0)) * np.linspace(1, 0, len(x) - r0) ** .3).astype(np.float32)[:, None]
            at = int(max(.003, n["a"]) * SR); at = min(at, len(x))
            if at > 1: x[:at] *= (np.sin(np.linspace(0, math.pi / 2, at)) ** (1.4 if n["a"] > .1 else 1)).astype(np.float32)[:, None]
            g = .1 + .9 * n["v"] ** 1.5
            if tur != "vurmali": g *= min(2.2, max(.45, ort / (o["r"] + 1e-6)))                # kayıtlar arası düzey farkını kapat
        j = min(N, i + len(x))
        if j > i: y[i:j, 0] += x[:j - i, 0] * g * pl; y[i:j, 1] += x[:j - i, 1] * g * pr
    return y

# ---------------------------------------------------------------- ölçü ve süzgeçler
def _k_agirlik(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585]
    return lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter(b1, a1, x, axis=0), axis=0)
def _k_guc(x):
    z = np.zeros(len(x), np.float32)
    for k in range(x.shape[1]): z += (_k_agirlik(x[:, k]) ** 2).astype(np.float32)
    return z
def bloklar(x, sn=.4):
    z = _k_guc(x); h = int(sn * SR / 4); n = len(z) // h
    if n < 4: return np.array([-.691 + 10 * np.log10(z.mean() + 1e-12)])
    e = z[:n * h].reshape(n, h).mean(1); return -.691 + 10 * np.log10(np.convolve(e, np.ones(4) / 4, "valid") + 1e-12)
def lufs(x):
    b = bloklar(x); b = b[b > -70]
    if not len(b): return -70.
    g = 10 * np.log10((10 ** (b / 10)).mean()) - 10; b = b[b > g]; return float(10 * np.log10((10 ** (b / 10)).mean()))
def gecir(x, tur, f, d=2): return sosfilt(butter(d, f, tur, fs=SR, output="sos"), x, axis=0).astype(np.float32)
def _suz(b, a, x):
    y = np.empty((len(x), 2), np.float32); z = np.zeros((max(len(a), len(b)) - 1, 2)); P = SR * 20
    for q in range(0, len(x), P): y[q:q + P], z = lfilter(b, a, x[q:q + P], axis=0, zi=z)
    return y
def raf(x, f, db, tiz):
    """raf süzgeci (RBJ)"""
    A = 10 ** (db / 40); w = 2 * math.pi * f / SR; al = math.sin(w) / 2 * math.sqrt(2); c = math.cos(w); q = 2 * math.sqrt(A) * al; s = -1 if tiz else 1
    b = [A * ((A + 1) - s * (A - 1) * c + q), s * 2 * A * ((A - 1) - s * (A + 1) * c), A * ((A + 1) - s * (A - 1) * c - q)]
    a = [(A + 1) + s * (A - 1) * c + q, -s * 2 * ((A - 1) + s * (A + 1) * c), (A + 1) + s * (A - 1) * c - q]
    return _suz(np.array(b) / a[0], np.array(a) / a[0], x)
def tepe_eq(x, f, db, q):
    A = 10 ** (db / 40); w = 2 * math.pi * f / SR; al = math.sin(w) / 2 / q; c = math.cos(w); a0 = 1 + al / A
    return _suz(np.array([1 + al * A, -2 * c, 1 - al * A]) / a0, np.array([1, -2 * c / a0, (1 - al / A) / a0]), x)

def oda_yankisi(sure, parlak):
    """odanın cevabı: erken yansımalar + her bandı ayrı sönen kuyruk (pes uzun, tiz kısa)"""
    r = np.random.default_rng(11); L = int((sure * 1.15 + .1) * SR); t = np.arange(L) / SR; ir = np.zeros((L, 2), np.float32)
    for lo, hi, k, g in ((90, 300, 1.15, .8), (300, 1200, 1., 1.), (1200, 4000, .72, .85), (4000, 9500, .42, .35 + .5 * parlak)):
        n = r.standard_normal((L, 2)).astype(np.float32) * np.exp(-6.9 * t / (sure * k))[:, None].astype(np.float32); ir += gecir(n, "bandpass", [lo, hi]) * g / math.sqrt((hi - lo) / 1000)
    on = int((.008 + .006 * sure) * SR); ir[:on] = 0; k = int(.03 * SR); ir[on:on + k] *= np.linspace(0, 1, k)[:, None]
    for _ in range(9):
        i = int(r.uniform(.006, .05 + .01 * sure) * SR); ir[i, r.integers(0, 2)] += r.choice([-1, 1]) * r.uniform(1.5, 4) * float(np.abs(ir).max()) * .5
    return (ir / np.sqrt((ir ** 2).sum(0, keepdims=True))).astype(np.float32)

def sinirla(x, tavan=.84):
    """ileri bakışlı tepe sınırlayıcı"""
    p = np.abs(resample_poly(x, 2, 1, axis=0)).max(1); p = np.maximum(p[::2], p[1::2])[:len(x)]; w = int(.006 * SR); g = np.minimum(1, tavan / (maximum_filter1d(p, 2 * w + 1) + 1e-9))
    y = np.empty_like(g); k = math.exp(-1 / (.12 * SR)); g2 = g[::48]; o = np.empty_like(g2); s = 1.; kk = k ** 48
    for i, v in enumerate(g2): s = v if v < s else 1 - (1 - s) * kk if 1 - (1 - s) * kk < v else v; o[i] = s
    y = np.minimum(np.interp(np.arange(len(g)), np.arange(len(g2)) * 48, o), g); y = uniform_filter1d(y, w); return (x * y[:, None]).astype(np.float32), float(-20 * np.log10(y.min() + 1e-9))

def seslendir(ist, notalar, ilerle=lambda p, m: None, kanallar=False):
    """-> (son karışım, {görev: kanal}, ölçüler)"""
    a = ist["ayar"]; sure = ist["sure"]; N = int(sure * SR); ek = int((a["oda"] + 4) * SR) if a["dongu"] else 0; M = N + ek; gen = a["genislik"] / 100
    grup = {}
    for n in notalar: grup.setdefault((n["g"], n["c"]), []).append(n)
    ilerle(.12, "Çalgılar çalıyor"); top = sum(map(len, grup.values())); bit = [0]; gor = {}
    def is_(kv):
        (g, c), l = kv; y = cal(c, l, M, hash((ist["tohum"]["calgi"], len(l))) & 0xffff, gen)
        with _kilit: bit[0] += len(l)
        ilerle(.12 + .55 * bit[0] / top, "Çalgılar çalıyor"); return g, c, y
    uzun = sure > 200; kapi = threading.Semaphore((3 if uzun else ISCI) + 1)                  # uzun müzikte bellek dolmasın diye az iş aynı anda
    def sirayla(kv): kapi.acquire(); return is_(kv)
    with ThreadPoolExecutor(3 if uzun else ISCI) as h:
        bekle = [h.submit(sirayla, kv) for kv in sorted(grup.items(), key=lambda kv: -len(kv[1]))]
        for f in as_completed(bekle):
            g, c, y = f.result(); bekle[bekle.index(f)] = None; f._result = None
            if CALGILAR[c][2] != "vurmali" and g in ("akor", "nabiz"):                         # aynı görevdeki çalgılar birbirini ezmesin
                b = bloklar(y); b = b[b > -60]
                if len(b): y *= 10 ** ((-24 - np.percentile(b, 75)) / 20)
            if g in gor: gor[g] += y
            else: gor[g] = y
            del y; kapi.release()
    ilerle(.7, "Denge kuruluyor")
    kon = a["konusma"] / 100; kes = {"zemin": 30, "bas": 32, "akor": 110, "karsi": 110, "ezgi": 150, "ostinato": 95, "doku": 260, "nabiz": 38, "vurus": 28}
    def denge(g):
        y = gor[g]; taban = np.random.default_rng(3).standard_normal((SR, 2), np.float32) * 1e-7    # duyulmaz taban (-140 dB): tam sessizlik süzgeçleri yavaşlatır
        for q in range(0, len(y), SR): y[q:q + SR] += taban[:len(y) - q]
        gor[g] = None; y = gecir(y, "highpass", kes[g])
        if g in ("akor", "ostinato", "karsi", "ezgi"): y = tepe_eq(y, 310, -3.5, .8)            # yığılan orta-pes bölge bulanıklık yapar
        if g in ("zemin", "bas", "nabiz", "vurus"): y = raf(y, 85, 3.5, False)
        b = bloklar(y); b = b[b > -65]
        if not len(b): return g, y
        # uzun çalanlar oturmuş düzeyine, vurmalılar darbe tepesine göre ayarlanır
        o = np.percentile(b, 92) if g in ("nabiz", "vurus") else 10 * np.log10(np.mean(10 ** (b[b >= np.percentile(b, 40)] / 10)))
        hedef = -20 + GOREVLER[g][3] + (2. if g == "nabiz" else 5. if g == "vurus" else 0) - (kon * 3.5 if g == "ezgi" else kon * 1.5 if g in ("ostinato", "karsi") else 0)
        # az çalan görevin düzeyi çizgiye uysun: gücü zaten notalardan geliyor, burada yalnızca ortalaması sabitlenir
        return g, y * 10 ** ((min(40, hedef - o) + ist["gorevler"][g]["db"]) / 20)
    with ThreadPoolExecutor(3 if uzun else 4) as h:
        for g, y in h.map(denge, list(gor)): gor[g] = y
    ilerle(.78, "Odaya yerleştiriliyor")
    ir = oda_yankisi(a["oda"], a["parlak"] / 100); yan = a["yanki"] / 100
    def oda(kuru, gonder):                                                                   # yankı + genişlik + ton: hepsi doğrusal, toplamda bir kez yapılabilir
        if gonder is not None:
            gonder = gecir(gonder, "highpass", 190, 1)
            for k in range(2): kuru[:, k] += oaconvolve(gonder[:, k], ir[:, k])[:M] * 1.15
        del gonder; y = kuru; o, f = (y[:, 0] + y[:, 1]) / 2, (y[:, 0] - y[:, 1]) / 2 * (.1 + 1.35 * gen)
        f = sosfilt(butter(1, 140, "highpass", fs=SR, output="sos"), f).astype(np.float32); y[:, 0] = o + f; y[:, 1] = o - f; del o, f      # pesler ortada kalır
        y = raf(y, 210, (a["sicak"] - 50) / 50 * 5, False); y = raf(y, 3800, (a["parlak"] - 50) / 50 * 7, True)
        y = gecir(y, "lowpass", 3500 + 15500 * (a["parlak"] / 100) ** 1.1, 1)
        if a["dongu"]: y[:ek] += y[N:N + ek]; y = y[:N]                                      # kuyruk başa sarılır
        return y
    kuru = np.zeros((M, 2), np.float32); gonder = np.zeros((M, 2), np.float32)
    for g in list(gor):
        y = gor[g]
        if kon > .02: y = tepe_eq(y, 1900, -7 * kon * (.6 if g in ("nabiz", "zemin", "bas") else 1), .55)
        pay = yan * GOREVLER[g][4]; k = y * (1 - .45 * pay)
        if kanallar: gor[g] = oda(k, y * pay if pay > .01 else None)
        else: kuru += k; gonder += y * pay; gor[g] = None
        del y, k
    ilerle(.9, "Son rötuş"); mix = sum(gor.values()) if kanallar else oda(kuru, gonder); del kuru, gonder
    # yavaş düzeyleyici: 'ses dalgalanması' azaldıkça sakin ve güçlü yerler birbirine yaklaşır
    d = a["dinamik"] / 100; z = np.sqrt(uniform_filter1d(_k_guc(mix), int(1.2 * SR), mode="wrap" if a["dongu"] else "nearest") + 1e-10)
    ref = np.sqrt((z[z > z.max() * .03] ** 2).mean()) if z.max() > 1e-4 else 1.; oran = (1 - d) * .75
    kaz = np.clip((ref / np.maximum(z, ref * .05)) ** oran, .35, 3.5)
    # bestedeki çizgi duyulsun diye geniş seçildiğinde fark biraz açılır
    if d > .6: kaz *= np.clip((np.maximum(z, ref * .05) / ref) ** ((d - .6) * .5), .5, 1.6)
    if not a["dongu"]:
        gi, ci = int(a["giris"] * SR), int(a["cikis"] * SR); gi, ci = min(gi, N // 2), min(ci, N // 2); zarf = np.ones(N, np.float32)
        if gi: zarf[:gi] = np.sin(np.linspace(0, math.pi / 2, gi)) ** 2
        ci = max(ci, int(.05 * SR)); zarf[-ci:] *= np.cos(np.linspace(0, math.pi / 2, ci)) ** 1.6; kaz = kaz * zarf
    kaz = kaz.astype(np.float32)[:, None]; mix = mix * kaz
    k = 10 ** ((a["ses_duzeyi"] - lufs(mix)) / 20); son, azal = sinirla(mix * k)
    e = lufs(son); 
    if a["ses_duzeyi"] - e > .4: son, azal = sinirla(mix * k * 10 ** (min(4, a["ses_duzeyi"] - e) / 20)); e = lufs(son)
    b = bloklar(son, 3.); ol = dict(lufs=round(e, 1), tepe=round(20 * math.log10(float(np.abs(son).max()) + 1e-9), 1), kisma=round(azal, 1), aralik=round(float(np.percentile(b, 95) - np.percentile(b, 10)), 1))
    if not kanallar: return son, None, ol
    for g in gor: gor[g] = (gor[g] * (kaz * k)).astype(np.float32)
    return son, gor, ol

def midi_yaz(yol, notalar, tempo, t_=str):
    """notaları standart MIDI dosyası olarak verir (başka programda çalmak için)"""
    def vl(n):
        b = [n & 127]; n >>= 7
        while n: b.insert(0, n & 127 | 128); n >>= 7
        return bytes(b)
    tk = 480; sn = tempo / 60 * tk; izler = []; grup = {}
    for n in notalar: grup.setdefault((n["g"], n["c"]), []).append(n)
    izler.append(b"\x00\xff\x51\x03" + int(60e6 / tempo).to_bytes(3, "big") + b"\x00\xff\x2f\x00"); kan = [k for k in range(16) if k != 9]; s = 0
    for (g, c), l in grup.items():
        v = CALGILAR[c][2] == "vurmali"; k = 9 if v else kan[s % 15]; s += not v; ad = f"{t_(GOREVLER[g][0])} - {t_(CALGILAR[c][1])}".encode("utf-8"); ol = []
        for n in l:
            p = CALGILAR[c][7] if v else n["p"]; t = int(n["t"] * sn); u = max(t + 30, int((n["t"] + min(n["s"], .3 if v else 99)) * sn)); ol += [(t, 1, p, max(1, int(n["v"] * 115 + 10))), (u, 0, p, 0)]
        b = b"\x00\xff\x03" + vl(len(ad)) + ad + (b"" if v else bytes([0, 0xC0 | k, CALGILAR[c][7]])); o = 0
        for t, ac, p, h in sorted(ol): b += vl(t - o) + bytes([(0x90 if ac else 0x80) | k, p, min(127, h)]); o = t
        izler.append(b + b"\x00\xff\x2f\x00")
    with open(yol, "wb") as f: f.write(b"MThd\x00\x00\x00\x06\x00\x01" + len(izler).to_bytes(2, "big") + tk.to_bytes(2, "big") + b"".join(b"MTrk" + len(i).to_bytes(4, "big") + i for i in izler))
