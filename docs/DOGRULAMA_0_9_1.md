# 0.9.1 — eski eğitim notlarının kaynak kartlarıyla eşleştirilmesi

30 Kasım 2026. 0.9.0’ın altı yeni varyantı, 51 kart, 43 çizim ve 225 soru korunur. Eğitim notlarında aynı yöntem için kalan çelişkili eski sayılar düzeltilmiştir.

Eski aktarımda dioksin blankında probun bacaya sokulması, EPA29 cıva şişe sırası, VOC kırılma oranının yalnız ana tabakaya bölünmesi ve EPA4’te farklı referans koşul katsayılarının bağlamsız sunulması vardı. Yöntem kartlarıyla çelişen bu ikinci talimat yolu artık kaynak izli kartlardan üretilir. Ana metni eksik olan eğitim/talimat aktarımları ayrı etiketlenir; eksik EN gaz standartları ISO12039 ile tamamlanmış sayılmaz.

Ölçüm yeri eğitim notundaki ortak “15–20°” ifadesi de kaldırıldı: EPA1 ortalama mutlak açı ile EN ISO16911 noktasal 15° koşulu ayrıdır; nokta artırmak otomatik uygunluk sağlamaz. ISO12141 eğitim notunda eski baskının nokta/mesafe sayıları 2024 talimatı gibi sunulmaz.

`scripts/sync_education_notes.py`, `build_field_guide.py` ve `sync_en_catalog.py` sonrasında çalıştırılır. Aynı yöntem birden çok eğitim dosyasında bulunduğunda uygulama özdeş notları tekrar göstermez. Teknik karşılaştırması tamamlanmamış arşiv görselleri başlığı açılarak incelenir; kaynak kontrollü yeni tren çizimleri parametre rehberinde açıkça ayrı tutulur. Ses kayıtları korunur ve tam teknik karşılaştırmalarının tamamlanmadığı kendi oynatıcılarında belirtilir.

Yerel 34 Python kontrolü geçti. Flutter’a gerçek katalog yüklemesinde eğitim özeti ve tekrar kontrolü eklendi. Flutter/Android sonucu ilgili commit’in Actions kayıtlarından doğrulanır. Fiziksel telefon testi yapılmadı. Bu düzeltme bütün standartların, tüm görsellerin veya ses kayıtlarının nihai teknik onayı değildir.

Açık teknik işler: [matris](TEKNIK_DOGRULAMA_MATRISI.md). Yeni varyantların kaynakları: [0.9.0](DOGRULAMA_0_9_0.md).
