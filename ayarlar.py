# -*- coding: utf-8 -*-
"""Bütün ayarlar, çalgılar ve havalar tek yerde. Arayüz bu listeden kendini kurar."""

# ---------------------------------------------------------------- çalgılar
# aile, ad, tür(uzun/kisa/vurmali), alt-üst MIDI sınırı, pan, bırakma sn, GM programı
CALGILAR = {
 "piyano": ("Tuşlular", "Piyano", "kisa", 26, 96, -.15, .9, 0), "fm_piyano": ("Tuşlular", "Elektrikli piyano", "kisa", 28, 92, .15, .6, 5),
 "klavsen": ("Tuşlular", "Klavsen", "kisa", 32, 82, .2, .35, 6), "lavta": ("Tuşlular", "Lavta sesli klavsen", "kisa", 36, 84, .25, .6, 24),
 "kilise_orgu": ("Tuşlular", "Kilise orgu", "uzun", 36, 94, 0, .8, 19), "org_pedali": ("Tuşlular", "Org pedalı (pes)", "uzun", 30, 64, 0, .9, 19),
 "ronesans_orgu": ("Tuşlular", "Rönesans orgu", "uzun", 36, 87, -.1, .5, 20),
 "arp": ("Telliler", "Arp", "kisa", 28, 100, .35, 1.3, 46), "psalter": ("Telliler", "Psalter (telli)", "kisa", 68, 91, -.3, 1.2, 15),
 "yayli_psalter": ("Telliler", "Yaylı psalter", "uzun", 68, 91, -.3, .8, 110),
 "keman": ("Yaylılar", "Kemanlar", "uzun", 55, 88, -.4, .55, 48), "viyola": ("Yaylılar", "Viyolalar", "uzun", 48, 84, .15, .55, 48),
 "cello": ("Yaylılar", "Çellolar", "uzun", 36, 76, .4, .6, 48), "kontrbas": ("Yaylılar", "Kontrbas", "uzun", 28, 58, .3, .6, 43),
 "kontrbas_duz": ("Yaylılar", "Kontrbas (titreşimsiz)", "uzun", 28, 58, .1, .9, 43),
 "keman_titrek": ("Yaylılar", "Kemanlar, titrek yay", "uzun", 55, 88, -.4, .5, 44), "viyola_titrek": ("Yaylılar", "Viyolalar, titrek yay", "uzun", 48, 86, .15, .5, 44),
 "cello_titrek": ("Yaylılar", "Çellolar, titrek yay", "uzun", 36, 76, .4, .5, 44),
 "cello_pizz": ("Yaylılar", "Çellolar, parmakla", "kisa", 36, 77, .35, .35, 45), "cello_kisa": ("Yaylılar", "Çellolar, kısa yay", "kisa", 36, 77, .35, .2, 48),
 "kontrbas_pizz": ("Yaylılar", "Kontrbas, parmakla", "kisa", 28, 59, .2, .5, 32), "kontrbas_kisa": ("Yaylılar", "Kontrbas, kısa yay", "kisa", 28, 59, .2, .25, 43),
 "flut": ("Üflemeliler", "Flüt", "uzun", 60, 94, -.15, .35, 73), "obua": ("Üflemeliler", "Obua", "uzun", 58, 88, .1, .35, 68),
 "klarnet": ("Üflemeliler", "Klarnet", "uzun", 50, 88, -.1, .4, 71), "fagot": ("Üflemeliler", "Fagot", "uzun", 34, 74, .2, .4, 70),
 "blokflut": ("Üflemeliler", "Blokflüt", "uzun", 65, 88, -.2, .35, 74), "blokflut_bas": ("Üflemeliler", "Bas blokflüt", "uzun", 53, 76, .2, .4, 74),
 "korno": ("Bakır üflemeliler", "Korno", "uzun", 34, 76, -.3, .5, 60), "korno_kapali": ("Bakır üflemeliler", "Korno, kapalı", "uzun", 46, 76, -.3, .5, 60),
 "trombon": ("Bakır üflemeliler", "Trombon", "uzun", 34, 65, .3, .5, 57), "tuba": ("Bakır üflemeliler", "Tuba", "uzun", 28, 60, .15, .6, 58),
 "trompet_kapali": ("Bakır üflemeliler", "Trompet, susturuculu", "uzun", 58, 80, .2, .35, 59), "trompet_harmon": ("Bakır üflemeliler", "Trompet, boğuk", "uzun", 58, 80, .2, .4, 59),
 "vibrafon": ("Çan ve metal", "Vibrafon", "kisa", 53, 89, .25, 1.6, 11), "yayli_vibrafon": ("Çan ve metal", "Yayla çalınan vibrafon", "uzun", 55, 90, -.25, 1.4, 92),
 "glockenspiel": ("Çan ve metal", "Glockenspiel", "kisa", 77, 108, .3, 1.4, 9), "boru_can": ("Çan ve metal", "Boru çan", "kisa", 58, 78, -.2, 5., 14),
 "bas_davul": ("Vurmalılar", "Bas davul", "vurmali", 60, 60, 0, 1.5, 36), "buyuk_davul": ("Vurmalılar", "Orkestra davulu", "vurmali", 60, 60, 0, 3., 35),
 "davul_tremolo": ("Vurmalılar", "Davul gürlemesi", "vurmali", 60, 60, 0, 1.2, 35), "cerceve_davul": ("Vurmalılar", "Çerçeve davul", "vurmali", 60, 60, -.15, 1., 41),
 "cerceve_kuru": ("Vurmalılar", "Çerçeve davul, kuru", "vurmali", 60, 60, .15, .6, 43), "kucuk_cerceve": ("Vurmalılar", "Küçük çerçeve davul", "vurmali", 60, 60, .3, .6, 47),
 "timpani_tremolo": ("Vurmalılar", "Timpani gürlemesi", "vurmali", 60, 60, .1, 1.2, 41), "metal_tik": ("Vurmalılar", "Metal tık", "vurmali", 60, 60, -.3, .8, 76),
 "metal_kece": ("Vurmalılar", "Metal, yumuşak tokmak", "vurmali", 60, 60, .3, 1., 77), "ors": ("Vurmalılar", "Örs", "vurmali", 60, 60, .2, 1.5, 53),
 "gong": ("Vurmalılar", "Gong", "vurmali", 60, 60, 0, 6., 52), "zil_vurus": ("Vurmalılar", "Zil", "vurmali", 60, 60, .25, 4., 49),
 "zil_kabarma": ("Vurmalılar", "Zil kabarması", "vurmali", 60, 60, .2, 2., 55), "zil_yay": ("Vurmalılar", "Yayla çalınan zil", "vurmali", 60, 60, -.35, 3., 59),
 "cabasa": ("Vurmalılar", "Kabasa", "vurmali", 60, 60, .35, .3, 69), "cingirak": ("Vurmalılar", "Çıngırak", "vurmali", 60, 60, -.35, .5, 54),
 "ruzgar_cani": ("Vurmalılar", "Rüzgâr çanı", "vurmali", 60, 60, .3, 3., 81),
}
AILELER = ["Yaylılar", "Üflemeliler", "Bakır üflemeliler", "Tuşlular", "Telliler", "Çan ve metal", "Vurmalılar"]

# görev: (ad, açıklama, giriş eşiği, hedef yükseklik LU, yankı payı, alt-üst ses bölgesi, seçilebilen türler)
GOREVLER = {
 "ezgi":     ("Ezgi", "Akılda kalan melodi", .22, 0., .9, (60, 84), ("uzun", "kisa")),
 "karsi":    ("İkinci ezgi", "Ezgiye yavaşça cevap veren ses", .55, -4.5, .9, (50, 72), ("uzun",)),
 "akor":     ("Akorlar", "Arkadaki uzun sesler", .08, -5.5, 1., (48, 74), ("uzun", "kisa")),
 "ostinato": ("Tekrar eden desen", "Müziği yürüten kısa notalar", .3, -5.5, .7, (48, 76), ("kisa",)),
 "bas":      ("Bas", "Pes notalar, yürüyüş", .33, -2.5, .35, (30, 50), ("uzun", "kisa")),
 "zemin":    ("Zemin", "Hiç kesilmeyen pes ses", 0., -3.5, .5, (28, 48), ("uzun",)),
 "doku":     ("Doku", "İnce, yüksek, havada asılı sesler", .12, -10., 1.2, (68, 88), ("uzun", "vurmali")),
 "nabiz":    ("Nabız", "Davul ve tıkırtı", .3, -5., .55, None, ("vurmali",)),
 "vurus":    ("Büyük vuruşlar", "Dönüm noktalarındaki ağır darbeler", .38, -3., 1., None, ("vurmali", "kisa")),
}

DIZILER = {
 "major": ("Majör (aydınlık)", [0, 2, 4, 5, 7, 9, 11]), "lidyen": ("Lidyen (rüya gibi)", [0, 2, 4, 6, 7, 9, 11]), "miksolidyen": ("Miksolidyen (halk ezgisi)", [0, 2, 4, 5, 7, 9, 10]),
 "minor": ("Minör (ağırbaşlı)", [0, 2, 3, 5, 7, 8, 10]), "dorian": ("Dor (eski, serin)", [0, 2, 3, 5, 7, 9, 10]), "armonik": ("Armonik minör (dramatik)", [0, 2, 3, 5, 7, 8, 11]),
 "frigyen": ("Frigyen (karanlık)", [0, 1, 3, 5, 7, 8, 10]), "hicaz": ("Hicaz benzeri (doğulu)", [0, 1, 4, 5, 7, 8, 10]), "lokrian": ("Lokriyen (huzursuz)", [0, 1, 3, 5, 6, 8, 10]),
 "tamton": ("Tam ton (belirsiz)", [0, 2, 4, 6, 8, 10]), "pentatonik": ("Beş ses (yalın)", [0, 3, 5, 7, 10]),
}
KOKLER = ["Do", "Do♯", "Re", "Mi♭", "Mi", "Fa", "Fa♯", "Sol", "La♭", "La", "Si♭", "Si"]

GRUPLAR = [("genel", "Genel"), ("yapi", "Akış"), ("ton", "Ton ve akor"), ("ezgi", "Ezgi"), ("ritim", "Ritim"), ("calgi", "Çalgılar"), ("ses", "Ses ve oda")]

def K(id, g, ad, a, u, v, adim=1, birim="", acik="", uc=("", ""), ara=""):
    return dict(id=id, grup=g, ad=ad, tur="kaydirac", alt=a, ust=u, varsayilan=v, adim=adim, birim=birim, aciklama=acik, uclar=uc, ara=ara)
def S(id, g, ad, sec, v, acik="", ara=""):
    return dict(id=id, grup=g, ad=ad, tur="secim", secenekler=sec, varsayilan=v, aciklama=acik, ara=ara)
def A(id, g, ad, v, acik="", ara=""):
    return dict(id=id, grup=g, ad=ad, tur="acik", varsayilan=v, aciklama=acik, ara=ara)

AYARLAR = [
 K("tempo", "genel", "Hız", 40, 170, 80, 1, "vuruş/dk", "Dakikadaki vuruş sayısı", ("ağır", "hızlı"), "tempo bpm yavaş"),
 S("olcu", "genel", "Ölçü", [["4/4", "4/4 (düz)"], ["3/4", "3/4 (vals)"], ["6/8", "6/8 (sallanan)"], ["5/4", "5/4 (aksak)"], ["7/8", "7/8 (aksak, hızlı)"]], "4/4", "Bir ölçüde kaç vuruş olduğu", "ritim zaman"),
 K("insan", "genel", "İnsan eli", 0, 100, 45, 1, "%", "Notaların zamanı ve gücü hafifçe oynar", ("makine gibi", "serbest"), "humanize canlı"),
 K("yogunluk", "genel", "Doluluk", 0, 100, 50, 1, "%", "Aynı anda çalan görev sayısı", ("seyrek", "dolu"), "katman kalabalık"),
 K("giris", "genel", "Yumuşak başlangıç", 0, 15, 1, .5, "sn", "", ("", ""), "fade in"),
 K("cikis", "genel", "Yumuşak bitiş", 0, 20, 4, .5, "sn", "", ("", ""), "fade out"),
 A("dongu", "genel", "Kesintisiz tekrar", False, "Sonu başına bağlanır, art arda çalınabilir", "loop döngü"),

 S("bolum", "yapi", "Bölüm uzunluğu", [["0", "Kendisi seçsin"], ["4", "4 ölçü"], ["8", "8 ölçü"], ["16", "16 ölçü"]], "0", "Müziğin ne sıklıkla değişeceği", "yapı section"),
 K("degisim", "yapi", "Bölümler arası fark", 0, 100, 50, 1, "%", "Yeni bölümde akorların ve ezginin ne kadar değişeceği", ("hep aynı", "hep yeni"), "çeşit"),
 K("nefes", "yapi", "Nefes payı", 0, 100, 40, 1, "%", "Bazı görevler ara ara susar, müzik hafifler", ("hiç susmaz", "sık susar"), "boşluk sessizlik"),
 K("gecis", "yapi", "Geçiş vurgusu", 0, 100, 40, 1, "%", "Bölüm başlarında zil kabarması ve büyük vuruş", ("yok", "güçlü"), "riser hit"),
 K("yavaslama", "yapi", "Sonda yavaşlama", 0, 100, 35, 1, "%", "", ("yok", "belirgin"), "ritardando final"),
 S("kapanis", "yapi", "Bitiş", [["cozul", "Huzura kavuşsun"], ["asili", "Havada kalsın"], ["kes", "Birden kesilsin"]], "cozul", "", "son final"),

 S("kok", "ton", "Ana ses", [["oto", "Kendisi seçsin"]] + [[str(i), k] for i, k in enumerate(KOKLER)], "oto", "", "ton nota key"),
 S("dizi", "ton", "Ses dizisi", [[k, v[0]] for k, v in DIZILER.items()], "minor", "Müziğin rengini en çok bu belirler", "makam gam mod majör minör hicaz"),
 K("uyumsuz", "ton", "Tedirginlik", 0, 100, 20, 1, "%", "Kulağı rahatsız eden, gergin akorların payı", ("tatlı", "rahatsız edici"), "gerilim dissonans korku"),
 K("renk", "ton", "Akor zenginliği", 0, 100, 35, 1, "%", "Akorlara eklenen süs sesleri", ("yalın", "renkli"), "yedili caz"),
 S("akor_hizi", "ton", "Akor değişimi", [["4", "4 ölçüde bir"], ["2", "2 ölçüde bir"], ["1", "Her ölçüde"], ["0.5", "Ölçüde iki kez"]], "2", "", "armoni hız"),
 K("pedal", "ton", "Sabit bas", 0, 100, 30, 1, "%", "Akorlar değişse de bas aynı seste kalır", ("bas gezer", "bas sabit"), "pedal drone"),
 A("ton_degis", "ton", "Sona doğru ton yükselsin", False, "Son bölümde her şey bir perde yukarı çıkar", "modülasyon"),

 K("ezgi_miktar", "ezgi", "Ezgi miktarı", 0, 100, 50, 1, "%", "Sıfırda ezgi hiç çalmaz", ("yok", "çok nota"), "melodi"),
 K("ezgi_bosluk", "ezgi", "Cümle araları", 0, 100, 40, 1, "%", "Ezgi cümleleri arasındaki sessizlik", ("ara vermez", "uzun ara"), "melodi boşluk"),
 K("ezgi_tekrar", "ezgi", "Tekrar", 0, 100, 65, 1, "%", "Aynı ezginin geri gelmesi, akılda kalmasını sağlar", ("hep yeni", "hep aynı"), "motif tema"),
 K("ezgi_atlama", "ezgi", "Sıçrama", 0, 100, 30, 1, "%", "Notalar arası mesafe", ("yan yana", "geniş"), "interval"),
 S("ezgi_yer", "ezgi", "Ezginin yeri", [["-1", "Pes"], ["0", "Orta"], ["1", "Tiz"]], "0", "", "register ince kalın"),

 S("nabiz_tur", "ritim", "Nabız türü", [["yok", "Yok"], ["kalp", "Kalp atışı"], ["saat", "Saat tıkırtısı"], ["yuruyus", "Yürüyüş"], ["davul", "Davul deseni"], ["akan", "Akan ritim"]], "yok", "", "davul beat vuruş"),
 K("nabiz_miktar", "ritim", "Nabız sıklığı", 0, 100, 45, 1, "%", "", ("seyrek", "sık"), "davul"),
 S("desen", "ritim", "Desen türü", [["oto", "Kendisi seçsin"], ["kirik", "Kırık akor"], ["zikzak", "Zikzak"], ["tek", "Tek nota"], ["inen", "İnen"], ["cift", "İkili salınım"]], "oto", "Tekrar eden desenin şekli", "arpej ostinato"),
 K("desen_hiz", "ritim", "Desen hızı", 0, 100, 45, 1, "%", "", ("seyrek", "sık"), "arpej ostinato"),
 K("senkop", "ritim", "Aksama", 0, 100, 20, 1, "%", "Vuruşların arasına düşen notalar", ("düz", "aksak"), "senkop groove"),
 K("artis", "ritim", "Çizgiyle sıklaşma", 0, 100, 60, 1, "%", "Çizgi yükseldikçe ritim de sıklaşır", ("sabit", "çok"), "yoğunlaşma"),

 K("yanki", "ses", "Yankı", 0, 100, 40, 1, "%", "", ("kuru", "ıslak"), "reverb"),
 K("oda", "ses", "Oda büyüklüğü", .5, 7, 2.6, .1, "sn", "Yankının sönme süresi", ("oda", "katedral"), "reverb salon"),
 K("parlak", "ses", "Parlaklık", 0, 100, 55, 1, "%", "", ("boğuk", "parlak"), "tiz treble eq"),
 K("sicak", "ses", "Sıcaklık", 0, 100, 50, 1, "%", "", ("ince", "dolgun"), "bas eq"),
 K("genislik", "ses", "Genişlik", 0, 100, 65, 1, "%", "Sağ ve sol kulaklık arasındaki açıklık", ("tek nokta", "geniş"), "stereo"),
 K("konusma", "ses", "Konuşmaya yer aç", 0, 100, 40, 1, "%", "Anlatıcının sesiyle çakışan bölge geri çekilir", ("kapalı", "çok"), "seslendirme anlatıcı ducking"),
 K("dinamik", "ses", "Ses dalgalanması", 0, 100, 60, 1, "%", "Sakin ve güçlü yerler arasındaki fark", ("dümdüz", "geniş"), "kompresör compress"),
 K("ses_duzeyi", "ses", "Bitmiş ses düzeyi", -30, -12, -18, .5, "LUFS", "YouTube tek başına çalan müzikte -14 civarını kullanır", ("kısık", "yüksek"), "loudness"),
]

# ---------------------------------------------------------------- havalar
def H(ad, ozet, etiket, cizgi, g, **a): return dict(ad=ad, ozet=ozet, etiket=etiket, cizgi=cizgi, calgi=g, ayar=a)
Y = lambda *p: [list(x) for x in p]
HAVALAR = {
 "gerilim": H("Gerilim", "Nabız hızlanır, bir şey yaklaşıyor", ["karanlık", "belgesel"], Y((0, .25), (.35, .45), (.7, .8), (.88, .95), (1, .3)),
   dict(zemin=["kontrbas_duz", "org_pedali"], bas=["kontrbas_kisa", "kontrbas_pizz"], akor=["korno_kapali", "trombon", "viyola_titrek"], doku=["keman_titrek", "yayli_vibrafon", "zil_yay"], ostinato=["cello_kisa", "cello_pizz"], ezgi=["korno_kapali"], karsi=["trombon", "fagot"], nabiz=["bas_davul", "metal_tik", "cerceve_kuru"], vurus=["buyuk_davul", "gong"]),
   tempo=92, dizi="frigyen", uyumsuz=62, renk=30, akor_hizi="2", pedal=75, ezgi_miktar=0, nabiz_tur="kalp", nabiz_miktar=50, desen="tek", desen_hiz=60, artis=85, gecis=65, yanki=38, oda=2.8, parlak=45, sicak=60, kapanis="asili", nefes=35, yogunluk=55),
 "gizem": H("Gizem", "Cevapsız bir soru, sis içinde", ["karanlık", "belgesel"], Y((0, .2), (.4, .45), (.65, .35), (.85, .6), (1, .25)),
   dict(zemin=["kontrbas_duz", "org_pedali", "cello"], bas=["kontrbas_pizz"], akor=["viyola", "korno_kapali", "cello"], doku=["yayli_vibrafon", "keman_titrek", "zil_yay"], ostinato=["vibrafon", "arp", "cello_pizz"], ezgi=["klarnet", "vibrafon", "blokflut_bas"], karsi=["fagot", "viyola"], nabiz=["metal_kece", "cerceve_kuru"], vurus=["gong", "boru_can"]),
   tempo=72, dizi="dorian", uyumsuz=42, renk=55, akor_hizi="2", pedal=60, ezgi_miktar=28, ezgi_bosluk=65, ezgi_atlama=45, nabiz_tur="saat", nabiz_miktar=25, desen="zikzak", desen_hiz=35, gecis=35, yanki=55, oda=3.8, parlak=50, kapanis="asili", nefes=55, yogunluk=42),
 "karanlik": H("Karanlık", "Ağır, soğuk, yerin altı", ["karanlık"], Y((0, .3), (.5, .55), (.8, .7), (1, .3)),
   dict(zemin=["kontrbas_duz", "tuba", "org_pedali"], bas=["kontrbas_kisa", "tuba"], akor=["trombon", "tuba", "korno_kapali"], doku=["zil_yay", "viyola_titrek"], ostinato=["cello_kisa"], ezgi=["trombon"], karsi=["korno_kapali"], nabiz=["buyuk_davul", "metal_kece"], vurus=["gong", "buyuk_davul", "timpani_tremolo"]),
   tempo=60, dizi="lokrian", uyumsuz=75, renk=25, akor_hizi="4", pedal=90, ezgi_miktar=0, nabiz_tur="kalp", nabiz_miktar=30, desen="tek", desen_hiz=30, gecis=60, yanki=50, oda=4.2, parlak=32, sicak=68, kapanis="asili", nefes=40, yogunluk=45),
 "korku": H("Korku", "Tekinsiz sesler, ani darbeler", ["karanlık"], Y((0, .15), (.45, .35), (.6, .2), (.8, .9), (.86, .15), (1, .3)),
   dict(zemin=["kontrbas_duz", "org_pedali"], bas=["kontrbas_kisa"], akor=["viyola_titrek", "cello_titrek"], doku=["keman_titrek", "yayli_vibrafon", "zil_yay"], ostinato=["cello_kisa", "psalter"], ezgi=["glockenspiel", "yayli_psalter"], karsi=["cello_titrek"], nabiz=["bas_davul", "ors"], vurus=["buyuk_davul", "gong", "ors"]),
   tempo=66, dizi="lokrian", uyumsuz=95, renk=20, akor_hizi="4", pedal=70, ezgi_miktar=12, ezgi_bosluk=85, ezgi_yer="1", nabiz_tur="kalp", nabiz_miktar=20, desen="cift", desen_hiz=40, gecis=85, yanki=58, oda=4.5, parlak=62, kapanis="kes", cikis=1, nefes=70, yogunluk=38, dinamik=90),
 "sorusturma": H("Soruşturma", "İpuçları birleşiyor, akıl çalışıyor", ["belgesel", "karanlık"], Y((0, .3), (.3, .45), (.6, .6), (.85, .75), (1, .4)),
   dict(zemin=["cello", "kontrbas"], bas=["kontrbas_pizz"], akor=["viyola", "cello", "korno_kapali"], doku=["keman_titrek", "yayli_vibrafon"], ostinato=["cello_pizz", "vibrafon", "piyano"], ezgi=["klarnet", "fagot", "trompet_harmon"], karsi=["fagot", "viyola"], nabiz=["cabasa", "metal_tik", "cerceve_kuru"], vurus=["buyuk_davul", "zil_vurus"]),
   tempo=98, dizi="dorian", uyumsuz=28, renk=50, akor_hizi="2", pedal=50, ezgi_miktar=25, ezgi_bosluk=65, nabiz_tur="saat", nabiz_miktar=50, desen="zikzak", desen_hiz=55, senkop=35, gecis=35, yanki=28, oda=1.8, parlak=58, yogunluk=52, kapanis="asili"),
 "huzunlu": H("Hüzünlü", "Kayıp, veda, uzak bir anı", ["duygusal"], Y((0, .25), (.4, .5), (.7, .75), (1, .2)),
   dict(zemin=["cello", "kontrbas"], bas=["kontrbas"], akor=["viyola", "cello", "keman"], doku=["keman", "yayli_vibrafon"], ostinato=["piyano", "arp"], ezgi=["cello", "obua", "piyano", "klarnet"], karsi=["viyola", "korno"], nabiz=["buyuk_davul"], vurus=["zil_vurus", "buyuk_davul"]),
   tempo=66, dizi="minor", uyumsuz=8, renk=45, akor_hizi="1", pedal=15, ezgi_miktar=50, ezgi_bosluk=40, ezgi_atlama=35, nabiz_tur="yok", desen="kirik", desen_hiz=38, gecis=15, yanki=48, oda=3.2, parlak=48, yogunluk=48, yavaslama=70, insan=65),
 "sakin": H("Sakin", "Dingin, geniş, acelesi yok", ["duygusal", "günlük"], Y((0, .25), (.5, .45), (1, .25)),
   dict(zemin=["cello", "ronesans_orgu"], bas=["kontrbas"], akor=["viyola", "cello", "ronesans_orgu"], doku=["yayli_vibrafon", "keman", "ruzgar_cani"], ostinato=["arp", "fm_piyano", "vibrafon", "piyano"], ezgi=["flut", "piyano", "klarnet", "vibrafon"], karsi=["viyola", "klarnet"], nabiz=["cabasa"], vurus=["zil_vurus", "ruzgar_cani"]),
   tempo=70, dizi="lidyen", uyumsuz=0, renk=60, akor_hizi="2", pedal=35, ezgi_miktar=30, ezgi_bosluk=60, nabiz_tur="yok", desen="kirik", desen_hiz=35, gecis=12, yanki=52, oda=3.4, parlak=52, yogunluk=38, yavaslama=55, insan=60, artis=25),
 "umutlu": H("Umutlu", "Yeniden başlamak, ışığa çıkmak", ["duygusal", "günlük"], Y((0, .25), (.35, .45), (.75, .9), (1, .5)),
   dict(zemin=["cello", "kontrbas"], bas=["kontrbas_pizz", "kontrbas"], akor=["viyola", "cello", "keman"], doku=["keman"], ostinato=["piyano", "arp", "cello_pizz"], ezgi=["keman", "piyano", "flut", "korno"], karsi=["korno", "cello"], nabiz=["bas_davul", "cabasa", "cerceve_davul"], vurus=["zil_vurus", "buyuk_davul"]),
   tempo=100, dizi="major", uyumsuz=0, renk=40, akor_hizi="1", pedal=25, ezgi_miktar=48, ezgi_bosluk=35, nabiz_tur="davul", nabiz_miktar=40, desen="kirik", desen_hiz=55, gecis=50, yanki=38, oda=2.4, parlak=62, yogunluk=58, yavaslama=30),
 "nostalji": H("Nostalji", "Eski fotoğraflar, çocukluk evi", ["duygusal", "belgesel"], Y((0, .3), (.45, .55), (.75, .6), (1, .3)),
   dict(zemin=["cello"], bas=["kontrbas_pizz"], akor=["viyola", "cello", "klarnet"], doku=["keman", "ruzgar_cani"], ostinato=["fm_piyano", "lavta", "arp", "piyano"], ezgi=["klarnet", "flut", "vibrafon", "blokflut"], karsi=["fagot", "cello"], nabiz=["cabasa"], vurus=["zil_vurus"]),
   tempo=84, olcu="3/4", dizi="miksolidyen", uyumsuz=4, renk=62, akor_hizi="1", pedal=15, ezgi_miktar=48, ezgi_bosluk=40, nabiz_tur="akan", nabiz_miktar=20, desen="kirik", desen_hiz=40, gecis=10, yanki=32, oda=1.8, parlak=44, sicak=62, yogunluk=46, insan=70, yavaslama=55),
 "destansi": H("Destansı", "Büyük olay, geniş perde", ["büyük"], Y((0, .3), (.3, .5), (.55, .7), (.85, 1), (1, .7)),
   dict(zemin=["kontrbas", "tuba"], bas=["kontrbas_kisa", "tuba"], akor=["korno", "trombon", "viyola", "keman"], doku=["keman_titrek"], ostinato=["cello_kisa"], ezgi=["korno", "keman", "trompet_kapali"], karsi=["trombon", "cello"], nabiz=["bas_davul", "cerceve_davul", "buyuk_davul"], vurus=["buyuk_davul", "gong", "zil_vurus", "timpani_tremolo"]),
   tempo=112, dizi="minor", uyumsuz=8, renk=18, akor_hizi="1", pedal=25, ezgi_miktar=45, ezgi_bosluk=30, nabiz_tur="davul", nabiz_miktar=65, desen="tek", desen_hiz=70, gecis=90, yanki=42, oda=3.2, parlak=64, sicak=62, yogunluk=78, yavaslama=25, nefes=20, konusma=25),
 "tarihi": H("Tarihî", "Taş avlu, el yazması, mum ışığı", ["belgesel"], Y((0, .3), (.4, .5), (.75, .7), (1, .35)),
   dict(zemin=["ronesans_orgu", "org_pedali"], bas=["blokflut_bas", "cello"], akor=["ronesans_orgu", "viyola"], doku=["yayli_psalter"], ostinato=["lavta", "klavsen", "psalter"], ezgi=["blokflut", "yayli_psalter", "obua"], karsi=["blokflut_bas", "viyola"], nabiz=["cerceve_davul", "kucuk_cerceve", "cingirak"], vurus=["boru_can", "buyuk_davul"]),
   tempo=88, olcu="3/4", dizi="dorian", uyumsuz=3, renk=8, akor_hizi="1", pedal=45, ezgi_miktar=52, ezgi_bosluk=30, nabiz_tur="davul", nabiz_miktar=32, desen="kirik", desen_hiz=48, gecis=22, yanki=46, oda=3.4, parlak=52, yogunluk=50),
 "dogulu": H("Doğu esintisi", "Kervan yolu, dar sokaklar", ["belgesel"], Y((0, .3), (.4, .5), (.75, .8), (1, .4)),
   dict(zemin=["cello", "kontrbas_duz"], bas=["kontrbas_pizz"], akor=["viyola", "cello"], doku=["yayli_psalter", "keman_titrek"], ostinato=["lavta", "cello_pizz", "psalter"], ezgi=["klarnet", "obua", "yayli_psalter"], karsi=["cello", "blokflut_bas"], nabiz=["cerceve_davul", "kucuk_cerceve", "cingirak"], vurus=["buyuk_davul", "gong"]),
   tempo=96, dizi="hicaz", uyumsuz=5, renk=8, akor_hizi="2", pedal=30, ezgi_miktar=58, ezgi_bosluk=30, ezgi_atlama=15, nabiz_tur="davul", nabiz_miktar=50, desen="cift", desen_hiz=52, senkop=45, gecis=25, yanki=34, oda=2.2, parlak=55, yogunluk=54),
 "bilim": H("Bilim ve uzay", "Merak, ölçek, uçsuz bucaksız", ["belgesel"], Y((0, .2), (.35, .45), (.7, .75), (1, .35)),
   dict(zemin=["kilise_orgu", "org_pedali", "cello"], bas=["org_pedali", "kontrbas"], akor=["kilise_orgu", "viyola", "keman"], doku=["yayli_vibrafon", "keman_titrek"], ostinato=["fm_piyano", "vibrafon", "glockenspiel", "piyano"], ezgi=["yayli_vibrafon", "korno", "flut"], karsi=["korno", "cello"], nabiz=["metal_kece", "cabasa"], vurus=["buyuk_davul", "zil_vurus"]),
   tempo=104, dizi="lidyen", uyumsuz=4, renk=55, akor_hizi="2", pedal=50, ezgi_miktar=22, ezgi_bosluk=60, nabiz_tur="saat", nabiz_miktar=30, desen="zikzak", desen_hiz=62, gecis=35, yanki=56, oda=4.6, parlak=62, genislik=85, yogunluk=52, insan=25),
 "oyuncu": H("Oyuncu", "Hafif, muzip, gülümseten", ["günlük"], Y((0, .4), (.5, .6), (.8, .75), (1, .6)),
   dict(zemin=["fagot"], bas=["kontrbas_pizz"], akor=["klarnet", "viyola"], doku=["keman"], ostinato=["cello_pizz", "klavsen", "glockenspiel", "piyano"], ezgi=["fagot", "klarnet", "flut", "trompet_kapali"], karsi=["klarnet", "fagot"], nabiz=["cabasa", "kucuk_cerceve", "cingirak"], vurus=["zil_vurus", "cerceve_davul"]),
   tempo=126, dizi="major", uyumsuz=6, renk=25, akor_hizi="1", pedal=5, ezgi_miktar=66, ezgi_bosluk=35, ezgi_atlama=55, nabiz_tur="akan", nabiz_miktar=45, desen="cift", desen_hiz=45, senkop=50, gecis=20, yanki=16, oda=1.1, parlak=64, yogunluk=52, yavaslama=10, nefes=50, cikis=1),
}
for _h in HAVALAR.values():                       # yanlış yazılmış ya da kaldırılmış çalgı kalmasın
    for _g, _l in _h["calgi"].items(): _h["calgi"][_g] = [c for c in _l if c in CALGILAR]

def varsayilan(hava):
    a = {x["id"]: x["varsayilan"] for x in AYARLAR}; a.update(HAVALAR[hava]["ayar"]); return a

def tamamla(istek):
    """Arayüzden gelen eksik/bozuk isteği güvenli hale getirir."""
    hava = istek.get("hava") if istek.get("hava") in HAVALAR else "gerilim"
    a = varsayilan(hava); gelen = istek.get("ayar") or {}
    for x in AYARLAR:
        v = gelen.get(x["id"], a[x["id"]])
        if x["tur"] == "kaydirac":
            try: v = min(x["ust"], max(x["alt"], float(v)))
            except (TypeError, ValueError): v = a[x["id"]]
        elif x["tur"] == "secim": v = str(v) if str(v) in [s[0] for s in x["secenekler"]] else a[x["id"]]
        else: v = bool(v)
        a[x["id"]] = v
    sure = min(600., max(10., float(istek.get("sure") or 60)))
    ciz = [(min(1., max(0., float(p[0]))), min(1., max(0., float(p[1])))) for p in (istek.get("cizgi") or HAVALAR[hava]["cizgi"])]
    ciz.sort(); ciz = ciz or [(0., .5)]
    olay = [dict(t=min(sure, max(0., float(o["t"]))), tur=o["tur"], sn=min(15., max(.3, float(o.get("sn", 1.5))))) for o in (istek.get("olaylar") or []) if o.get("tur") in ("vurus", "sus", "kabarma")]
    gor = {}
    for g, m in GOREVLER.items():
        r = (istek.get("gorevler") or {}).get(g) or {}
        gor[g] = dict(durum=r.get("durum") if r.get("durum") in ("oto", "hep", "kapali") else "oto", db=min(12., max(-24., float(r.get("db") or 0))),
                      calgi=[c for c in (r.get("calgi") or []) if c in CALGILAR and CALGILAR[c][2] in m[6]])
    yasak = [c for c in (istek.get("yasak") or []) if c in CALGILAR]
    return dict(hava=hava, sure=sure, ayar=a, cizgi=ciz, olaylar=sorted(olay, key=lambda o: o["t"]), gorevler=gor, yasak=yasak,
                tohum={k: int((istek.get("tohum") or {}).get(k) or 0) for k in ("akor", "ezgi", "ritim", "calgi")})
