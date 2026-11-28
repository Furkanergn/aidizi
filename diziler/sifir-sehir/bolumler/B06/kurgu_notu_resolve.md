# B06 kurgu notu (DaVinci Resolve)

Dikey 1080×1920, 24 fps. Klipler 1080p, kendi sesleriyle (sesler video modelinden; ayrı seslendirme yok).

Toplam süre: **72.50 sn** (klipler 68.90 sn + son kare donması 3.6 sn).

## 1. Sıra ve kesim noktaları
Giriş/çıkış klibin kendi zamanıdır (sn). Timeline başı: klibin zaman çizelgesindeki başlangıcı. Kazanç: klibin ses seviyesine uygulanacak dB (yaklaşık −18 LUFS diyalog için).

| # | Dosya | Giriş | Çıkış | Süre | Timeline başı | Kazanç dB | Replikler (klip zamanı) |
|---|---|---|---|---|---|---|---|
| 1 | 01_B06_P01.mp4 | 0.30 | 6.80 | 6.50 | 0.00 (00:00:00:00) | -5.0 | 2.00–4.90: Selam millet! İnterneti bile olmayan bir köydeyiz! |
| 2 | 02_B06_P02.mp4 | 0.00 | 6.60 | 6.60 | 6.50 (00:00:06:12) | -5.0 | 0.20–3.20: Hoş geldin! Rıza ben, köyün CEO'su.<br>3.90–5.00: Kasa bende. |
| 3 | 03_B06_P03.mp4 | 0.30 | 6.40 | 6.10 | 13.10 (00:00:13:02) | -4.3 | 1.00–3.00: Abi… burası hiç çekmiyor.<br>3.40–4.80: Bir yerde çekiyor! |
| 4 | 04_B06_P04.mp4 | 0.80 | 5.60 | 4.80 | 19.20 (00:00:19:05) | -0.8 | 2.00–3.10: Kalkmam. |
| 5 | 05_B06_P05.mp4 | 0.20 | 7.60 | 7.40 | 24.00 (00:00:24:00) | -4.0 | 0.50–3.20: Amca, bir milyon kişi seni görecek!<br>4.00–6.70: Bir milyon kişi beni görmesin. |
| 6 | 06_B06_P06.mp4 | 0.30 | 6.40 | 6.10 | 31.40 (00:00:31:10) | +3.2 | 0.50–3.10: Tabure kiralık. Saati beş yüz.<br>3.60–5.10: Beş yüz mü?! |
| 7 | 07_B06_P07.mp4 | 0.50 | 6.40 | 5.90 | 37.50 (00:00:37:12) | +7.0 | 1.00–2.50: Manzara dahil. |
| 8 | 08_B06_P08.mp4 | 0.50 | 5.60 | 5.10 | 43.40 (00:00:43:10) | +3.9 | 0.90–2.10: Yarısı benim.<br>2.50–3.60: Anlaştık. |
| 9 | 09_B06_P09.mp4 | 0.30 | 7.10 | 6.80 | 48.50 (00:00:48:12) | -1.5 | 3.20–6.00: Kalktı… Adam kalktı! |
| 10 | 10_B06_P10.mp4 | 0.00 | 6.00 | 6.00 | 55.30 (00:00:55:07) | -6.1 | 0.30–4.50: Canlıdayız millet! Seksen bin kişi izliyor! |
| 11 | 11_B06_P11.mp4 | 0.30 | 7.90 | 7.60 | 61.30 (00:01:01:07) | -7.0 | 1.00–2.70: Bir yorum gelmiş…<br>3.00–5.20: "O köy benim. Geliyorum." |

Geçişler düz kesme (cut). Geçiş efekti, zoom, renk filtresi yok. Klipler birbirinin son karesinden üretildi; kesmeler devamlı görünmeli.

## 2. Ses
- **Konuşma kapısı:** her klipte replik aralıklarının (yukarıdaki tablo, 0,2 sn pay) dışında klibin kendi sesi **−9 dB** kısılır; açılıp kapanma 0,22 sn. Tam sessizlik yapma: kullanıcı "ses gidip geliyor" demişti.
- Her klibin başına ve sonuna 0,12 sn ses fade.
- **Ortam yatağı:** bölüm boyunca kesintisiz, çok alçak bir rüzgâr/köy ortam sesi (yaklaşık −44 dB). Kesmelerde klipten klibe değişen arka plan sesini örter. Kullanıcı kesmelerde ortam sesinin değiştiğinin duyulmasını istemiyor.

- **P09 klibinde 0.4–2.9 sn tamamen sustur:** model müziğe benzer bir ses üretti (Naci kalkarken). Altta ortam yatağı sürer.
- P02 klibinde 5.3–6.1 sn kapı açık kalır (korunacak ses: gülüş / bildirim).
- P10 klibinde 0.0–0.5 sn kapı açık kalır (korunacak ses: gülüş / bildirim).
- **Bitiş müziği:** `03_ses/bitis_muzigi.mp3`, ilk 11,4 sn kullanılır; son vuruş videonun sonuna denk gelecek şekilde timeline'da 61.10 sn'de başlar. Son repliklerin altında kısık (yaklaşık −23 dB) girer, donuk karede (68.90 sn) 0,35 sn'de yükselir (yaklaşık −7 dB). Son 0,25 sn genel fade out.
- Son karede klibin sesi bittikten sonra donuk karede yalnız müzik + ortam yatağı.
- **Çıkış seviyesi:** −15 LUFS entegre, true peak −1,5 dBTP altı (Instagram).

## 3. Altyazı
`02_grafik/B06_altyazi.srt` timeline zamanıyla hazırdır. Görünüm: **küçük ve sade** (kullanıcı: "çok büyük yapma, göz oraya kayıyor"). Inter SemiBold, ~40 px (1080 genişlikte), beyaz, ince koyu kontur + hafif gölge, ekranın alt kısmında, alttan ~500 px yukarıda (Instagram arayüzünün üstünde kalsın).

## 4. Ekran yazıları (grafik)
Marka dili: eğik kutu imzası. Kutular hafifçe döndürülmüş (±2–3°), köşeli dolu kutu, yazı **Inter Black/ExtraBold, tamamı büyük harf**. Renkler: koyu kutu #141414 üstünde krem yazı #FFF8EC; vurgu kutusu **hardal #F2B33D** üstünde koyu yazı #141414. Girişte "pop": %70'ten %106'ya 0,14 sn, sonra %100.

| Zaman (timeline) | Yazı | Stil | Konum |
|---|---|---|---|
| 0.05 – 3.20 | KÖYE İLK GELEN… | koyu kutu, 58 px | x=540, y=190 (hizalama an5) |
| 0.32 – 3.20 | FENOMEN! | hardal kutu, 90 px | x=540, y=325 (hizalama an5) |
| 3.30 – 5.60 | SIFIR ŞEHİR · BÖLÜM 6 | hardal kutu, 40 px | x=52, y=348 (hizalama an7) |
| 51.50 – 53.90 | +500 TL | hardal kutu, 40 px | x=1040, y=365 (hizalama an9) |
| 51.90 – 54.10 | İLK GELİR | koyu kutu, 58 px | x=1040, y=430 (hizalama an9) |
| 69.05 – 72.50 | BU YORUMU KİM YAZDI? | koyu kutu, 58 px | x=540, y=1290 (hizalama an5) |
| 69.65 – 72.50 | TAHMİNİNİ YORUMA YAZ | hardal kutu, 40 px | x=540, y=1395 (hizalama an5) |
| 70.35 – 72.50 | TAKİP ET | hardal kutu, 90 px | x=540, y=1505 (hizalama an5) |

Kanca yazıları ilk klibin üstündedir (bölüm ileri atlamayla açılmaz). Bitişte üç kutu sırayla gelir: soru, "TAHMİNİNİ YORUMA YAZ", "TAKİP ET" (TAKİP ET 0,9 sn sonra bir kez hafifçe nabız atar).

## 5. Üst sayaç (her bölümde)
SAĞ ÜST köşede sabit, dar, satırlı panel. Hazır PNG'ler `02_grafik/sayac_*.png` (şeffaf). Konum: sağ kenardan 34 px içeride, üstten 170 px. Ortada durmaz (kullanıcı: "ortada kalıyor olmaz").

- `sayac_a.png`: 3.20 – 51.50 sn · NÜFUS=5, KASA=8.166.666,67 TL, BAŞVURU=1.204
- `sayac_b.png`: 51.50 – 72.50 sn · NÜFUS=6, KASA=8.167.166,67 TL, BAŞVURU=1.204

İlk panel 0,35 sn'de belirir; sonraki panel bir öncekinin yerine anında geçer. Değer değişirken üstteki "+500 TL / İLK GELİR" kutuları aynı anda gelir.

## 6. Bitiş
Son klibin son karesi **3.6 sn olduğu gibi donar**. Karartma YOK, yakınlaşma/zoom YOK (kullanıcı: "kare kare donuyor gibi"). "Bölüm 7'de" denmez. Yazı kutuları donuk karenin üstüne gelir, müzik açılır.

## 7. Teslim edilecekler
1. `B06_kurgu_v1.mp4` (H.264, 1080×1920, 24 fps, AAC 192 kbps 48 kHz).
2. `B06_kurgu_v1_kapakli.mp4`: kapak görseli videonun ilk karesi olarak tek kare (1/24 sn) eklenmiş sürüm. Kullanıcı Buffer ile paylaşıyor; Buffer kapak seçtirmiyor.
3. Kapak görseli (1080×1920): bölümün en çarpıcı anı (Naci'nin ilk kez kalkması ya da Kaan taburede canlı yayında), büyük başlık yüzleri kapatmayacak yerde, olayı işaretleyen halka + etiket; yanıltıcı olmasın.

## 8. Hikâye (bağlam)
Sıfır Şehir: İstanbullu çift Rıza ve Selin, borçlu ve boş bir köyü satın aldı. Naci köyün tek yaşlısı, hep aynı taburede oturur; telefon yalnız taburenin üstünde çeker. Bu bölüm ("Tabure"): köye ilk gelen, bir milyon takipçili fenomen Kaan. İnternet yok; tek çeken yer Naci'nin taburesi ve Naci kalkmıyor. Selin tabureyi saati 500 TL'ye kiralar, Naci yarısını ister; Naci dizide ilk kez kalkar. Kaan canlı yayındayken bir yorum gelir: "O köy benim. Geliyorum." Soru: Bu yorumu kim yazdı?

Karakterler: **Rıza** (lacivert ceket, kıvırcık siyah saç, coşkulu satışçı), **Selin** (sarı kıvırcık saç, pembe üst, bordo fırfırlı mini etek, kasayı tutan akıllı eş), **Naci** (gri saç ve bıyık, mavi iş ceketi, taburede çay), **Kaan** (turuncu rüzgârlık, elinde gimbal, fenomen).

## 9. Kontrol
- Altyazı metinleri konuşulanla birebir; konuşan karakter doğru (kontrol edildi).
- Klipler arası renk farkı varsa hafif eşitleme yapılabilir; stil filtresi eklenmez.
- Bu paketteki sesi kimse dinleyerek onaylamadı; ölçümler ve yazıya döküm yapıldı. Son kararı kullanıcının kulağı verir.
