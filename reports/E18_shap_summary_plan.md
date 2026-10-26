# E18 — SHAP Özetleri Planı

Tarih: 18 Ekim 2026. **Yeni model eğitimi ve yeni SHAP hesaplaması yapılmadı.** Özetler yalnızca kayıtlı E6 ve E9 SHAP matrislerinden, mevcut özetleyicilerle aynı formüllerle üretildi.

**Önerilen durum:** Tüm E18 SHAP özetleri `HOLD FOR REVIEW`. Hiçbiri kendiliğinden paylaşılabilir veya yayıma hazır sayılmaz.

## 1. Makaleyi destekleyen mevcut SHAP sonuçları
| Taslak iddiası (E15 §8) | Kaynak |
|---|---|
| G4 grup payı 0,132–0,154 | E6 `.npz`; `reports/E3_E6_report.md` |
| Tohumlar arası τ_b 0,80–0,95; P1 ve P2 arası 0,84–0,89; RF ve LGBM arası 0,53–0,62 | `results/E6/stability.csv`, `rank_similarity.csv` |
| LGBM port grup payı 0,16–0,27 | E6 `.npz` |
| E9: M5_SRC payları; P1–P2 τ 0,849→0,912 ve 0,867→0,922; M4 ile M5_SRC arası τ 0,824 | `results/E9/per_run_importance.csv`, `rank_similarity.csv` |
| LGBM fold M4: süre 0,807, L4_SRC_PORT 0,184 | E6 `.npz`, **yalnızca tohum 0 ve 2** (bkz. §5) |

## 2. Satır düzeyiyle ilişki kurabilecek çıktılar
| Dosya | Alanlar | Risk |
|---|---|---|
| `results/E6/shap_*.npz` (24) | `shap` (900 × özellik × 3), **`rows`** (orijinal satır indeksleri), `y`, `pred`, `features`, `expected` | `rows` açıklanan satırları örneklemdeki konumlarına bağlar. Kamuya açık ham veri ve örnekleme tanımıyla orijinal satırlar (IP dahil) bulunabilir |
| `results/E9/shap_*.npz` (11) | `shap`, **`rows`**, `features`, `expected` | Aynı |
| `results/E9/diagnostic_only/*.npz` | Aynı | Protokol gereği analiz dışı; paylaşılmamalı |

Ham özellik değerleri bu dosyalarda saklanmıyor.

## 3. Yalnızca mevcut sonuçlardan üretilen özetler (`results/E18/`)
Üreten betik: `results/E18/build_shap_summaries.py`. Yalnızca `shap` ve `features` dizilerini okur; `rows`, `y` ve `pred` okunmaz veya aktarılmaz. Çıktılarda satır kimliği, etiket, tahmin, ham değer veya IP sütunu olmadığı betikte doğrulanıyor.

| Dosya | İçerik | Formül | Yeniden üretilebilirliğe katkı |
|---|---|---|---|
| `shap_feature_importance_per_run.csv` (807 satır) | 35 koşu (E6: 24, E9: 11) × özellik: ortalama \|SHAP\|, pay, sıra, sınıf bazında ortalama \|SHAP\|, açıklanan satır **sayısı** | mean_abs = satırlar ve sınıflar üzerinden ortalama \|φ\|; pay = mean_abs / Σ mean_abs (`shap_e3e6_summarize.py` ve `e9_summarize.py` ile aynı) | §8'deki tüm pay ve sıra iddialarının denetimi |
| `shap_feature_importance_by_condition.csv` (276 satır) | Koşul (deney × protokol × model × özellik kümesi) başına tohum ortalaması, en düşük ve en yüksek pay, sıra aralığı | Tohum bazında payların ortalaması/min/max | Tohum değişkenliğini görünür kılar |
| `shap_group_shares.csv` (63 satır) | G4 (FIRST/LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID) ve PORTS grup payları; tohum bazında ve ortalama | ort. \|Σ_{f∈G} φ\| / ort. Σ_f \|φ\| (E6 ile aynı) | G4 0,132–0,154 ve port payı iddiaları |
| `shap_rank_stability_summary.csv` (34 satır) | E6/E9 `stability.csv` ve `rank_similarity.csv` satırları, kaynak dosya sütunuyla | **Yeni hesap yok**; mevcut değerlerin birleştirilmesi | τ_b, ρ, top-5 ortaklığı |

**Doğrulama:**
- E9 payları yeniden hesaplanıp `results/E9/per_run_importance.csv` ile karşılaştırıldı: en büyük fark 9,9·10⁻¹⁷.
- E6 G4 grup payları raporlananlarla aynı: RF 0,145/0,154; LGBM 0,153/0,132.

## 4. Toplulaştırılmış verinin dolaylı bilgi riski
- **Düşük risk:** Özellik düzeyindeki ortalamalar tek bir satırı veya IP adresini açığa vurmuyor.
- **Sınırlı dolaylı bilgi:**
  - Sınıf bazında ortalama \|SHAP\| değerleri, port ve zaman alanlarının sınıf ayrımındaki rolünü gösteriyor. Bu, veri kümesinin yapısı hakkında bilgi verir; makale zaten bunu tartışıyor.
  - Açıklanan satır sayıları (900, 267, 272) örnekleme tasarımını açıklar; kişisel bilgi değildir.
- **Öneri:** Kurum incelemesinden sonra dördü de paylaşılabilir aday. Satır indeksli `.npz` dosyaları ise ayrı onaya bağlı kalmalı (E17 B2).

## 5. Bu özetlerle ortaya çıkan bir tutarlılık sorunu
LightGBM, fold 19 Mart, M4 (E6) için tohum bazında paylar:

| Özellik | Tohum 0 | Tohum 1 | Tohum 2 |
|---|---|---|---|
| FLOW_DURATION_MILLISECONDS | 0,831 | **0,043** | 0,751 |
| L4_SRC_PORT | 0,161 | 0,085 | 0,235 |
| L4_DST_PORT | 0,004 | **0,196** | 0,005 |
| TCP_WIN_SCALE_IN | 0,001 | 0,138 | 0,002 |

- **Taslaktaki ifade:** E15 §8 "the M4 explanation was concentrated on two features (flow duration 0.807, L4_SRC_PORT 0.184; all others <0.005)" diyor.
- **Dayanak:** Bu değerler, E9 karşılaştırması için kullanılabilen **tohum 0 ve 2**'nin ortalamasından (`reports/E9_SHAP_source_port_report.md` §1). E12'de de böyle doğrulanmıştı.
- **Eksik olan:** Aynı modelin E6'daki **tohum 1** açıklaması yoğunlaşmış değil. Taslak bunu belirtmiyor; "concentrated" ifadesi üç tohumun ikisinde geçerli.
- **Neden bu tohum dışarıda:** E9'da tohum 1 için M5_SRC koşusu başarısız olmuştu. M4 tarafında tohum 1 E6'da mevcut.
- **E18'de yapılan:** Taslak **değiştirilmedi**. Konu `reports/E18_remaining_issues.md` listesine **yüksek öncelikli metin sorunu** olarak eklendi. Önerilen düzeltme orada.
- **Bilgi notu:** E6 kararlılık tablosu bu koşulda tohumlar arası Kendall τ_b en düşük 0,858 veriyor. Sıra kararlılığı yüksek görünürken pay yoğunlaşması tohuma bağlı. Taslağın "rank measures can hide concentration" uyarısıyla tutarlı, ama bu kez tohumlar arasında geçerli.
