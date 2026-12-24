# Programı baştan sona dener: aç, bestele, dinle, dört biçimde kaydet, sil. Kullanım: python testler/sunucu_sina.py [Kavis.exe]
import json, os, subprocess, sys, tempfile, time, urllib.request, urllib.error
import soundfile as sf
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); komut = sys.argv[1:] or [sys.executable, os.path.join(K, "kavis.py")]
T = tempfile.mkdtemp(prefix="kavis"); PORT = os.environ.get("SINA_PORT", "8831"); U = f"http://127.0.0.1:{PORT}/"
p = subprocess.Popen(komut + ["--server-only"], env={**os.environ, "KAVIS_PORT": PORT, "KAVIS_DATA": T + "/veri", "KAVIS_EXPORT": T + "/cikti", "PYTHONUTF8": "1"})
def api(y, g=None, dil="en", **b):
    r = urllib.request.Request(U + "api/" + y, json.dumps(g).encode() if g is not None else None, {"X-Dil": dil, **b})
    try:
        with urllib.request.urlopen(r, timeout=120) as c: v = c.read(); return c.status, (json.loads(v) if "json" in c.headers["Content-Type"] else v)
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read() or b"{}")
def tamam(ad, k, ek=""):
    print("  ok  " if k else "HATA  ", ad, ek, flush=True)
    if not k: raise SystemExit(1)
try:
    for _ in range(240):
        try: api("nabiz"); break
        except OSError: time.sleep(.25)
    en, tr = api("tanim")[1], api("tanim", dil="tr")[1]; tamam("tanım iki dilde", en["havalar"]["gizem"]["ad"] == "Mystery" and tr["havalar"]["gizem"]["ad"] == "Gizem", f"{len(en['havalar'])} hava, {len(en['ayarlar'])} ayar, {len(en['calgilar'])} çalgı")
    t = time.time(); kac = api("bestele", {"hava": "gizem", "sure": 20, "adet": 2})[1]["isler"]
    while any(i["durum"] in ("sirada", "calisiyor") for i in api("isler")[1]): time.sleep(.3)
    l = api("liste")[1]; tamam("2 müzik", len(l) == 2 and {k["ad"] for k in l} == {"Mystery 1", "Mystery 2"}, f"{time.time() - t:.0f} sn, {l[0]['ozet']['ton']}, {l[0]['olcu']}")
    s, x = api("ses/" + kac[0], Range="bytes=0-3"); tamam("ses parça parça okunuyor", s == 206 and x == b"fLaC"); s, x = api("bestele", {"hava": "gizem", "sure": 10, "gorevler": {g: {"durum": "kapali"} for g in en["gorevler"]}}); time.sleep(2)
    tamam("boş istek anlaşılır hata veriyor", any(i["durum"] == "hata" and i["m"].startswith("Nothing") for i in api("isler")[1]))
    for b in ("wav", "mp3", "midi", "kanallar"):
        y = api("kaydet", {"id": kac[0], "bicim": b})[1]["yol"]; d = [os.path.join(y, f) for f in os.listdir(y)] if os.path.isdir(y) else [y]
        tamam("kaydet " + b, len(d) > (2 if b == "kanallar" else 0) and all((open(f, "rb").read(4) == b"MThd") if b == "midi" else abs(sf.info(f).duration - 20) < .1 for f in d), ", ".join(map(os.path.basename, d)))
    tamam("yabancı site engelli", api("liste", Origin="https://ornek.example")[0] == 403); tamam("silme", api("sil", {"id": kac[0]})[0] == 200 and len(api("liste")[1]) == 1)
finally: p.kill(); p.wait()
