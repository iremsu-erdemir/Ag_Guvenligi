# E12 — Çözülmemiş Yazar Kontrolleri

Tarih: 18 Ekim 2026. Bu liste, bu ortamda doğrulanamayan, tahminle doldurulmaması gereken veya yazar kararı gerektiren maddeleri içerir. Hiçbiri E12'de tahminle doldurulmadı.

**Öncelik:**
- **B**: gönderimi engeller.
- **Y**: yüksek öncelik; gönderimden önce yapılmalı.
- **O**: orta öncelik.
- **D**: düşük öncelik.

## A. Taslaktaki yer tutucular (yazar bilgisi)
| # | Yer | Yer tutucu | Öncelik |
|---|---|---|---|
| A1 | l.5 | `[AUTHOR NAMES]`, `[AFFILIATIONS]`, `[EMAIL]` | B |
| A2 | l.5 | `[TARGET JOURNAL/CONFERENCE]` (biçim, sözcük sınırı ve atıf stili buna bağlı) | B |
| A3 | l.5, l.189 | `[REPOSITORY URL]` / `[ARCHIVAL DOI]`: kod, konfigürasyonlar, koşu başına sonuçlar ve SHA-256 kayıtları | B |
| A4 | l.405 | nProbe belgesi `[ACCESS DATE]` | Y |
| A5 | l.411 | Yazılım atıf biçimi (`[Software citation format as required by the venue]`) | O |
| A6 | l.344 | `[AUTHOR DECISION REQUIRED]`: bulguların XAI-IDS yazarlarıyla paylaşılması | Y |
| A7 | l.44 | `[AUTHOR VERIFICATION REQUIRED]`: TON 2026 tablolarının yayımlanmış sürümde aynı olduğu | Y |
| A8 | — | Veri ve kod kullanılabilirlik beyanı, çıkar çatışması, finansman, yazar katkıları (CRediT), etik beyan: taslakta yok; hedef dergiye göre eklenmeli | B |
| A9 | — | Üretken yapay zekâ kullanım beyanı: birçok dergi istiyor; içeriği yazara ait karar | Y |

## B. Dış kaynak erişimi gerekenler
| # | Kaynak | Bu ortamda erişim | Neden gerekli | Öncelik |
|---|---|---|---|---|
| B1 | D'hooge vd. 2022a (DIMVA) tam metin | Yalnızca özet; özet metni yerelde arşivlenmedi | Taslakta iki doğrudan alıntı var (l.35); hedef port bulgusunun tartışması buna dayanıyor | Y |
| B2 | Komisarek vd. 2022 (ARES) tam metin ve künye | Yalnızca özet; **yerel Crossref/OpenAlex kaydı yok** | Veri sürümü iddiası (Özet l.13, §4.1). FIRST/LAST_SWITCHED'ın nasıl dışa aktarıldığı ve DoS/PortScan zaman pencereleri bu kaynakta doğrulanabilir | Y |
| B3 | Arreche vd. 2026 TON, yayımlanmış sürüm | Yalnızca arXiv sürümü | l.44 ve l.334'teki L4_SRC_PORT/FLOW_ID iddiası | Y |
| B4 | Cantone 2024, Goldschmidt 2025, Sarhan 2021/2022 yayımlanmış sürümleri | arXiv sürümleri okundu | Atıf yapılan ön işleme ve veri kümesi ifadelerinin aynı olduğunu teyit etmek | D |
| B5 | Apruzzese 2023 ve Flood 2024 sayfa numaraları; Arp 2022, Pendlebury 2019 (USENIX) ve Ke 2017 (NeurIPS) bibtex kayıtları | Sayfa ve yazar bilgisi yerel kayıtta yok | Künye doğruluğu | D |
| B6 | Sistematik arama (Scholar, Scopus, WoS, IEEE Xplore) | Erişim yok | "In the sources we examined … we did not find" ifadelerinin (l.46, l.74) kapsamı. Özellikle Simargl2022 kullanan başka çalışmalar ve kaynak/hedef port ablasyonu | Y |
| B7 | Kaggle "Simargl2022" sayfasının indirme tarihi ve sürümü | Sayfa sürümü kaydedilmemiş olabilir | Veri sürümünün tekrarlanabilirliği | O |

## C. Yazar kararı veya yazar doğrulaması gerektiren içerik noktaları
| # | Konu | Durum | Öneri | Öncelik |
|---|---|---|---|---|
| C1 | E0 yeniden üretimi ile E1–E9 verisi | §4.2 deney verisini 243.743 satır olarak veriyor. E0 (§6.1) ise tekilleştirilmemiş 301.472 satırlık %1 örneklemi ve kodun "full data scaling + test oversampling" sırasını kullandı | §6.1'de E0 protokolünü ayrı tanımlamak (bkz. denetim raporu M1–M2). Metin yazara ait | Y |
| C2 | E5 raporundaki 17 Mart ifadesi (önceki rapor) | E11'de saptandı (C1); rapor değiştirilmedi | Düzeltme notu eklenip eklenmeyeceği yazar kararı | D |
| C3 | Zaman pencereleri ifadesi | Taslak l.135 ve `reports/E3_data_diagnostics.md` "sabit günlük pencereler" diyor. Veri gün bazında farklı başlangıç ve süreler gösteriyor (ör. DoS 15 Mart 11:42–11:58, 16 Mart 09:00–09:04 UTC) | İfadeyi düzeltmek; E3 raporuna not eklenip eklenmeyeceği yazar kararı | O |
| C4 | Başlık, RQ sırası ve bölüm başlıkları | Merkezî katkı A (RQ4) en sonda; bölüm başlıklarında B ve C karışıyor | `reports/E12_final_quality_audit.md` §4'teki önerilerden birinin seçilmesi | O |
| C5 | Ton (XAI-IDS yazarlarına yönelik) | Taslakta "not a judgement on the authors' intentions" var | Yazarlarla iletişim (A6) sonrasında son ton kararı | O |
| C6 | Hiperparametre ve %1 örneklem kısıtları | Sınırlılık olarak raporlanıyor | Hedef dergi için yeterli olup olmadığı yazar/danışman kararı (yeni deney E12 kapsamı dışında) | O |
| C7 | 0,880 mi 0,879 mu | Dört katlama ortalaması 0,87948. Taslakta 0,880 (yuvarlanmış 0,8795'in yeniden yuvarlanması) | 0,879 veya 0,8795 kullanılması önerilir; Özet, Tablo 3, Tablo 4 ve Türkçe özet birlikte değiştirilmeli | D |

## D. Bu ortamda doğrulanamayan iddialar (taslakta bu sınırla birlikte duruyor)
- FIRST/LAST_SWITCHED'ın epoch/takvim zamanı yorumu: doğrulanmadı. Taslak bunu açıkça belirtiyor.
- LightGBM'in dosya dışı PortScan başarısızlığının nedeni: test edilmedi. Taslak "consistent with, but do not demonstrate" diyor.
- E9'da başarısız SHAP koşusunun nedeni: belirlenemedi.
- XAI-IDS'teki LightGBM top-15 farkının (0,55 ve bizim 0,999) nedeni ve hangi kod sürümünün hangi yayımlanmış sonucu ürettiği: belirlenemedi.
- "No training DoS has this profile" (l.302): Saklanan kontrol, 15 Mart DoS vektörlerini eğitim *Normal* vektörleriyle karşılaştırıyor. Eğitim DoS'una benzemezlik KS = 1,0 bulgusuna dayanıyor. İfade bu kanıta göre yeniden yazılmalı.
- Hedef portun başka ağlara aktarılabilirliği: test edilmedi. Taslak bunu açıkça belirtiyor.
