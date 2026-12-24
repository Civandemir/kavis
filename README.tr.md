<p align="right"><a href="README.md">English</a> | Türkçe</p>

# Kavis

Kavis, videolar için arka plan müziği yazar. Bir hava seçersin, gerilimin nasıl yükselip alçalacağını çizersin ve "Müzik yap"a basarsın. Bir dakikalık müzik, 2020 model bir dizüstünde yaklaşık yedi saniyede hazır olur. Her müzik o anda sıfırdan bestelenir; programın içinde hazır parça arşivi yoktur.

![Bir çizgi çiziyorsun, düğmeye basıyorsun, notalar çizginin altında beliriyor](docs/img/demo.gif)

**[Windows için indir](https://github.com/Civandemir/kavis/releases/latest/download/Kavis-Windows-x64.zip)** · **[14 örnek müziği dinle](https://civandemir.github.io/kavis/)** · [macOS ve Linux'ta çalıştır](#kurulum)

## Müziği yapay zekâ modeli değil, kod besteliyor

İstek üzerine müzik yapan araçların çoğu, başkalarının kayıtlarıyla eğitilmiş yapay zekâ modelleridir. Kavis'in içinde böyle bir model yok. Besteci kısmı, düz Python koduyla yazılmış müzik kurallarından oluşuyor: hangi akordan sonra hangisi gelebilir, bir ezgi cümlesi öncekine nasıl cevap verir, davullar ne zaman sıklaşır. Kuralların izin verdiği seçenekler arasından zar atılarak seçim yapılıyor.

Duyduğun sesler gerçek enstrüman kayıtları. Keman, çello, korno, arp, klarnet, org ve bunların yanında 49 çalgı sesi, insanlar tarafından nota nota çalınıp kaydedilmiş. Kavis'e re notasında bir çello gerektiğinde, kaydedilmiş bir çelloyu çalıyor.

Bunların hepsini kendin görebilirsin. Besteci [tek bir dosyada](beste.py) duruyor, her müzik de MIDI olarak kaydedilip nota nota incelenebiliyor.

### YouTube açısından ne anlama geliyor?

YouTube, [yapay zekâ araçlarıyla yapılan içeriğin](https://support.google.com/youtube/answer/14328491) belirtilmesini istiyor ve örneklerinden biri de yapay zekâ ile üretilmiş müzik. Kavis'le yaptığın müzik bu tanıma girmiyor: notaları kod yazıyor, kaydedilmiş enstrümanlar çalıyor.

YouTube'un kendi otomatik algılama sistemi de var ve nasıl çalıştığını açıklamıyor. Bu yüzden hiçbir müziğin yanlışlıkla etiketlenmeyeceğine söz veremem. Başına gelirse elinde gösterecek bir şey olur: bütün notaları içeren MIDI dosyası, ayrı ayrı kaydedilmiş kanallar ve aynı müziği yeniden kuran ayarlar.

## Müziği videolarımda kullanabilir miyim?

Evet. Yaptığın müzik senindir. Para kazanan videolarda, müşteri işlerinde, oyunlarda ve podcast'lerde kullanabilirsin, kimseye kaynak göstermen gerekmez. Enstrüman kayıtları kamu malı sayılıyor (CC0), bu yüzden kimseye lisans ücreti de doğmuyor.

Content ID, videondaki sesi daha önce sisteme kaydedilmiş bir kayıtla eşleştirerek çalışır. Yeni yapılmış bir Kavis müziğinin eşleşeceği eski bir kayıt yok. Yine de YouTube'un sistemleri adına konuşamam; bunu hukuki bir garanti olarak değil, programın nasıl kurulduğunun açıklaması olarak oku.

## Neleri ayarlayabilirsin?

![Ana pencere: solda havalar, ortada çizgi ve notalar, sağda müziklerin](docs/img/main-tr.png)

Bir hava seçip tek düğmeye basman yeterli. Daha fazlasına karışmak istersen aşağıdakiler de var.

| Ayar | Ne sağlar |
|---|---|
| 14 hava | Gerilim, Gizem, Karanlık, Korku, Soruşturma, Hüzünlü, Sakin, Umutlu, Nostalji, Destansı, Tarihî, Doğu esintisi, Bilim ve uzay, Oyuncu |
| Çizgi | Müziğin gücünü zaman içinde çizersin. Çizgi yükselince çalgılar katılır, ritim sıklaşır, notalar daha kuvvetli çalınır |
| İşaretli anlar | Kurgudaki kesmenin tam yerine büyük vuruş, sessizlik ya da zil kabarması koyarsın |
| Süre | 10 saniyeden 10 dakikaya kadar, saniyesi saniyesine |
| 39 ayar | Hız, ölçü, ana ses, ses dizisi, tedirginlik, akor değişimi, ezgi, tekrar, nabız, aksama, yankı, ses düzeyi ve diğerleri |
| 55 çalgı sesi | Hiç duymak istemediklerinin üstünü çizer, ezgiyi kimin çalacağını seçersin |
| 9 görev | Ezgi, ikinci ezgi, akorlar, desen, bas, zemin, doku, nabız ve vuruşların her birini hep açık tutabilir, kapatabilir ya da yükseltebilirsin |

Bazı ayarlar doğrudan video işi için kondu:

- "Konuşmaya yer aç", anlatıcının sesiyle çakışan bölgeyi geri çeker.
- "Kesintisiz tekrar", sonu başa bağlar; kısa bir müzik uzun bir sahnenin altında dönebilir.
- "Bitmiş ses düzeyi" LUFS ile ayarlanır, YouTube da bu birimi kullanır.
- "Seçili müzikten koru" ile beğendiğin müziğin akorlarını, ezgisini, ritmini ya da çalgılarını tutup gerisini değiştirirsin.
- Bir ayarı sabitlersen hava değişse de yerinde kalır.

Müziği MP3, 24 bit WAV, ayrı ayrı kanallar (her görev bir dosya) ya da MIDI olarak kaydedebilirsin.

## Kurulum

### Windows

1. [Kavis-Windows-x64.zip](https://github.com/Civandemir/kavis/releases/latest/download/Kavis-Windows-x64.zip) dosyasını (185 MB) indir ve istediğin yere çıkar.
2. `Kavis` klasörünü aç, `Kavis.exe`ye çift tıkla.

Windows ilk açılışta büyük olasılıkla "Windows kişisel bilgisayarınızı korudu" diyecek, çünkü programın ücretli bir imza sertifikası yok. *Ek bilgi*, sonra *Yine de çalıştır* de. İndirilen bir programa güvenmek istemezsen aşağıdaki gibi kaynak koddan çalıştırabilirsin. Zip dosyasını, burada gördüğün koddan [GitHub'ın kendisi hazırlıyor](.github/workflows/release.yml).

### macOS, Linux ya da kaynak koddan Windows

Python 3.10 ya da daha yenisi gerekir.

```
git clone --depth 1 https://github.com/Civandemir/kavis.git
cd kavis
pip install -r requirements.txt
python kavis.py
```

Bazı sistemlerde son iki komut `pip3` ve `python3` olarak yazılır. Bilgisayarında Edge ya da Chrome varsa Kavis kendi penceresinde, yoksa varsayılan tarayıcında açılır. Otomatik testler Windows, macOS ve Linux'ta çalışıyor ama elle yalnızca Windows'ta kullandım.

## Gizlilik

Kavis internetsiz çalışır. Üyelik yoktur ve hiçbir yere bir şey göndermez; pencere, senin bilgisayarındaki küçük bir sunucuyla konuşur ve başka cihazlar ona ulaşamaz. Müziklerin Windows'ta `%LOCALAPPDATA%\Kavis`, macOS'ta `~/Library/Application Support/Kavis`, Linux'ta `~/.local/share/kavis` klasöründe durur. Kaydettiklerin `Müzik/Kavis` klasörüne gider.

## Neleri yapamaz?

- Vokal, pop, rap ya da elektronik dans müziği yapmaz. Çalgılar orkestra ve akustik çalgılar, havalar da öyle.
- "Şu şarkıya benzesin" diyemezsin.
- Bazı denemeler diğerlerinden iyi olur. Bir seferde dört müzik iste, işine yarayanı tut.
- Uzun müzik yapılırken çok bellek ister: bir dakikalık müzik için yaklaşık 1 GB, on dakikalık için 6 GB.

## Sorular

**Aynı müziği iki kez alabilir miyim?** Her yeni müzikte zarlar yeniden atılır, yani kendiliğinden olmaz. Bir müziğin ayarlarını yükleyip "Seçili müzikten koru" altındaki dört kutuyu da işaretlersen Kavis aynı notaları yeniden yazar.

**Programı yazarken yapay zekâ kullanıldı mı?** Evet, kaynak kod bir yapay zekâ kodlama yardımcısının desteğiyle yazıldı. Ortaya çıkan programın içinde yapay zekâ modeli yok, dışarıdaki bir modele de bağlanmıyor.

**Kayıt klasörünü değiştirebilir miyim?** Yukarıdaki veri klasöründe `settings.json` adında bir dosya aç ve içine `{"export_folder": "D:/Müzik"}` yaz.

## Nasıl çalışıyor?

1. Süre, tam zamanında biten ölçülere, ölçüler de bölümlere ayrılır.
2. Her bölümün akorları ses dizisinden seçilir; ne kadar gerilecekleri tedirginlik ayarına bağlıdır.
3. Hangi görevin hangi ölçüde, ne kadar güçlü çalacağına çizdiğin çizgi karar verir.
4. Her görev ayrı yazılır: geri dönen cümleleri olan bir ezgi, bas yürüyüşü, desen, nabız.
5. Her nota, 1.127 kayıttan en yakın olanıyla çalınır. Başka seçenek varsa aynı kayıt üst üste kullanılmaz.
6. Görevler dengelenir, sanal bir odaya yerleştirilir ve istediğin ses düzeyine getirilir.

Dosyaların ne işe yaradığı [İngilizce sayfadaki tabloda](README.md#how-it-works) yazıyor.

## Katkı

Hata bildirimlerini ve fikirleri [Issues](https://github.com/Civandemir/kavis/issues) bölümüne Türkçe ya da İngilizce yazabilirsin. Kulağa yanlış gelen bir müzik olursa hangi havayı ve ayarları kullandığını yaz, MIDI dosyasını ekle.

## Lisans ve teşekkür

Kod [MIT lisansıyla](LICENSE) yayımlanıyor. Kayıtlar Versilian Studios'un iki ücretsiz arşivinden geliyor: [VCSL](https://github.com/sgossner/VCSL) ve [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE). İkisi de CC0. Kavis için kısaltılıp sıkıştırıldılar. CC0 kaynak göstermeyi şart koşmuyor ama o kayıtları yapanlar olmasa Kavis de olmazdı.
