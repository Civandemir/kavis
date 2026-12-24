# -*- coding: utf-8 -*-
"""Dil katmanı. Programın asıl metinleri Türkçedir; başka bir dil, Türkçe metni o dildeki karşılığına bağlayan bir sözlüktür.
Language layer: the source strings are Turkish, and a language is a dictionary from the Turkish string to its translation.
To add a language, copy EN, translate the right-hand side and register it in DILLER. testler/dil_sina.py finds missing entries."""
import re

EN = {
 # çalgı aileleri / instrument families
 "Tuşlular": "Keys", "Telliler": "Plucked strings", "Yaylılar": "Strings", "Üflemeliler": "Woodwinds", "Bakır üflemeliler": "Brass", "Çan ve metal": "Bells and metal", "Vurmalılar": "Percussion",
 # çalgılar / instruments
 "Piyano": "Piano", "Elektrikli piyano": "Electric piano", "Klavsen": "Harpsichord", "Lavta sesli klavsen": "Harpsichord, lute stop", "Kilise orgu": "Church organ", "Org pedalı (pes)": "Organ pedal (low)", "Rönesans orgu": "Renaissance organ",
 "Arp": "Harp", "Psalter (telli)": "Psaltery, plucked", "Yaylı psalter": "Psaltery, bowed", "Kemanlar": "Violins", "Viyolalar": "Violas", "Çellolar": "Cellos", "Kontrbas": "Double bass", "Kontrbas (titreşimsiz)": "Double bass, no vibrato",
 "Kemanlar, titrek yay": "Violins, tremolo", "Viyolalar, titrek yay": "Violas, tremolo", "Çellolar, titrek yay": "Cellos, tremolo", "Çellolar, parmakla": "Cellos, pizzicato", "Çellolar, kısa yay": "Cellos, short bow",
 "Kontrbas, parmakla": "Double bass, pizzicato", "Kontrbas, kısa yay": "Double bass, short bow", "Flüt": "Flute", "Obua": "Oboe", "Klarnet": "Clarinet", "Fagot": "Bassoon", "Blokflüt": "Recorder", "Bas blokflüt": "Bass recorder",
 "Korno": "French horn", "Korno, kapalı": "French horn, stopped", "Trombon": "Trombone", "Tuba": "Tuba", "Trompet, susturuculu": "Trumpet, straight mute", "Trompet, boğuk": "Trumpet, harmon mute",
 "Vibrafon": "Vibraphone", "Yayla çalınan vibrafon": "Vibraphone, bowed", "Glockenspiel": "Glockenspiel", "Boru çan": "Tubular bells", "Bas davul": "Bass drum", "Orkestra davulu": "Concert bass drum", "Davul gürlemesi": "Bass drum roll",
 "Çerçeve davul": "Frame drum", "Çerçeve davul, kuru": "Frame drum, dry", "Küçük çerçeve davul": "Small frame drum", "Timpani gürlemesi": "Timpani roll", "Metal tık": "Metal tick", "Metal, yumuşak tokmak": "Metal, soft mallet",
 "Örs": "Anvil", "Gong": "Gong", "Zil": "Cymbal", "Zil kabarması": "Cymbal swell", "Yayla çalınan zil": "Cymbal, bowed", "Kabasa": "Cabasa", "Çıngırak": "Jingle bells", "Rüzgâr çanı": "Wind chimes",
 # görevler / roles
 "Ezgi": "Melody", "Akılda kalan melodi": "The tune people remember", "İkinci ezgi": "Second melody", "Ezgiye yavaşça cevap veren ses": "A slow voice that answers the melody", "Akorlar": "Chords", "Arkadaki uzun sesler": "Long notes in the background",
 "Tekrar eden desen": "Repeating pattern", "Müziği yürüten kısa notalar": "Short notes that keep things moving", "Bas": "Bass", "Pes notalar, yürüyüş": "Low notes that walk", "Zemin": "Drone", "Hiç kesilmeyen pes ses": "A low sound that never stops",
 "Doku": "Texture", "İnce, yüksek, havada asılı sesler": "Thin, high sounds hanging in the air", "Nabız": "Pulse", "Davul ve tıkırtı": "Drums and ticking", "Büyük vuruşlar": "Big hits", "Dönüm noktalarındaki ağır darbeler": "Heavy impacts at the turning points",
 # diziler / scales
 "Majör (aydınlık)": "Major (bright)", "Lidyen (rüya gibi)": "Lydian (dreamy)", "Miksolidyen (halk ezgisi)": "Mixolydian (folk)", "Minör (ağırbaşlı)": "Minor (serious)", "Dor (eski, serin)": "Dorian (old, cool)", "Armonik minör (dramatik)": "Harmonic minor (dramatic)",
 "Frigyen (karanlık)": "Phrygian (dark)", "Hicaz benzeri (doğulu)": "Hijaz-like (Eastern)", "Lokriyen (huzursuz)": "Locrian (uneasy)", "Tam ton (belirsiz)": "Whole tone (ambiguous)", "Beş ses (yalın)": "Pentatonic (plain)",
 "Do": "C", "Do♯": "C♯", "Re": "D", "Mi♭": "E♭", "Mi": "E", "Fa": "F", "Fa♯": "F♯", "Sol": "G", "La♭": "A♭", "La": "A", "Si♭": "B♭", "Si": "B",
 # sekmeler / tabs
 "Genel": "General", "Akış": "Structure", "Ton ve akor": "Key and chords", "Ritim": "Rhythm", "Çalgılar": "Instruments", "Ses ve oda": "Sound and room",
 # ayarlar / settings
 "Hız": "Tempo", "vuruş/dk": "bpm", "Dakikadaki vuruş sayısı": "Beats per minute", "ağır": "slow", "hızlı": "fast", "tempo bpm yavaş": "speed bpm slow",
 "Ölçü": "Time signature", "4/4 (düz)": "4/4 (straight)", "3/4 (vals)": "3/4 (waltz)", "6/8 (sallanan)": "6/8 (swaying)", "5/4 (aksak)": "5/4 (uneven)", "7/8 (aksak, hızlı)": "7/8 (uneven, fast)", "Bir ölçüde kaç vuruş olduğu": "How many beats are in a bar", "ritim zaman": "meter rhythm",
 "İnsan eli": "Human touch", "Notaların zamanı ve gücü hafifçe oynar": "Nudges the timing and strength of the notes", "makine gibi": "machine-like", "serbest": "loose", "humanize canlı": "humanize live",
 "Doluluk": "Fullness", "Aynı anda çalan görev sayısı": "How many roles play at once", "seyrek": "sparse", "dolu": "full", "katman kalabalık": "layers density", "Yumuşak başlangıç": "Fade in", "sn": "s", "Yumuşak bitiş": "Fade out", "fade in": "fade in start", "fade out": "fade out end",
 "Kesintisiz tekrar": "Seamless loop", "Sonu başına bağlanır, art arda çalınabilir": "The end runs into the start, so it can repeat", "loop döngü": "loop repeat",
 "Bölüm uzunluğu": "Section length", "Kendisi seçsin": "Automatic", "4 ölçü": "4 bars", "8 ölçü": "8 bars", "16 ölçü": "16 bars", "Müziğin ne sıklıkla değişeceği": "How often the music changes", "yapı section": "structure form",
 "Bölümler arası fark": "Contrast between sections", "Yeni bölümde akorların ve ezginin ne kadar değişeceği": "How much the chords and melody change in a new section", "hep aynı": "always the same", "hep yeni": "always new", "çeşit": "variation",
 "Nefes payı": "Breathing room", "Bazı görevler ara ara susar, müzik hafifler": "Some roles drop out now and then to lighten the music", "hiç susmaz": "never drops", "sık susar": "drops often", "boşluk sessizlik": "space silence rest",
 "Geçiş vurgusu": "Transitions", "Bölüm başlarında zil kabarması ve büyük vuruş": "Cymbal swells and big hits where sections begin", "yok": "none", "güçlü": "strong", "riser hit": "riser hit impact",
 "Sonda yavaşlama": "Slow down at the end", "belirgin": "obvious", "ritardando final": "ritardando final", "Bitiş": "Ending", "Huzura kavuşsun": "Resolve", "Havada kalsın": "Leave it hanging", "Birden kesilsin": "Cut to silence", "son final": "end final",
 "Ana ses": "Key", "ton nota key": "root tonic note", "Ses dizisi": "Scale", "Müziğin rengini en çok bu belirler": "This shapes the mood more than anything else", "makam gam mod majör minör hicaz": "mode major minor hijaz key",
 "Tedirginlik": "Dissonance", "Kulağı rahatsız eden, gergin akorların payı": "How many tense, uncomfortable chords appear", "tatlı": "sweet", "rahatsız edici": "disturbing", "gerilim dissonans korku": "tension unease horror",
 "Akor zenginliği": "Chord colour", "Akorlara eklenen süs sesleri": "Extra notes added to the chords", "yalın": "plain", "renkli": "rich", "yedili caz": "color seventh jazz extensions",
 "Akor değişimi": "Chord changes", "4 ölçüde bir": "Every 4 bars", "2 ölçüde bir": "Every 2 bars", "Her ölçüde": "Every bar", "Ölçüde iki kez": "Twice a bar", "armoni hız": "harmony harmonic rhythm",
 "Sabit bas": "Pedal bass", "Akorlar değişse de bas aynı seste kalır": "The bass holds one note while the chords move", "bas gezer": "bass moves", "bas sabit": "bass stays", "pedal drone": "pedal drone",
 "Sona doğru ton yükselsin": "Raise the key near the end", "Son bölümde her şey bir perde yukarı çıkar": "The last section moves up a whole step", "modülasyon": "modulation key change",
 "Ezgi miktarı": "Amount of melody", "Sıfırda ezgi hiç çalmaz": "At zero there is no melody at all", "çok nota": "many notes", "melodi": "tune", "Cümle araları": "Gaps between phrases", "Ezgi cümleleri arasındaki sessizlik": "Silence between the melody's phrases", "ara vermez": "no gaps", "uzun ara": "long gaps", "melodi boşluk": "tune space rest",
 "Tekrar": "Repetition", "Aynı ezginin geri gelmesi, akılda kalmasını sağlar": "A melody that comes back is easier to remember", "motif tema": "motif theme hook", "Sıçrama": "Leaps", "Notalar arası mesafe": "Distance between notes", "yan yana": "step by step", "geniş": "wide", "interval": "interval jump",
 "Ezginin yeri": "Melody register", "Pes": "Low", "Orta": "Middle", "Tiz": "High", "register ince kalın": "register pitch octave",
 "Nabız türü": "Pulse type", "Yok": "None", "Kalp atışı": "Heartbeat", "Saat tıkırtısı": "Clock ticking", "Yürüyüş": "March", "Davul deseni": "Drum pattern", "Akan ritim": "Flowing rhythm", "davul beat vuruş": "drums beat percussion",
 "Nabız sıklığı": "Pulse density", "sık": "dense", "davul": "drums", "Desen türü": "Pattern shape", "Kırık akor": "Broken chord", "Zikzak": "Zigzag", "Tek nota": "Single note", "İnen": "Falling", "İkili salınım": "Two-note swing", "Tekrar eden desenin şekli": "The shape of the repeating pattern", "arpej ostinato": "arpeggio ostinato",
 "Desen hızı": "Pattern speed", "Aksama": "Syncopation", "Vuruşların arasına düşen notalar": "Notes that land between the beats", "düz": "straight", "aksak": "off-beat", "senkop groove": "syncopation groove",
 "Çizgiyle sıklaşma": "Follow the curve", "Çizgi yükseldikçe ritim de sıklaşır": "The rhythm gets busier as the curve rises", "sabit": "steady", "çok": "a lot", "yoğunlaşma": "build intensity",
 "Yankı": "Reverb", "kuru": "dry", "ıslak": "wet", "reverb": "echo", "Oda büyüklüğü": "Room size", "Yankının sönme süresi": "How long the reverb takes to die away", "oda": "room", "katedral": "cathedral", "reverb salon": "reverb hall decay",
 "Parlaklık": "Brightness", "boğuk": "muffled", "parlak": "bright", "tiz treble eq": "treble eq high", "Sıcaklık": "Warmth", "ince": "thin", "dolgun": "full-bodied", "bas eq": "bass eq low", "Genişlik": "Stereo width", "Sağ ve sol kulaklık arasındaki açıklık": "Distance between the left and right ear", "tek nokta": "mono", "stereo": "stereo",
 "Konuşmaya yer aç": "Make room for speech", "Anlatıcının sesiyle çakışan bölge geri çekilir": "Pulls back the range where a narrator's voice sits", "kapalı": "off", "seslendirme anlatıcı ducking": "voiceover narrator ducking",
 "Ses dalgalanması": "Dynamics", "Sakin ve güçlü yerler arasındaki fark": "Difference between the quiet and the loud parts", "dümdüz": "flat", "kompresör compress": "compressor compress",
 "Bitmiş ses düzeyi": "Final loudness", "YouTube tek başına çalan müzikte -14 civarını kullanır": "YouTube plays music on its own at about -14", "kısık": "quiet", "yüksek": "loud", "loudness": "loudness volume",
 # havalar / moods
 "karanlık": "dark", "belgesel": "documentary", "duygusal": "emotional", "günlük": "everyday", "büyük": "big",
 "Gerilim": "Suspense", "Nabız hızlanır, bir şey yaklaşıyor": "The pulse quickens, something is coming", "Gizem": "Mystery", "Cevapsız bir soru, sis içinde": "An unanswered question in the fog", "Karanlık": "Dark", "Ağır, soğuk, yerin altı": "Heavy, cold, underground",
 "Korku": "Horror", "Tekinsiz sesler, ani darbeler": "Uncanny sounds, sudden blows", "Soruşturma": "Investigation", "İpuçları birleşiyor, akıl çalışıyor": "Clues fall into place, a mind at work", "Hüzünlü": "Sad", "Kayıp, veda, uzak bir anı": "Loss, farewell, a distant memory",
 "Sakin": "Calm", "Dingin, geniş, acelesi yok": "Still, open, in no hurry", "Umutlu": "Hopeful", "Yeniden başlamak, ışığa çıkmak": "Starting over, stepping into the light", "Nostalji": "Nostalgia", "Eski fotoğraflar, çocukluk evi": "Old photographs, a childhood home",
 "Destansı": "Epic", "Büyük olay, geniş perde": "A big event on a wide screen", "Tarihî": "Historical", "Taş avlu, el yazması, mum ışığı": "Stone courtyard, manuscript, candlelight", "Doğu esintisi": "Eastern", "Kervan yolu, dar sokaklar": "Caravan road, narrow streets",
 "Bilim ve uzay": "Science and space", "Merak, ölçek, uçsuz bucaksız": "Curiosity, scale, endless distance", "Oyuncu": "Playful", "Hafif, muzip, gülümseten": "Light, mischievous, makes you smile",
 # sunucu iletileri / server messages
 "Bu müzik bulunamadı.": "This piece could not be found.", "Bu müzik bulunamadı. Silinmiş olabilir.": "This piece could not be found. It may have been deleted.", "Ses dosyası bulunamadı.": "The audio file could not be found.", "Bu biçim desteklenmiyor.": "This format is not supported.", "İstek çok büyük.": "The request is too large.",
 "Notalar yazılıyor": "Writing the notes", "Çalgılar çalıyor": "Playing the instruments", "Denge kuruluyor": "Balancing", "Odaya yerleştiriliyor": "Placing it in the room", "Son rötuş": "Finishing", "Kaydediliyor": "Saving", "Sırada bekliyor": "Waiting in line",
 "Bu ayarlarla çalacak bir şey kalmadı. Kapattığın görevlerden ya da çalgılardan birini aç.": "Nothing is left to play with these settings. Turn one of the roles or instruments back on.", "Bellek yetmedi. Süreyi kısaltıp yeniden dene.": "Not enough memory. Try a shorter length.",
 "Beklenmeyen bir hata oldu: {0}": "Something unexpected went wrong: {0}", "“{0}” için uygun çalgı kalmadı, bu görev çalmıyor.": "No suitable instrument is left for “{0}”, so this role is silent.", "Müzik": "Music", "kanallar": "stems",
 # arayüz / interface
 "Ayar ya da çalgı ara": "Search settings and instruments", "Ayar ya da çalgı ara: yankı, piyano, hız…": "Search settings and instruments: reverb, piano, tempo…", "Kayıtlı ayarım": "My presets", "Bu ayarları kaydet": "Save these settings", "Kayıtlıyı sil": "Delete preset", "Dil": "Language",
 "Hava": "Mood", "Havaları süz": "Filter moods", "Müziğin çizgisi": "The curve", "Çizgi yükseldikçe müzik güçlenir. Boş yere tıkla, nokta ekle. Noktayı sürükle.": "The higher the curve, the stronger the music. Click an empty spot to add a point, then drag it.",
 "Süre": "Length", "Dakika": "Minutes", "Saniye": "Seconds", "dk": "min",
 "Müziğin çizgisi. Sol ve sağ oklarla nokta seç, yukarı ve aşağı oklarla yükselt ya da alçalt, Delete ile sil.": "The curve of the music. Left and right arrows pick a point, up and down arrows raise or lower it, Delete removes it.",
 "Çizgi biçimi": "Curve shape", "Biçim": "Shape", "An işaretle": "Mark a moment", "İşaretle": "Mark", "Ayar grupları": "Setting groups", "Yalnız değiştirdiklerim": "Only what I changed", "Havanın ayarlarına dön": "Back to the mood's settings",
 "Kaç farklı müzik": "How many versions", "Müzik yap": "Compose", "{0} müzik yap": "Compose {0}", "Ayarları karıştır": "Shuffle settings", "Seçili müzikten koru": "Keep from the selected piece", "Müziklerim": "My music", "Klasörü aç": "Open folder",
 "Hepsi": "All", "Beğendiklerim": "Liked", "Bu hava": "This mood", "Çal": "Play", "Duraklat": "Pause", "Henüz müzik yok": "No music yet", "Bir hava seç, “Müzik yap”a bas": "Pick a mood and press “Compose”", "Müzikte ilerle": "Seek", "Tekrarla": "Repeat", "Ses": "Volume",
 "Program kapanmış görünüyor. Kısayoldan yeniden aç.": "Kavis seems to have closed. Open it again.", "{0} değişiklik": "{0} changed", "değişti": "changed", "Sabitle: hava değişse de bu ayar aynı kalır": "Pin: keeps this setting when you switch moods", "{0} ayarını sabitle": "Pin {0}", "{0} değeri": "{0} value",
 "“{0}” diye bir ayar ya da çalgı yok. Başka bir kelime dene.": "No setting or instrument matches “{0}”. Try another word.", "Henüz bir şey değiştirmedin, her şey havanın kendi ayarında.": "You haven't changed anything yet. Everything is at the mood's own settings.",
 "{0} ses düzeyi": "{0} level", "{0} için çalgı seç": "Choose an instrument for {0}", "Çalgı ekle": "Add an instrument", "Çalgıyı kendisi seçsin": "Instrument: automatic", "Kendisi": "Auto", "Hep çalsın": "Always on", "Kapalı": "Off", "Çıkar": "Remove", "{0} çalgısını çıkar": "Remove {0}",
 "Çalgı süzgeci": "Instrument filter", "Üstü çizilen çalgı hiç kullanılmaz.": "Crossed-out instruments are never used.", "Hepsini geri aç": "Turn all back on", "hepsini aç": "turn all on", "hepsini kapat": "turn all off",
 "Vuruş": "Hit", "Sus": "Silence", "Kabarma": "Swell", "Büyük vuruş": "Big hit", "Sessizlik": "Silence", "{0}, güç yüzde {1}": "{0}, strength {1} percent",
 "Düz": "Flat", "Yükselen": "Rising", "Tepe": "Peak", "Dalga": "Waves", "Birden": "Sudden", "Azalan": "Fading", "{0} · dakikada {1} vuruş · {2} nota · {3}": "{0} · {1} bpm · {2} notes · {3}", "Bu müzik açılamadı. Dosyası silinmiş olabilir.": "This piece could not be opened. Its file may have been deleted.",
 "Vazgeç": "Cancel", "Kapat": "Dismiss", "{0} ilerlemesi": "{0} progress", "Müziğin adı": "Name of the piece", "{0} müziğini kaydet": "Save {0}", "Kanallar ayrılıyor, biraz sürebilir…": "Splitting into stems, this can take a while…", "Kaydediliyor…": "Saving…", "Kaydedildi: {0}": "Saved: {0}",
 "Kaydet": "Save", "MP3 (küçük dosya)": "MP3 (small file)", "WAV (en iyi kalite)": "WAV (best quality)", "Kanallar ayrı ayrı": "Separate stems", "Notalar (MIDI)": "Notes (MIDI)", "Duraklat: {0}": "Pause: {0}", "Çal: {0}": "Play: {0}", "{0} müziğini beğen": "Like {0}",
 "Soldaki ve ortadaki ayarları bu müziğinkine çevirir": "Sets the mood, curve and settings to the ones this piece was made with", "Bu müziğin ayarları yüklendi.": "Loaded this piece's settings.", "Ayarlarını yükle": "Load settings", "Silinsin mi?": "Delete it?", "Sil": "Delete",
 "Henüz beğendiğin müzik yok. Kalbe basınca burada toplanır.": "No liked pieces yet. Press the heart and they collect here.", "Bu havada müzik yapmadın.": "You haven't composed in this mood yet.", "Yaptığın müzikler burada birikir.": "The pieces you compose collect here.",
 "Ayarlar havanın çevresinde karıştırıldı. Sabitlediklerine dokunulmadı.": "Settings shuffled around the mood. Pinned ones were left alone.", "Seç": "Choose", "Müziğin o anda çaldığı yere, çalmıyorsa ortasına konur. Çizgisini sürükleyerek taşı, çift tıklayarak sil.": "Goes where the music is playing now, or in the middle if it isn't. Drag its line to move it, double-click to delete it.",
 "{0} eklendi. Sürükleyerek taşı, çift tıklayarak sil. Müziği yeniden yapınca duyulur.": "{0} added. Drag to move, double-click to delete. You'll hear it the next time you compose.", "Bütün ayarlar havanın kendi haline döndü.": "Everything is back to the mood's own settings.", "{0} ayarım {1}": "My {0} {1}", "“{0}” olarak kaydedildi.": "Saved as “{0}”.",
}
DILLER = {"tr": {}, "en": EN}                                    # dil kodu -> sözlük

def ceviren(dil):
    """-> t(metin, *değerler): metni istenen dile çevirir, {0} {1} yerlerini doldurur"""
    s = DILLER.get(dil, EN)
    def t(m, *d):
        m = s.get(m, m)
        for i, x in enumerate(d): m = m.replace("{%d}" % i, str(x))
        return m
    return t
def derin(x, t):
    """liste ve sözlüklerin içindeki metinleri çevirir (anahtarlara dokunmaz)"""
    if isinstance(x, str): return t(x)
    if isinstance(x, dict): return {k: derin(v, t) for k, v in x.items()}
    return [derin(v, t) for v in x] if isinstance(x, (list, tuple)) else x
def ozet(o, t):
    """müzikle birlikte Türkçe saklanan özeti gösterilecek dile çevirir"""
    def uyar(u):
        m = re.fullmatch(r"“(.+)” (.+)", u); return t("“{0}” " + m[2], t(m[1])) if m else t(u)
    return dict(o, ton=" · ".join(map(t, o["ton"].split(" · "))), calgilar=sorted(map(t, o["calgilar"])), uyari=[uyar(u) for u in o["uyari"]])
