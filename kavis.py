# -*- coding: utf-8 -*-
"""Kavis: yerel sunucu + uygulama penceresi. İnternete bağlanmaz; yalnızca bu bilgisayardan (127.0.0.1) açılır."""
import os, sys, json, time, uuid, random, shutil, threading, traceback, subprocess, urllib.parse, urllib.request, queue, re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
KLASOR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KLASOR); SURUM = "1.0.0"
def ev_klasoru():
    """müziklerin ve pencere ayarlarının durduğu yer (programın klasörü silinse de kalır)"""
    if os.environ.get("KAVIS_DATA"): return os.environ["KAVIS_DATA"]
    if sys.platform == "win32": return os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"), "Kavis")
    if sys.platform == "darwin": return os.path.expanduser("~/Library/Application Support/Kavis")
    return os.path.join(os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share"), "kavis")
EV = ev_klasoru(); VERI = os.path.join(EV, "music"); os.makedirs(VERI, exist_ok=True)
if sys.stdout is None or sys.stderr is None: sys.stdout = sys.stderr = open(os.path.join(EV, "log.txt"), "w", encoding="utf-8", buffering=1)
import numpy as np, soundfile as sf
import ayarlar as A, beste as B, calgi as C, dil as L
PORT = int(os.environ.get("KAVIS_PORT", 8797)); ADRES = f"http://127.0.0.1:{PORT}/"; ARAYUZ = os.path.join(KLASOR, "arayuz")
def cikti_klasoru():
    """kaydedilen müziklerin gittiği yer: KAVIS_EXPORT > settings.json içindeki "export_folder" > Müzik/Kavis"""
    try: secilen = json.load(open(os.path.join(EV, "settings.json"), encoding="utf-8")).get("export_folder")
    except (OSError, ValueError, AttributeError): secilen = None
    return os.environ.get("KAVIS_EXPORT") or secilen or os.path.join(os.path.expanduser("~"), "Music", "Kavis")
CIKTI = cikti_klasoru()
TUR = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".flac": "audio/flac"}
ISLER, KUYRUK, KILIT, NABIZ, KAPAT = {}, queue.Queue(), threading.Lock(), [0.], [0.]

class Hata(Exception):
    """kullanıcıya gösterilecek hata; metni gösterilirken çevrilir"""
    def __init__(self, m, *d): super().__init__(m); self.m, self.d = m, d
def yol(id, uz):
    if not re.fullmatch(r"[0-9a-f]{12}", id or ""): raise Hata("Bu müzik bulunamadı.")
    return os.path.join(VERI, id + uz)
def oku(id):
    y = yol(id, ".json")
    if not os.path.isfile(y): raise Hata("Bu müzik bulunamadı. Silinmiş olabilir.")
    return json.load(open(y, encoding="utf-8"))
def yaz(k):
    y = yol(k["id"], ".json"); json.dump(k, open(y + ".tmp", "w", encoding="utf-8"), ensure_ascii=False); os.replace(y + ".tmp", y)
def liste():
    l = []
    for f in os.listdir(VERI):
        if f.endswith(".json"):
            try: k = json.load(open(os.path.join(VERI, f), encoding="utf-8")); k.pop("notalar", None); l.append(k)
            except ValueError: pass
    return sorted(l, key=lambda k: -k["an"])

def bestele(is_):
    ist = is_["ist"]; ilerle = lambda p, m: is_.update(p=round(p, 3), m=m); ilerle(.03, "Notalar yazılıyor"); b = B.Beste(ist)
    if not b.notalar: raise Hata("Bu ayarlarla çalacak bir şey kalmadı. Kapattığın görevlerden ya da çalgılardan birini aç.")
    son, _, olcu = C.seslendir(ist, b.notalar, ilerle); ilerle(.96, "Kaydediliyor"); sf.write(yol(is_["id"], ".flac"), son, C.SR, subtype="PCM_24")
    n = 900; h = max(1, len(son) // n); tepe = np.abs(son[:h * n]).max(1).reshape(-1, h).max(1)
    notlar = [[n["g"], round(n["t"], 3), round(min(n["s"], ist["sure"] - n["t"]), 3), n["p"], round(n["v"], 2)] for n in b.notalar]
    yaz(dict(id=is_["id"], an=time.time(), ad=is_["ad"], hava=ist["hava"], sure=ist["sure"], ist=ist, ozet=b.ozet(), olcu=olcu, tepe=[round(float(x), 3) for x in tepe], begeni=False, notalar=notlar))
def isci():
    while True:
        i = KUYRUK.get()
        if i.get("iptal"): i["durum"] = "iptal"; continue
        i["durum"] = "calisiyor"
        try: bestele(i); i.update(durum="bitti", p=1)
        except Hata as e: i.update(durum="hata", m=str(e))
        except MemoryError: i.update(durum="hata", m="Bellek yetmedi. Süreyi kısaltıp yeniden dene.")
        except Exception as e: traceback.print_exc(); i.update(durum="hata", m="Beklenmeyen bir hata oldu: {0}", d=[str(e)])

def disa(id, bicim, t):
    k = oku(id); os.makedirs(CIKTI, exist_ok=True); ad = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", k["ad"]).strip(". ") or t("Müzik")
    def bos(uz):
        y = os.path.join(CIKTI, ad + uz); s = 2
        while os.path.exists(y): y = os.path.join(CIKTI, f"{ad} ({s}){uz}"); s += 1
        return y
    if bicim in ("wav", "mp3"):
        x, sr = sf.read(yol(id, ".flac"), dtype="float32"); y = bos("." + bicim)
        if bicim == "wav": sf.write(y, x, sr, subtype="PCM_24")
        else: sf.write(y, x, sr, format="MP3", subtype="MPEG_LAYER_III", bitrate_mode="CONSTANT", compression_level=0.)
        return y
    ist = A.tamamla(k["ist"]); b = B.Beste(ist)
    if bicim == "midi": y = bos(".mid"); C.midi_yaz(y, b.notalar, b.tempo, t); return y
    if bicim == "kanallar":
        _, gor, _ = C.seslendir(ist, b.notalar, kanallar=True); y = bos(" - " + t("kanallar")); os.makedirs(y); tepe = max(1., max(float(np.abs(v).max()) for v in gor.values()) / .97)
        for g, v in gor.items(): sf.write(os.path.join(y, t(A.GOREVLER[g][0]) + ".wav"), v / tepe, C.SR, subtype="PCM_24")
        return y
    raise Hata("Bu biçim desteklenmiyor.")

def tanim(dil):
    """arayüzün kendini kurduğu liste; yalnızca gösterilen metinler çevrilir"""
    t = L.ceviren(dil); D = lambda x: L.derin(x, t)
    return dict(surum=SURUM, sozluk=L.DILLER.get(dil, L.EN), gruplar=[(k, t(v)) for k, v in A.GRUPLAR], aileler=D(A.AILELER), cikti=CIKTI,
        ayarlar=[dict(x, **{k: D(x[k]) for k in ("ad", "birim", "aciklama", "uclar", "ara") if k in x}, **({"secenekler": [[s[0], t(s[1])] for s in x["secenekler"]]} if "secenekler" in x else {})) for x in A.AYARLAR],
        havalar={k: dict(ad=t(v["ad"]), ozet=t(v["ozet"]), etiket=D(v["etiket"]), cizgi=v["cizgi"], tam=A.varsayilan(k)) for k, v in A.HAVALAR.items()},
        calgilar={k: dict(aile=t(v[0]), ad=t(v[1]), tur=v[2]) for k, v in A.CALGILAR.items()}, gorevler={k: dict(ad=t(v[0]), aciklama=t(v[1]), turler=v[6]) for k, v in A.GOREVLER.items()})

class Isleyici(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def gonder(self, kod, govde, tur="application/octet-stream", **ek):
        self.send_response(kod); self.send_header("Content-Type", tur); self.send_header("Content-Length", str(len(govde))); self.send_header("Cache-Control", "no-store")
        for k, v in ek.items(): self.send_header(k.replace("_", "-"), v)
        self.end_headers()
        if self.command != "HEAD": self.wfile.write(govde)
    def js(self, v, kod=200): self.gonder(kod, json.dumps(v, ensure_ascii=False).encode(), "application/json; charset=utf-8")
    def izinli(self):                                                                        # başka bir internet sayfası bu programı kullanamasın
        ev = (f"127.0.0.1:{PORT}", f"localhost:{PORT}"); o = self.headers.get("Origin")
        return self.headers.get("Host") in ev and (not o or o in [f"http://{e}" for e in ev])
    def yap(self, f):
        self.t = L.ceviren(self.headers.get("X-Dil") or "en")
        try:
            if not self.izinli(): return self.js({"hata": "izin yok"}, 403)
            f()
        except Hata as e: self.js({"hata": self.t(e.m, *e.d)}, 400)
        except (ConnectionError, TimeoutError): pass
        except Exception as e: traceback.print_exc(); self.js({"hata": self.t("Beklenmeyen bir hata oldu: {0}", e)}, 500)
    def do_GET(self): self.yap(self.al)
    def do_POST(self): self.yap(self.ver)
    def al(self):
        y = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
        if y == "/api/nabiz": NABIZ[0] = time.time(); KAPAT[0] = 0.; return self.js({"tamam": 1})
        if y == "/api/tanim": return self.js(tanim(self.headers.get("X-Dil") or "en"))
        if y == "/api/liste": return self.js([dict(k, ozet=L.ozet(k["ozet"], self.t)) for k in liste()])
        if y == "/api/isler":
            with KILIT: return self.js([dict(id=i["id"], ad=i["ad"], hava=i["hava"], durum=i["durum"], p=i["p"], m=self.t(i["m"], *i.get("d", ()))) for i in ISLER.values()])
        if y.startswith("/api/parca/"): k = oku(y[11:]); return self.js(dict(k, ozet=L.ozet(k["ozet"], self.t)))
        if y.startswith("/api/ses/"):
            f = yol(y[9:], ".flac")
            if not os.path.isfile(f): raise Hata("Ses dosyası bulunamadı.")
            n = os.path.getsize(f); r = re.fullmatch(r"bytes=(\d*)-(\d*)", self.headers.get("Range") or "")
            with open(f, "rb") as d:
                if not r or not (r[1] or r[2]): return self.gonder(200, d.read(), "audio/flac", Accept_Ranges="bytes")
                a = int(r[1]) if r[1] else max(0, n - int(r[2])); b = min(n - 1, int(r[2])) if r[1] and r[2] else n - 1
                if a > b: return self.gonder(416, b"", Content_Range=f"bytes */{n}")
                d.seek(a); return self.gonder(206, d.read(b - a + 1), "audio/flac", Accept_Ranges="bytes", Content_Range=f"bytes {a}-{b}/{n}")
        f = os.path.normpath(os.path.join(ARAYUZ, "index.html" if y == "/" else y.lstrip("/")))
        if not f.startswith(ARAYUZ + os.sep) or not os.path.isfile(f): return self.gonder(404, b"yok", "text/plain")
        self.gonder(200, open(f, "rb").read(), TUR.get(os.path.splitext(f)[1], "application/octet-stream"))
    def ver(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > 2_000_000: raise Hata("İstek çok büyük.")
        g = json.loads(self.rfile.read(n) or b"{}"); y = self.path
        if y == "/api/kapat": KAPAT[0] = time.time(); return self.js({"tamam": 1})
        if y == "/api/bestele":
            yeni = []; koru = g.get("koru") or {}; eski = g.get("tohum") or {}; mev = [k["ad"] for k in liste()] + [i["ad"] for i in ISLER.values()]
            for _ in range(max(1, min(4, int(g.get("adet") or 1)))):
                t = {k: (int(eski[k]) if koru.get(k) and eski.get(k) else random.randrange(1, 2 ** 31)) for k in ("akor", "ezgi", "ritim", "calgi")}
                ist = A.tamamla(dict(g, tohum=t)); ha = self.t(A.HAVALAR[ist["hava"]]["ad"]); s = 1
                while f"{ha} {s}" in mev: s += 1
                i = dict(id=uuid.uuid4().hex[:12], ad=f"{ha} {s}", hava=ist["hava"], durum="sirada", p=0, m="Sırada bekliyor", ist=ist); mev.append(i["ad"]); yeni.append(i["id"])
                with KILIT:
                    for k in [k for k, v in ISLER.items() if v["durum"] in ("bitti", "iptal", "hata")][:-8]: ISLER.pop(k)
                    ISLER[i["id"]] = i
                KUYRUK.put(i)
            return self.js({"isler": yeni})
        id = g.get("id", "")
        if y == "/api/iptal":
            i = ISLER.get(id)
            if i and i["durum"] == "sirada": i["iptal"] = True; i["durum"] = "iptal"
            return self.js({"tamam": 1})
        if y == "/api/duzelt":
            k = oku(id)
            if "ad" in g: k["ad"] = str(g["ad"]).strip()[:80] or k["ad"]
            if "begeni" in g: k["begeni"] = bool(g["begeni"])
            yaz(k); return self.js({"tamam": 1})
        if y == "/api/sil":
            oku(id)
            for u in (".json", ".flac"):
                if os.path.exists(yol(id, u)): os.remove(yol(id, u))
            return self.js({"tamam": 1})
        if y == "/api/kaydet": return self.js({"yol": disa(id, g.get("bicim"), self.t)})
        if y == "/api/klasor":
            os.makedirs(CIKTI, exist_ok=True)
            if sys.platform == "win32": os.startfile(CIKTI)
            else: subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", CIKTI])
            return self.js({"tamam": 1})
        self.gonder(404, b"yok", "text/plain")

class Sunucu(ThreadingHTTPServer):
    daemon_threads = True; allow_reuse_address = sys.platform != "win32"                       # Windows'ta dolu kapıya ikinci kez oturmasın
    def handle_error(self, *a):
        if not isinstance(sys.exc_info()[1], (ConnectionError, TimeoutError)): super().handle_error(*a)

def pencere():
    ad = [os.path.expandvars(p) for p in (r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe", r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe", r"%ProgramFiles%\Google\Chrome\Application\chrome.exe", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge")]
    ad += [y for y in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "microsoft-edge")) if y]
    e = next((p for p in ad if os.path.isfile(p)), None)
    if not e: import webbrowser; webbrowser.open(ADRES); return None
    return subprocess.Popen([e, f"--app={ADRES}", f"--user-data-dir={os.path.join(EV, 'window')}", "--no-first-run", "--no-default-browser-check", "--disable-sync", "--disable-background-networking", "--disable-component-update", "--disable-features=Translate,msImplicitSignin,msEdgeSyncConsent", "--autoplay-policy=no-user-gesture-required", "--start-maximized"])
def main():
    global PORT, ADRES
    for p in range(PORT, PORT + 20):                                                           # kapıyı başka bir program kullanıyorsa sıradakini dene
        PORT = p; ADRES = f"http://127.0.0.1:{p}/"
        try:
            with urllib.request.urlopen(ADRES + "api/nabiz", timeout=1) as r:
                if json.load(r) == {"tamam": 1}: pencere(); return                             # Kavis zaten açık
        except (OSError, ValueError): pass
        try: s = Sunucu(("127.0.0.1", p), Isleyici); break
        except OSError: continue
    else: raise SystemExit("Boş kapı bulunamadı / no free port")
    threading.Thread(target=s.serve_forever, daemon=True).start(); threading.Thread(target=isci, daemon=True).start()
    if "--server-only" in sys.argv:
        while True: time.sleep(3600)
    p = pencere(); bas = time.time()
    while True:
        time.sleep(1); t = time.time(); mesgul = any(i["durum"] in ("sirada", "calisiyor") for i in list(ISLER.values()))
        if p is not None and p.poll() is not None:
            if t - bas < 8: p = None
            else: break
        if KAPAT[0] and t - KAPAT[0] > 6: break
        if NABIZ[0] and t - NABIZ[0] > 300 and not mesgul: break
if __name__ == "__main__": main()
