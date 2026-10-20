# E20 — SHAP Kapsam Denetimi

Tarih: 18 Ekim 2026 · Denetlenen: `reports/E19_manuscript_revision.md` · Yeni taslak: `reports/E20_manuscript_revision.md`.

**Okunan kaynaklar:**
- E19 raporları ve kanıt dosyaları.
- `results/E9/summary_tables.md`, `reports/E3_E6_report.md`, `reports/E9_SHAP_source_port_report.md`, `reports/E18_shap_summary_plan.md`.
- `results/E6/stability.csv`, `results/E6/rank_similarity.csv`, `results/E9/stability.csv`, `results/E9/rank_similarity.csv`.
- Hesap kodu: `src/xai_ids_audit/shap_e3e6_summarize.py` l.80–108; `src/xai_ids_audit/e9_summarize.py` (AV, avg, avg4 tanımları).

**Eksik dosya:** İstenen `results/E19/numeric_check_E19.csv` **mevcut değil**. E19'da oluşturulan dosyanın adı `results/E19/numeric_claim_check_E19.csv`; yerine bu dosya okundu.

**Yeniden hesaplama yok.** Sıra katsayıları yeniden hesaplanmadı; mevcut tablolar ve kod okundu.

## 1. Hangi sıra benzerlikleri nasıl hesaplandı?
| Tablo | Hesap | Tohum kapsamı | Kaynak kod |
|---|---|---|---|
| `results/E6/stability.csv` | Her tohum çifti için ayrı ayrı τ_b ve ρ; ortalama ve en düşük değer | E6: 3 tohum (3 çift) | `shap_e3e6_summarize.py` l.87–95 (`itertools.combinations(seeds, 2)`) |
| `results/E6/rank_similarity.csv` | **Tohum ortalamalı önemler** üzerinden: `avg[c] = mean_s mean_abs_shap[c, s]`, sonra sıralama | E6: 3 tohum (ham önem ortalaması) | l.81–85 ve l.97–105 |
| `results/E9/stability.csv` | Tohum çiftleri | RF ve LGBM P1: 0–2. **LGBM fold: yalnızca 0 ve 2** (1 çift) | `e9_summarize.py` (`AV`) |
| `results/E9/rank_similarity.csv` | Tohum ortalamalı önemler (`avg`, `avg4`), mevcut tohumlar üzerinden | LGBM fold: 0 ve 2 (M5_SRC ve M4 referansı); diğerleri 0–2 | `e9_summarize.py` (`avg`, `avg4`) |

**Doğrulanan sınırlama:**
- LightGBM ALL26_M4 fold 19 Mart koşulunda tohum başına toplam büyüklük (Σ mean|SHAP|) şöyle: tohum 0 için 1194,76; tohum 1 için 5,61; tohum 2 için 521,41 (`results/E19/shap_seed_scope_check.csv`).
- Ham önemler ortalandığında katkı ağırlıkları yaklaşık %69,4 / %0,3 / %30,3 oluyor. Bu oranlar aynı değerlerden aritmetikle hesaplandı; yeni SHAP hesabı değil.
- Sonuç: E6'da tohum ortalamalı her karşılaştırmada bu koşulun önem vektörü fiilen tohum 0 ve 2'yi yansıtıyor.
- Diğer tüm koşullarda tohum başına büyüklükler tutarlı: LGBM 5,3–7,2, RF 0,36–0,48 (`results/E18/shap_feature_importance_per_run.csv`).

**Etkilenen E6 satırları** (`rank_similarity.csv`):

| Karşılaştırma | τ_b |
|---|---|
| "ALL26 vs ALL26_M4, fold, LGBM" | 0,724 |
| "random vs fold 03-19, LGBM, ALL26_M4" | 0,858 |
| "RF vs LGBM, fold, ALL26_M4" | 0,556 |

## 2. İddia bazında denetim
| # | İddia (E19 konumu) | Kaynak | Model, koşul, özellik kümesi | Tohum kapsamı ve özetleme | Tespit edilen sorun | Yapılan düzeltme (E20) | Kalan belirsizlik |
|---|---|---|---|---|---|---|---|
| 1 | Özet l.28: "TreeSHAP attribution rankings were stable across seeds and similar across protocols…" | `results/E6/stability.csv`; `rank_similarity.csv` | E6, RF ve LGBM, ALL26 ve M4 | Sıra kararlılığı: tohum çiftleri (3 tohum). Protokol benzerliği: tohum ortalamalı | İddia sıralar için geçerli; ama özet, LGBM M4'teki tohuma bağlı pay farkını hiç anmıyordu (E19 N3) | "; attribution shares, however, differed strongly between seeds for one LightGBM model" eklendi | — |
| 2 | Türkçe özet l.465 | Aynı | Aynı | Aynı | Aynı | Karşılık gelen Türkçe cümle eklendi | — |
| 3 | §5.2 "Measures" | Hesap kodu (§1) | Tüm SHAP karşılaştırmaları | — | Yöntem bölümü kararlılığın tohum çiftleriyle, karşılaştırmaların tohum ortalamalı önemlerle yapıldığını söylemiyordu | Hesap biçimi ve "büyük katkılı tohumlar daha çok ağırlık taşır" notu eklendi | — |
| 4 | §8 "rankings were stable across seeds (Kendall τ_b 0.80–0.95)" | `results/E6/stability.csv` (`kendall_mean` 0,80–0,95) | E6, 8 koşul | Tohum çiftleri; tüm tohumlar dahil. LGBM fold M4 ortalama 0,899, en düşük 0,858 | Hesap türü belirsizdi | "pairwise Kendall τ_b, mean 0.80–0.95" | Sıra kararlılığı yüksek, pay kararlılığı değil (LGBM M4). §8'de birlikte raporlanıyor |
| 5 | §8 "similar between P1 and P2 (τ_b 0.84–0.89)" | `results/E6/rank_similarity.csv` ("random vs fold 03-19": 0,837 / 0,849 / 0,886 / 0,858) | E6, RF ve LGBM, ALL26 ve M4 | **Tohum ortalamalı**; LGBM M4 değeri (0,858) fiilen tohum 0 ve 2'ye dayanıyor | Tüm tohumlarda gözlenen bir benzerlik gibi okunabiliyordu | Tohum ortalamalı hesaplandığı ve LGBM M4'te ortalamayı tohum 0 ile 2'nin belirlediği aynı maddede eklendi | Tohum bazında P1–P2 benzerliği hesaplanmadı (yeniden hesap yasak; E20 kapsamı dışı) |
| 6 | §8 "RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62)" | Aynı tablo ("RF vs LGBM": 0,533 / 0,618 / 0,533 / 0,556) | E6 | Tohum ortalamalı; fold M4 satırı LGBM için tohum 0 ve 2 baskın | Hesap türü yoktu | "(…, on seed-averaged importances)" | Aynı |
| 7 | §8 "What we add is stability across protocols and ablations" | — | — | — | Sıra benzerliği tek başına "açıklama kararlılığı" gibi sunuluyordu | "rank agreement across protocols and ablations, examined alongside performance and attribution shares" | — |
| 8 | §8 RF: L4_SRC_PORT payı 0,031 / 0,097; τ_b 0,93–0,96 | `results/E9/summary_tables.md`; `rank_similarity.csv` | RF, M4 ve M5_SRC, P1 ve fold | Tohum 0–2; RF büyüklükleri tutarlı | Tohum kapsamı yazılı değildi | "*RF (seeds 0–2):*" | — |
| 9 | §8 "P1–P2 agreement … RF 0.849→0.912; LightGBM 0.867→0.922" | `results/E9/rank_similarity.csv` | RF ve LGBM, M4 (E6) → M5_SRC | RF: 0–2. LGBM: P1 0–2; fold 0 ve 2 (M4 referansı da aynı tohumlarla, `avg4`). Tohum ortalamalı | LGBM tohum kapsamı yalnızca sonraki paragrafta vardı (E19 N2) | Tohum kapsamı aynı cümlede verildi | Fold tarafında yalnızca 2 tohum |
| 10 | §8 "M4–M5_SRC rank agreement for LightGBM in fold 19 March was τ_b = 0.824" | `results/E9/rank_similarity.csv` | LGBM, fold, M4 ile M5_SRC | Tohum 0 ve 2, ortalamalı | Tohum kapsamı aynı cümlede yoktu | "(seeds 0 and 2)" | — |
| 11 | §8 LightGBM M4 maddesi (E19'da düzeltildi): 0,807/0,184 tohum 0 ve 2; tohum 1 için 0,043; yaklaşık 100 kat; macro-F1 0,625–0,626; PortScan ≤0,001 | `results/E19/shap_seed_scope_check.csv`; `results/E8/per_run_fold.csv` | LGBM, M4, fold 19 Mart | Açıkça belirtilmiş | Sorun yok. Başarım cümlesi yalnızca bu koşul ve tohum 0–2 için. Neden açıklaması yok; nedensellik iddiası yok | **Değişmedi** | Tohum 1'in neden farklı olduğu bilinmiyor (yeniden eğitim gerekir; ayrı onay) |
| 12 | §8 Interpretation (E19) | Aynı | Aynı | — | Sorun yok | **Değişmedi** | — |
| 13 | §9 RQ4: "Explanations can be stable without being evidence of transfer." | §8 | — | — | "Explanations" sıra kararlılığını açıklama kararlılığı gibi genelliyordu | "Attribution rankings can be stable … and stable rankings coexisted with seed-dependent attribution shares for one LightGBM model (Section 8)" | — |
| 14 | §8 G4 grup payı 0,132–0,154; port payı 0,16–0,27 | `results/E18/shap_group_shares.csv`; E12 | E6 | Tohum bazında payların ortalaması (3 tohum) | Sorun bulunmadı | Değişmedi | Port payı ortalamasına LGBM M4 tohum 1 de dahil; ortalama raporlanan aralıkta |
| 15 | §10 SHAP sınırlılığı (E19) ve "SHAP results cover one fold" | — | — | — | Sorun yok | Değişmedi | — |
| 16 | §11 Sonuç | — | — | — | SHAP iddiası yok (yalnızca gelecek çalışma maddesi) | Değişmedi | — |

## 3. Özet ve sonuç bölümlerinin değerlendirmesi
- **Özet:** Sıra kararlılığı iddiası doğruydu. Ancak pay düzeyindeki tohum farkı hiç anılmadığı için gereğinden geniş okunabiliyordu; düzeltildi (#1, #2).
- **Sonuç bölümü:** SHAP iddiası içermiyor.
- **Kontrol edilen kısıtlar:**
  - 0,807 ve 0,184 hiçbir yerde tüm tohumlara ait gibi sunulmuyor.
  - Yaklaşık 100 kat büyüklük farkı bağlamıyla birlikte veriliyor.
  - Benzer başarım ve farklı SHAP dağılımı nedensellik olarak sunulmuyor.
  - Tohum farkı için bir açıklama önerilmiyor.

## 4. Sayısal kontrol durumu
Kaynak: `results/E20/numeric_claim_check_E20.csv`.

| Durum | E19 | E20 |
|---|---|---|
| doğrulandı | 146 | 143 |
| taslakta bulunamadı | 1 (S16) | 4 (S1, S3, S13, S16) |
| tutarsız (sabit kodlu eski kayıt) | 3 (E0h, D21, D22) | 3 (aynı) |
| doğrulanamadı (sabit kodlu eski kayıt) | 1 (X13) | 1 (aynı) |

**"Taslakta bulunamadı" kayıtları (S1, S3, S13, S16):** Betik eski cümle parçasını arıyor; cümleler yeniden ifade edildiği için bulamıyor. Değerlerin dördü de E20'de birebir duruyor ("mean 0.80–0.95", "τ_b 0.53–0.62", "0.849→0.912", "0.867→0.922", "share of 0.807 and L4_SRC_PORT 0.184"). Yeniden hesaplanan değerler de aynı. **Yeni hata değil.**

**Dört eski kayıt (E0h, D21, D22, X13):** E12'de sabit "tutarsız" veya "doğrulanamadı" olarak kodlanmış eski ifadeler. E20'de bu ifadelerin hiçbiri yok (grep: 0 eşleşme): "This gives 243,743 rows", "differ by about 86,400 s", "about 08:20–10:55 UTC for PortScan", "No training DoS has this profile". Düzeltilmiş hâlleri E13'ten beri taslakta. **Yeni hata değil.**
