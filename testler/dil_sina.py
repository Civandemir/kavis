# Her Türkçe metnin her dilde karşılığı var mı? / Does every source string have a translation?
import os, re, sys; K = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, K)
import ayarlar as A, dil as L
ara = set()
def topla(x):
    if isinstance(x, str): ara.add(x)
    elif isinstance(x, (list, tuple)): [topla(v) for v in x]
for x in A.AYARLAR: topla([x["ad"], x["birim"] if "birim" in x else "", x["aciklama"], x["ara"], x.get("uclar", ()), [s[1] for s in x.get("secenekler", [])]])
for v in A.HAVALAR.values(): topla([v["ad"], v["ozet"], v["etiket"]])
for v in A.CALGILAR.values(): topla(v[:2])
for v in A.GOREVLER.values(): topla(v[:2])
topla([v[0] for v in A.DIZILER.values()] + A.KOKLER + A.AILELER + [g[1] for g in A.GRUPLAR])
oku = lambda d: open(os.path.join(K, d), encoding="utf-8").read(); js, py, ht = oku("arayuz/uygulama.js"), oku("kavis.py") + oku("calgi.py"), oku("arayuz/index.html")
metin = lambda s: re.findall(r'"((?:[^"\\\n])*)"', s); TURKCE = re.compile("[çğıöşüâîÇĞİÖŞÜ“]")
teknik = {"PCM_24", "begeni", "hava", "INPUT", "SELECT", "SCRIPT", "Enter", "Space", "Delete", "POST", "Content-Type", "X-Dil", "Failed to fetch", "ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "English", "Kavis", "Türkçe", "LUFS", "0:00", ""}
ara |= {a for a in metin(js) if TURKCE.search(a) or re.match("[A-Z][a-zA-Z ]", a)} | {a for m in re.findall(r"\bt\(([^()]*)", js) for a in metin(m)} | {k for k in re.findall(r'"([^"]+)":\[\[', js)}
ara |= {a for a in metin(re.sub(r'""".*?"""', "", py, flags=re.S)) if TURKCE.search(a)} | {a for m in re.findall(r"(?:\bt|Hata|ilerle\([^\"]*)\(?([^()]*)", py) for a in metin(m) if re.match("[A-Z]", a)}
ara |= {x.strip() for x in re.findall(r">([^<>]+)<", ht)} | set(re.findall(r'(?:aria-label|placeholder|title)="([^"]+)"', ht)) | set(re.findall(r'“\{0\}” [^"]+', oku("dil.py").split("DILLER")[0]))
for m in re.findall(r'"“\{.*?\}” (.+?)"', oku("beste.py")): ara.add("“{0}” " + m)
ara -= teknik | {a for a in ara if a.startswith(("Program yanıt vermiyor", "Kavis is", "Boş kapı", "{“"))}
kot = 0
for d, s in L.DILLER.items():
    if d == "tr": continue
    e = sorted(a for a in ara if a not in s and re.search(r"[^\W\d]", a)); y = [k for k, v in s.items() if set(re.findall(r"\{\d\}", k)) != set(re.findall(r"\{\d\}", v))]
    print(f"{d}: {len(ara)} metin, eksik {len(e)}, yer tutucusu bozuk {len(y)}", *e, *y, sep="\n  "); kot += len(e) + len(y)
    print("  kullanılmayan:", [k for k in s if k not in ara][:20])
sys.exit(1 if kot else 0)
