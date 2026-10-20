# E17 — Yeniden Üretilebilirlik ve Paylaşım Planı (öneri)

Tarih: 18 Ekim 2026. **Hiçbir öğe paylaşılmadı veya yüklenmedi.** "Şimdilik önerilen durum" sütunu öneridir; karar yazar ve kurumundur.

**Bilinen olgular:**
- **Kaynak veri:** Kaggle "Simargl2022", CC BY 4.0, sürüm 1 (13.05.2022) (`results/E14/raw/kaggle_simargl2022.json`).
- **Ara örneklem dosyaları:** `data/interim/simargl2022_sample_u0.05_seed20261018/*.parquet` dosyaları **IPV4_SRC_ADDR ve IPV4_DST_ADDR** sütunlarını içeriyor. Ayrıca `SOURCE_FILE`, `ROW_IDX`, `FILE_IDX` ve `SAMPLE_U` sütunları var (şema 18.10.2026'da okundu).
- **Tekilleştirme maskeleri:** `data/interim/dedup_v1/*.dup.npy` dosyaları satır başına boolean.
- **SHAP dosyaları:** `results/E6`, `results/E9` altındaki `.npz` dosyaları SHAP değerleri, satır indeksleri (`rows`), etiket ve tahmin içeriyor; ham özellik değerleri saklanmıyor.
- **XAI_NIDS deposu:** Lisans yok (`results/E16/raw/github_xai_nids.json`).

## Öğe bazında değerlendirme
| Öğe | Yeniden üretilebilirliğe katkı | Mahremiyet / yeniden eşleştirme riski | Lisans / izin | Gereken karar | Şimdilik önerilen durum |
|---|---|---|---|---|---|
| **Ham veri** (Kaggle CSV'leri) | En yüksek | **Yüksek:** IP adresleri dahil tüm alanlar | CC BY 4.0 yeniden dağıtıma genel izin verir; kişisel veri yükümlülüklerini kaldırmaz | Kurum (P3) | **Paylaşılmaz.** Kullanıcı Kaggle'dan indirir; ZIP SHA-256'ları eşleşmeyi doğrular |
| **Satır düzeyinde türetilmiş veri** (ara parquet örneklemleri, tekilleştirilmiş örneklem) | Yüksek | **Yüksek:** IP sütunları var. Silinse bile portlar, zaman alanları ve sayaçlarla orijinal veriye eşlenebilir | Türetilmiş eser (CC BY atfı) | Kurum (P3) | **Paylaşılmaz** |
| **Örneklem kimlikleri** (`SOURCE_FILE` + `ROW_IDX` + tekilleştirme bayrağı) | Yüksek. Kaggle dosyalarından aynı örneklem birebir kurulabilir | Orta–düşük. Yeni kişisel veri içermez ama orijinal satırı işaret eder | Atıf yeterli | Kurum veya danışman onayı | **Onaya kadar bekletilir.** Önerilen biçim: kaynak dosya adı, satır indeksi, U değeri |
| **Kod ve deney yapılandırmaları** (`src/xai_ids_audit/`, `configs/`, `tests/`) | Yüksek. Protokolün tamamı | Düşük. Kodda kişisel veri yok; yine de yayım öncesi tarama önerilir | **Lisans seçilmedi.** Lisans belirlenene kadar açık lisans atanmaz. XAI_NIDS kodu kopyalanmaz | Yazar / kurum (N4, N1) | **Lisans kararından sonra** paylaşılır |
| **Rastgelelik tohumları** (örnekleme SeedSequence([20261018, dosya_idx]); model tohumları 0–4) | Yüksek. Örnekleme ve bölme deterministik | Yok | — | Yok | Konfigürasyonlarla birlikte paylaşılabilir (kod kararıyla birlikte) |
| **Parmak izleri** (ZIP ve sonuç SHA-256'ları, `pre_hashes`) | Doğrulama sağlar | Yok | — | Yok | Paylaşılabilir. Yalnızca dosya adları ve karmalar içerir |
| **Toplulaştırılmış sonuçlar ve raporlar** (koşu başına metrikler, karışıklık matrisleri, özet tablolar) | Sonuçların denetimi | Düşük (satır düzeyi yok) | — | Yazar | Paylaşılabilir. Raporlar yayım öncesi ayrıca gözden geçirilmeli (iç notlar, Türkçe çalışma raporları) |
| **SHAP çıktıları** (`.npz`) | Açıklama analizlerinin tekrarı | Orta–düşük. Satır indeksleri üzerinden orijinal satırlara eşlenebilir | — | Kurum veya danışman | **Seçenekler:** (a) yalnızca özellik bazında toplulaştırılmış önemler; (b) satır indeksi çıkarılmış SHAP matrisleri; (c) onayla tam dosyalar. Şimdilik (a) önerilir |
| **Yazarların kodu** (`external/XAI_NIDS`) | Denetimin kaynağı | — | **Lisans yok** | Yazar (N1) | **Kopyalanmaz.** Commit 2ba38d3 ve bağlantı verilir |

## Önerilen paket (onay sonrası)
1. Kod + konfigürasyonlar + testler (lisans seçildikten sonra).
2. Tohumlar ve örnekleme tanımı.
3. Kaynak ZIP SHA-256'ları ve sonuç parmak izleri.
4. Koşu başına metrikler, karışıklık matrisleri, özet tablolar.
5. SHAP: özellik bazında toplulaştırılmış önemler.
6. Örneklem kimlikleri: **yalnızca kurum veya danışman onayıyla.**

**Bu paket neyi çözmez:**
- Kaggle kaynağına bağımlılık sürer. Sayfa değişirse veya kaldırılırsa örneklem kurulamaz.
- Kütüphane sürümleri değişirse sonuçlar küçük ölçüde kayabilir.
- Örneklem kimlikleri ve SHAP dosyaları için insan değerlendirmesi gerekir.

## Makale beyanı (taslak; onay olmadan kesin taahhüt değildir)
E15 Declarations'ta yer tutucu korunuyor. Önerilen ihtiyatlı metin `reports/E16_data_sharing_ethics_options.md` §4'te.
