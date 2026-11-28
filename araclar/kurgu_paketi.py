"""Başka bir kurgucu (DaVinci Resolve) için paket: sıralı klipler, SRT, sayaç PNG'leri, müzik, kurgu notu.
python3 araclar/kurgu_paketi.py B06"""
import sys, os, shutil, zipfile
BOL = sys.argv[1]
src = open(f"araclar/{BOL.lower()}_kurgu.py").read()
src = src[:src.index("# ---- ffmpeg ----")]
g = {}; exec(src, g)
EDL, starts, SON, TOPLAM, DONUK = g["EDL"], g["starts"], g["SON"], g["TOPLAM"], g["DONUK"]
B = g["B"]; OUT = f"{B}/kurgu_paketi_{BOL}"
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(f"{OUT}/01_klipler"); os.makedirs(f"{OUT}/02_grafik"); os.makedirs(f"{OUT}/03_ses")
def tc(x):  # 24 fps zaman kodu
    f = round(x * 24); return f"00:{f // 1440:02d}:{f // 24 % 60:02d}:{f % 24:02d}"
def srt_t(x):
    ms = round(x * 1000); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
rows = []; srt = []; k = 1
for n, (ad, i, o, gdb, ss) in enumerate(EDL, 1):
    ad_yeni = f"{n:02d}_{BOL}_{ad}.mp4"
    shutil.copy(f"{g['SRC']}/{ad}.mp4", f"{OUT}/01_klipler/{ad_yeni}")
    rows.append((n, ad_yeni, i, o, o - i, starts[ad], gdb, ss))
    for a, b, m in ss:
        a2 = max(a, i) - i + starts[ad]; b2 = min(b, o) - i + starts[ad]
        srt.append(f"{k}\n{srt_t(a2)} --> {srt_t(b2)}\n{m}\n"); k += 1
open(f"{OUT}/02_grafik/{BOL}_altyazi.srt", "w", encoding="utf-8").write("\n".join(srt))
for f in os.listdir(f"{B}/cikti"):
    if f.startswith("sayac_") and f.endswith(".png"): shutil.copy(f"{B}/cikti/{f}", f"{OUT}/02_grafik/{f}")
shutil.copy(f"{B}/cikti/{BOL}.ass", f"{OUT}/02_grafik/{BOL}_ffmpeg_referans.ass")
shutil.copy("diziler/sifir-sehir/muzik/bitis_1.mp3", f"{OUT}/03_ses/bitis_muzigi.mp3")
L = []
L.append(f"# {BOL} kurgu notu (DaVinci Resolve)\n")
L.append("Dikey 1080×1920, 24 fps. Klipler 1080p, kendi sesleriyle (sesler video modelinden; ayrı seslendirme yok).\n")
L.append(f"Toplam süre: **{TOPLAM:.2f} sn** (klipler {SON:.2f} sn + son kare donması {DONUK} sn).\n")
L.append("## 1. Sıra ve kesim noktaları\nGiriş/çıkış klibin kendi zamanıdır (sn). Timeline başı: klibin zaman çizelgesindeki başlangıcı. Kazanç: klibin ses seviyesine uygulanacak dB (yaklaşık −18 LUFS diyalog için).\n")
L.append("| # | Dosya | Giriş | Çıkış | Süre | Timeline başı | Kazanç dB | Replikler (klip zamanı) |\n|---|---|---|---|---|---|---|---|")
for n, f, i, o, d, st, gdb, ss in rows:
    rep = "<br>".join(f"{a:.2f}–{b:.2f}: {m}" for a, b, m in ss)
    L.append(f"| {n} | {f} | {i:.2f} | {o:.2f} | {d:.2f} | {st:.2f} ({tc(st)}) | {gdb:+.1f} | {rep} |")
L.append("\nGeçişler düz kesme (cut). Geçiş efekti, zoom, renk filtresi yok. Klipler birbirinin son karesinden üretildi; kesmeler devamlı görünmeli.\n")
L.append("## 2. Ses\n- **Konuşma kapısı:** her klipte replik aralıklarının (yukarıdaki tablo, 0,2 sn pay) dışında klibin kendi sesi **−9 dB** kısılır; açılıp kapanma 0,22 sn. Tam sessizlik yapma: kullanıcı \"ses gidip geliyor\" demişti.\n- Her klibin başına ve sonuna 0,12 sn ses fade.\n- **Ortam yatağı:** bölüm boyunca kesintisiz, çok alçak bir rüzgâr/köy ortam sesi (yaklaşık −44 dB). Kesmelerde klipten klibe değişen arka plan sesini örter. Kullanıcı kesmelerde ortam sesinin değiştiğinin duyulmasını istemiyor.\n")
sus = g.get("SUS", {}); ek = g.get("EK_SES", {})
for ad, ar in sus.items():
    for x, y in ar: L.append(f"- **{ad} klibinde {x:.1f}–{y:.1f} sn tamamen sustur:** model müziğe benzer bir ses üretti (Naci kalkarken). Altta ortam yatağı sürer.")
for ad, ar in ek.items():
    for x, y in ar: L.append(f"- {ad} klibinde {x:.1f}–{y:.1f} sn kapı açık kalır (korunacak ses: gülüş / bildirim).")
L.append(f"- **Bitiş müziği:** `03_ses/bitis_muzigi.mp3`, ilk 11,4 sn kullanılır; son vuruş videonun sonuna denk gelecek şekilde timeline'da {TOPLAM - 11.4:.2f} sn'de başlar. Son repliklerin altında kısık (yaklaşık −23 dB) girer, donuk karede ({SON:.2f} sn) 0,35 sn'de yükselir (yaklaşık −7 dB). Son 0,25 sn genel fade out.\n- Son karede klibin sesi bittikten sonra donuk karede yalnız müzik + ortam yatağı.\n- **Çıkış seviyesi:** −15 LUFS entegre, true peak −1,5 dBTP altı (Instagram).\n")
L.append("## 3. Altyazı\n`02_grafik/" + BOL + "_altyazi.srt` timeline zamanıyla hazırdır. Görünüm: **küçük ve sade** (kullanıcı: \"çok büyük yapma, göz oraya kayıyor\"). Inter SemiBold, ~40 px (1080 genişlikte), beyaz, ince koyu kontur + hafif gölge, ekranın alt kısmında, alttan ~500 px yukarıda (Instagram arayüzünün üstünde kalsın).\n")
L.append("## 4. Ekran yazıları (grafik)\nMarka dili: eğik kutu imzası. Kutular hafifçe döndürülmüş (±2–3°), köşeli dolu kutu, yazı **Inter Black/ExtraBold, tamamı büyük harf**. Renkler: koyu kutu #141414 üstünde krem yazı #FFF8EC; vurgu kutusu **hardal #F2B33D** üstünde koyu yazı #141414. Girişte \"pop\": %70'ten %106'ya 0,14 sn, sonra %100.\n")
L.append("| Zaman (timeline) | Yazı | Stil | Konum |\n|---|---|---|---|")
import re
for a, b, st, m in g["ev"]:
    if st == "Alt": continue
    yazi = re.sub(r"\{[^}]*\}", "", m)
    pos = re.search(r"\\pos\((\d+),(\d+)\)", m); an = re.search(r"\\an(\d)", m)
    konum = f"x={pos.group(1)}, y={pos.group(2)} (hizalama an{an.group(1)})" if pos else ""
    stil = {"KutuKoyu": "koyu kutu, 58 px", "KutuVurgu": "hardal kutu, 90 px", "KutuVurguKucuk": "hardal kutu, 40 px"}.get(st, st)
    L.append(f"| {a:.2f} – {b:.2f} | {yazi} | {stil} | {konum} |")
L.append("\nKanca yazıları ilk klibin üstündedir (bölüm ileri atlamayla açılmaz). Bitişte üç kutu sırayla gelir: soru, \"TAHMİNİNİ YORUMA YAZ\", \"TAKİP ET\" (TAKİP ET 0,9 sn sonra bir kez hafifçe nabız atar).\n")
L.append("## 5. Üst sayaç (her bölümde)\nSAĞ ÜST köşede sabit, dar, satırlı panel. Hazır PNG'ler `02_grafik/sayac_*.png` (şeffaf). Konum: sağ kenardan 34 px içeride, üstten 170 px. Ortada durmaz (kullanıcı: \"ortada kalıyor olmaz\").\n")
for ad, a0, b0 in g["PANELS"]:
    L.append(f"- `sayac_{ad}.png`: {a0:.2f} – {min(b0, TOPLAM):.2f} sn · " + ", ".join(g["PANEL_CELLS"][ad]))
L.append("\nİlk panel 0,35 sn'de belirir; sonraki panel bir öncekinin yerine anında geçer. Değer değişirken üstteki \"+500 TL / İLK GELİR\" kutuları aynı anda gelir.\n")
L.append(f"## 6. Bitiş\nSon klibin son karesi **{DONUK} sn olduğu gibi donar**. Karartma YOK, yakınlaşma/zoom YOK (kullanıcı: \"kare kare donuyor gibi\"). \"Bölüm 7'de\" denmez. Yazı kutuları donuk karenin üstüne gelir, müzik açılır.\n")
L.append("## 7. Teslim edilecekler\n1. `" + BOL + "_kurgu_v1.mp4` (H.264, 1080×1920, 24 fps, AAC 192 kbps 48 kHz).\n2. `" + BOL + "_kurgu_v1_kapakli.mp4`: kapak görseli videonun ilk karesi olarak tek kare (1/24 sn) eklenmiş sürüm. Kullanıcı Buffer ile paylaşıyor; Buffer kapak seçtirmiyor.\n3. Kapak görseli (1080×1920): bölümün en çarpıcı anı (Naci'nin ilk kez kalkması ya da Kaan taburede canlı yayında), büyük başlık yüzleri kapatmayacak yerde, olayı işaretleyen halka + etiket; yanıltıcı olmasın.\n")
L.append("## 8. Hikâye (bağlam)\nSıfır Şehir: İstanbullu çift Rıza ve Selin, borçlu ve boş bir köyü satın aldı. Naci köyün tek yaşlısı, hep aynı taburede oturur; telefon yalnız taburenin üstünde çeker. Bu bölüm (\"Tabure\"): köye ilk gelen, bir milyon takipçili fenomen Kaan. İnternet yok; tek çeken yer Naci'nin taburesi ve Naci kalkmıyor. Selin tabureyi saati 500 TL'ye kiralar, Naci yarısını ister; Naci dizide ilk kez kalkar. Kaan canlı yayındayken bir yorum gelir: \"O köy benim. Geliyorum.\" Soru: Bu yorumu kim yazdı?\n")
L.append("Karakterler: **Rıza** (lacivert ceket, kıvırcık siyah saç, coşkulu satışçı), **Selin** (sarı kıvırcık saç, pembe üst, bordo fırfırlı mini etek, kasayı tutan akıllı eş), **Naci** (gri saç ve bıyık, mavi iş ceketi, taburede çay), **Kaan** (turuncu rüzgârlık, elinde gimbal, fenomen).\n")
L.append("## 9. Kontrol\n- Altyazı metinleri konuşulanla birebir; konuşan karakter doğru (kontrol edildi).\n- Klipler arası renk farkı varsa hafif eşitleme yapılabilir; stil filtresi eklenmez.\n- Bu paketteki sesi kimse dinleyerek onaylamadı; ölçümler ve yazıya döküm yapıldı. Son kararı kullanıcının kulağı verir.\n")
open(f"{OUT}/00_KURGU_NOTU.md", "w", encoding="utf-8").write("\n".join(L))
z = f"{B}/{BOL}_kurgu_paketi.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:
    for root, _, files in os.walk(OUT):
        for f in sorted(files): zf.write(os.path.join(root, f), os.path.relpath(os.path.join(root, f), os.path.dirname(OUT)))
print(z, os.path.getsize(z) // 1_000_000, "MB")
