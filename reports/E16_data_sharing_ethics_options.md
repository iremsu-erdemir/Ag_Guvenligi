# E16 — Veri Paylaşımı, IP Adresleri ve Etik/Mahremiyet Seçenekleri

Tarih: 18 Ekim 2026. **Nihai karar yazar ve kurum onayına bırakılmıştır.** Hiçbir veri bir depoya veya dış hizmete yüklenmedi.

## 1. Bilinen olgular
| Olgu | Kanıt |
|---|---|
| Kaynak veri Kaggle'da CC BY 4.0 lisansıyla dağıtılıyor (sahip: H2020 SIMARGL; sürüm 1, 13.05.2022) | `results/E14/raw/kaggle_simargl2022.json` |
| Dosyalarda `IPV4_SRC_ADDR` ve `IPV4_DST_ADDR` alanları var (akademik ağ adresleri; harici adresler de var, ör. 8.8.8.8 normal trafikte) | `results/data_audit/e3_diagnostics.json` (`top_ip_shares_by_class`) |
| Deneylerde IP adresleri özellik olarak kullanılmadı | E15 §4.4 |
| Yerel veri: `data/` ≈729 MB (ara örneklemler ve tekilleştirme kayıtları) | `du -sh data` |
| Yazarların kodu (XAI_NIDS) için açık lisans yok (`license: null`) | `results/E16/raw/github_xai_nids.json` |

## 2. Seçeneklerin karşılaştırılması
| Seçenek | Yeniden üretilebilirlik | Mahremiyet | Lisans | Sınırlamalar ve riskler |
|---|---|---|---|---|
| **A. Ham dosyaların yeniden dağıtımı** | En yüksek | **En riskli:** IP adresleri dahil tüm alanlar yeniden yayılır | CC BY 4.0 atıf koşuluyla yeniden dağıtıma genel olarak izin verir. Ama lisans, kişisel verinin işlenmesine ilişkin yükümlülükleri (ör. kurum politikası, veri koruma kuralları) ortadan kaldırmaz | Veri zaten Kaggle'da açık. Bu, ikinci bir kopyanın uygunluğunu kendiliğinden göstermez. Kaggle'daki kaynak değişirse veya kaldırılırsa ikinci kopya tek kaynak hâline gelir; bu sorumluluk doğurur |
| **B. Satır düzeyinde maskelenmiş/anonimleştirilmiş veri** (IP sütunları silinmiş veya karma ile değiştirilmiş) | Yüksek. Deneyler IP kullanmadığı için sonuçlar etkilenmez | Orta. IP'yi silmek veya maskelemek **tek başına bütün riski kaldırmaz**: portlar, zaman alanları ve akış sayaçları ile kamuya açık orijinal veri birleştirilerek satırlar yeniden eşlenebilir. Tuzsuz IP karması sözlük saldırısına açıktır | Türetilmiş eser; CC BY atfı gerekir | Anonimleştirme kalitesi bağımsız olarak değerlendirilmeli. Orijinal veri açık olduğu için yeniden eşleme riski yüksektir; mahremiyet kazancı sınırlıdır |
| **C. Örneklem kimlikleri** (dosya adı + satır indeksi veya satır karması) + kod | Yüksek. Kullanıcı Kaggle'dan indirdiği dosyalarla aynı örneklemi kurar; ZIP SHA-256'ları eşleşmeyi doğrular | Yüksek. Yeni kişisel veri yayılmaz. Satır karması, orijinal veriye sahip biri için yalnızca satırı tanımlar | Sorun yok (yalnızca atıf) | Kaggle verisi değişir veya kaldırılırsa çalışmaz. Kimlikler, kişisel veri içeren kaynağa bağımlılığı ortadan kaldırmaz. Satır karmalarının içerik sızdırma riski düşük ama sıfır değil |
| **D. Kod + konfigürasyonlar + örnekleme tohumu** (kimlik dosyası olmadan) | Orta–yüksek. Örnekleme deterministik (PCG64, SeedSequence([20261018, dosya_idx])); aynı dosyalarla yeniden üretilebilir | En yüksek | Kendi kodumuz için lisans seçimi yazara ait. XAI_NIDS kodu kopyalanmamalı (lisans yok) | Kütüphane sürümleri ve dosya sırası değişirse sonuçlar kayabilir. C ile birlikte daha güvenilir |
| **E. Parmak izleri** (ZIP ve sonuç dosyalarının SHA-256'ları) | Doğrulamaya yardım eder, tek başına üretmez | En yüksek | Sorun yok | Veri sağlamaz |
| **F. Toplulaştırılmış sonuçlar** (koşu başına metrikler, karışıklık matrisleri, SHAP önem özetleri) | Sonuçların denetimini sağlar; yeniden eğitimi sağlamaz | Yüksek. Metrik tabloları satır düzeyi içermez. SHAP `.npz` dosyaları satır düzeyinde: SHAP değerleri, satır indeksleri (`rows`), etiket ve tahmin içeriyor. Ham özellik değerleri ve IP alanı saklanmıyor (`results/E6/shap_fold_RF_ALL26_s0.npz` içeriği: shap, rows, y, pred, features, expected) | Sorun yok | SHAP dosyaları satır indeksleri üzerinden orijinal veriyle eşlenebilir. Paylaşılacaksa bu durum C ile aynı değerlendirmeye tabi |

## 3. İhtiyatlı öneri (karar değil)
- **Paylaşılabilecekler:** C + D + E + F birlikte. Ham veri ve satır düzeyinde türetilmiş veri (A, B) **paylaşılmaz**.
- **XAI_NIDS kodu:** Kopyalanmaz; commit karması ve bağlantı verilir.
- **Bu öneri neyi çözmez:**
  - Kaggle kaynağına bağımlılığı.
  - Örneklem kimliklerinin ve satır indeksi içeren SHAP dosyalarının uygunluk değerlendirmesini; bu değerlendirme insan incelemesi gerektirir.

## 4. Makalede kullanılabilecek ihtiyatlı veri beyanı (taslak; yazar onayı olmadan kesin taahhüt değildir)
> *Data and code availability.* The source data are publicly available from Kaggle ("Simargl2022", H2020 SIMARGL, CC BY 4.0). [IF APPROVED: Code, configuration files, sample identifiers and integrity checksums needed to rebuild the samples from the source files, together with per-run results, will be made available at [REPOSITORY URL] [ARCHIVAL DOI].] The source files contain IP addresses; we do not redistribute raw or row-level data. [FINAL WORDING SUBJECT TO AUTHOR/INSTITUTION DECISION]

## 5. Etik
- **Kullanılan veri:** Kamuya açık, önceden toplanmış ağ akışı verisi. İnsan katılımcı veya müdahale yok.
- **Ancak:**
  - Veri bir akademik ağın gerçek trafiğine ait IP adresleri içeriyor.
  - Birçok kurum, kamuya açık veriler için bile etik kurul muafiyetinin kurulca belirlenmesini veya belgelenmesini istiyor.
  - Hedef dergi etik beyanı zorunlu tutabilir.
- **Bu nedenle** "kamuya açık veri, dolayısıyla etik onay gerekmez" sonucuna otomatik olarak **varılmadı**.
- **Durum:** `NOT APPLICABLE — JUSTIFICATION REQUIRED`. Gerekçe kurum etik kurulu veya danışman tarafından doğrulanmalı.

## 6. Açık karar maddeleri
Ayrıntı: `reports/E16_decision_register.md`.
- **P3 (ADVISOR/INSTITUTION):** Hangi veri ürünlerinin paylaşılacağı.
- **P5 (ADVISOR/INSTITUTION):** Etik beyanının gerekçesi.
- **N1 (AUTHOR DECISION):** XAI_NIDS kodunun depoda yer alıp almayacağı.
- **N4 (AUTHOR DECISION):** Kendi kodumuz için lisans seçimi.
