# 0.9.0 — tren varyantları ve genel hükümlerin ikinci kontrolü

30 Kasım 2026. 51 kart, 43 çizim, 225 açıklamalı soru (31 imisyon). Yerel 33 Python kontrolü geçti. Flutter ve Android sonuçları bu commit’in GitHub Actions kayıtlarından ayrıca doğrulanır; bu belge tek başına başarılı APK kabulü iddiası değildir.

## Karşılaştırılan saha bölümleri

| Yöntem | Sonuç / kaynak izi |
|---|---|
| EPA26A | Siklonlu doymuş gaz kartı ayrı. Siklon prob–filtre arasında; isteğe bağlı 50 mL kondensat impingerinden bağımsız. Koşullu 30 dk + 15 dk tekrar kurutması, şartlandırma tüpü ve ΔH basınç birimi açıklandı. W11 PDF 3–8, §6.1/§8.1; eCFR Appendix A-8 Method26A ilgili maddeleriyle kontrol. |
| EN1948 genel | D25 PDF 18–26: §7.2(c) genel <%5 kaçak, §7.1 tutma validasyonu, §7.2 örnekleme standartları / >%50 geri kazanım ve §7.3 blank. Genel 4 m³ öneri ve tarihli 6–8 saat mevzuat notu bağlamıyla aktarılır. Seçili saha bölümünün karşılaştırılması, bütün yöntemin onayı değildir. |
| EN1948 B.5/B.6 | D25 PDF 44–49: otomatik/manuel seyreltme ayrı. İki giriş, tek toplam karışım çıkışı; 1,5–4 m³/saat baca gazı aralığı toplam karışımla karıştırılmaz. §7.5 hava doğrulama kademesi her ölçümde değiştirilir/saklanır; koşullu analiz ve blank bağlantısı korunur. |
| EN1948 B.7 | D25 PDF 50–53: kondensat kabı 200 mL su, bubbler 200 mL etilen glikol, PU–filtre–PU sırası, <20 °C ve 400 mL aseton + 400 mL toluen geri kazanımı ayrı. B.7.4/B.7.5 ekleme yerleri planla birlikte ele alınır. |
| PAH genel | D27 PDF 9 görüntüsü: §4.2(j) −7 °C/karanlıkta saklama, 1 hafta içinde ve tercihen 24 saatte ekstraksiyon. Bütün PAH kartlarına eklendi. Part2’nin farklı seçenekleriyle ortak yazılı plan gerekir. |
| PAH A | D27 PDF 10–13,20–22: parafinli filtre, uçucu hedefler için arka adsorban, temiz hava ünitesi 100 m³ değişim eşiği, manuel ≥10 dk akış ayarı, tipik süre/hacmin zorunlu eşik olmadığı ayrı anlatıldı. |
| PAH C | D27 PDF 15–17,27–30: soğutulmuş prob <40 °C, kondensat, iki katı adsorban arasında filtre. Şekil B.7’nin tek modüllü örneğiyle birebir cihaz eşleştirmesi iddia edilmez. Cam bağlantı, iç prob ve kondensat/yıkama fraksiyonları ayrı korunur. |

## Kaynak kimliği ve görsel kontrol

D25 adı TS olsa da gerçek kapak DS/EN 1948-1:2006 (24.07.2006), EN ile IDT’dir. Yeni alınan nüshanın Git blob kimliği arşiv D25 ile aynıdır: `9dc62a3d682002728198ee53287897d083f4320b`. SHA-256: `7ae8f5faad89bb66b9514da3a3a8a48e7f62fdaa4adaa6d67176c90ccac1fa0f`. PDF açık depoya eklenmedi.

Kaynak şekilleri ve kritik sayısal maddeler sayfa görüntülerinden de kontrol edildi. Yeni seyreltme şemaları özgün Türkçe ilke çizimleridir: temiz hava girişindeki ölçüm/filtre/adsorban, karıştırıcı ve tek çıkış gösterilir. VOC’nin fazla çıkışlı topolojisi korunur. Siklon için ayrı çizim sembolü eklendi.

## Kontrol kapsamı ve kalanlar

33 Python kontrolü; siklonun doğru konumu ve zorunluluğu, iki farklı seyreltme topolojisinin ayrımı, PU–filtre–PU sırası ve genel süre/kaçak hükümlerinin bütün ilgili varyantlara uygulanmasını kapsar. Mevcut Flutter testleri tüm kartları dar ekranda %200 yazı boyutuyla ve her dosya tabanlı çizimin yakınlaştırılmasını sınar. Android kabul testine üç yeni seyreltme kartının çevrimdışı açılması/yakınlaştırılması eklendi. Fiziksel telefon testi yapılmış sayılmaz.

EN1948 B.8 yüksek debili soğutulmuş prob örneğinde etoksi/metoksietanol yazımları ve ayrıntılı sıra henüz çözülmedi; bu örneğe kesin çözelti reçeteli kart eklenmedi. Parts2–3, tarihli EN13284-1 atfı, ulusal TS baskısı ve mevzuat eşleşmesi açıktır. PAH’ın bütün analitik yeterlilik koşulları tamamlanmadı. EN14789/14792/15058 için resmî kapsam/ön izlemeler tam metin yerine kullanılmaz.

ISO16911-1 ikinci baskısı 30 Kasım kontrolünde hâlâ 60.00 (under publication), planlı Aralık 2026: https://www.iso.org/standard/85707.html . EPA26A güncel eCFR karşılaştırması: https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-60/appendix-Appendix%20A-8%20to%20Part%2060 .

Nihai durum ve diğer açık işler: [teknik doğrulama matrisi](TEKNIK_DOGRULAMA_MATRISI.md).
