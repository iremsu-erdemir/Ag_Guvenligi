# E30 — İddia Denetimi

Tarih: 19 Ekim 2026 · Denetlenen: `reports/E30_manuscript_revision.md`.

**Kapsam:**
- Özette, yöntemde ve tartışmada SHAP ile ilgili bütün cümleler, §8'in tamamı, §10'daki SHAP maddeleri, Türkçe özet ve sonuç bölümü.
- SHAP dışı iddialar E30'da değişmedi. Onların kanıt düzeyi `reports/E26_claim_evidence_audit.md` dosyasında; burada yeniden denetlenmedi.

**Sınıflar:**
- **D:** doğrudan destekleniyor;
- **K:** kısmen destekleniyor;
- **Ü:** doğrulanamıyor;
- **Ç:** mevcut kanıtla çelişiyor.

**Dayanak kısaltmaları:**
- **E29R:** `reports/E29_SHAP_seedwise_similarity_report.md`
- **NC:** `results/E30/numeric_check_E30.csv`
- **SC:** `results/E19/shap_seed_scope_check.csv`

## 1. Özet ve Türkçe özet
| # | Cümle (kısaltılmış) | Sınıf | Dayanak ve not |
|---|---|---|---|
| A1 | "In the analysed SHAP records (random split and one hold-out fold, three seeds), TreeSHAP attribution rankings were largely similar between seeds (pairwise Kendall τ_b 0.74–0.97) and between protocols for the same seed (0.78–0.97)" | **D** | E29R §2, §5; NC N3b, N6. Kapsam cümlede yazılı. "Largely similar" nitel bir ifade; aralık açıkça verildi |
| A2 | "…also where performance differed strongly" | **D** | ALL26 fold 19 Mart macro-F1 0,626 (RF, Tablo 3), P1'de ≈1,0. E29R §5'te ALL26 için de P1–P2 aynı tohumda 0,78–0,88 |
| A3 | "Similar rankings did not imply similar attribution shares: for one LightGBM model, shares and total attribution magnitudes differed strongly between seeds." | **D** | E29R §3; NC N14–N16 |
| A4 | "In the one hold-out fold examined, global attribution shares did not anticipate the effect of removing a feature group." | **K** | E30'da değişmedi. Dayanak E6 grup payları ve E5/E7 başarımı (E26 C28–C29: kısmi). E29 bu ilişkiyi sınamadı |
| A5 | Türkçe "Açıklamalar" | A1–A4 ile aynı | İçerik eşdeğer; NC N19–N20 |

## 2. Yöntem (§5.2)
| # | Cümle | Sınıf | Dayanak |
|---|---|---|---|
| M1 | Kararlılık tohum çiftleriyle; karşılaştırmalar tohum ortalamalı; büyük katkılı tohumlar daha çok ağırlık taşır | **D** | Kod; E29 doğrulaması 119/119 PASS |
| M2 | "A later re-analysis of the stored SHAP values (no SHAP value was recomputed) adds: (i) all 34 within-condition seed pairs (…)" | **D** | `results/E29/preflight_inventory.csv`; E29R §1–2; NC N2 |
| M3 | (ii)–(iv): sıfır özellikler çıkarılmış τ_b, aynı tohumlu karşılaştırmalar, toplam varyasyon uzaklığı ve büyüklük oranı tanımları | **D** | `reports/E29_preflight_audit.md` §3 (hesaplamadan önce sabitlendi) |

## 3. §8 SHAP analizleri
| # | Cümle | Sınıf | Dayanak ve not |
|---|---|---|---|
| S1 | G4 grup payı 0,132–0,154; P1 ile P2'de benzer | **K** | E26 C28 (kısmi; tek katlama). E30'da değişmedi |
| S2 | "Shares do not predict removal effects…" (+0,0014 vs 0,626→0,868) | **K** | E26 C29. Tek katlama, tek model. Değişmedi |
| S3 | "over the 24 seed pairs … τ_b was 0.74–0.97 (condition means 0.80–0.95), and two seeds shared at least four of their top-5 features in every pair" | **D** | NC N1, N3–N5 |
| S4 | "similar between P1 and P2 (τ_b 0.84–0.89 on seed-averaged importances; 0.78–0.97 when each seed is compared under both protocols)" | **D** | NC N6, R1 |
| S5 | "seed-averaged values are dominated by seeds 0 and 2" (LGBM M4 fold) | **D** | SC (büyüklükler 1194,76 / 5,61 / 521,41) |
| S6 | Dört özelliğin her kayıtta tam sıfır olması; bağların τ_b'yi yükseltmesi; sıfırlar çıkarılınca τ_b'nin düşmesi (0,01–0,10, ortalama 0,042; 0,65–0,96) | **D** | NC N7–N9. "Yükseltir" ifadesi τ_b tanımından ve her çiftte gözlenen düşüşten |
| S7 | "The lower values reflect the set of compared features; they are not by themselves evidence of less stable models." | **D** | Aynı SHAP değerleri, yalnızca farklı karşılaştırma kümesi (E29 ön denetim §3.2 S1). Model davranışı hakkında yeni iddia yok |
| S8 | Port grup payı 0,16–0,27 (LGBM) | **K** | E26 C32 (kısmi). Değişmedi |
| S9 | "RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62 …; 0.48–0.65 for the same seed, ALL26 and M4)" | **D** | NC N10, R2 |
| S10 | Relation to E-XAI | **K** | Literatür iddiası; E26 C34 (kısmi). Değişmedi |
| S11 | RF: L4_SRC_PORT payı 0,031 / 0,097; TCP pencere özelliklerine kayma; "changed little (τ_b 0.93–0.96 …; 0.88–0.96 for the same seed)" | **D** | NC N11, R3; paylar `results/E9/summary_tables.md`. "Changed little" iki aralıkla birlikte veriliyor |
| S12 | LGBM M4 fold: tohum 0 ve 2'de 0,807 / 0,184; tohum 1 için 0,043 / 0,196 / 0,138 / 0,129; büyüklükler; üç tohumda 0,805 / 0,183 | **D** | `results/E29/e20_claim_values.csv` (C8); SC |
| S13 | "Held-out performance was nearly identical in the three seeds (macro-F1 0.625–0.626; PortScan recall ≤0.001)" | **D** | E8/E5 kayıtları (E19/E20 denetimi). E29 kapsamı dışında; değişmedi |
| S14 | M5_SRC açıklaması TCP pencere özellikleri, L4_DST_PORT ve IN_BYTES'a yayılmış | **D** | `results/E9/summary_tables.md`. Değişmedi |
| S15 | P1–P2 uyumu kaynak port çıkarılınca arttı; "also holds for each seed compared separately (RF: 3 of 3 seeds; LightGBM: both available seeds)" | **D** | NC N12, R4, R5 |
| S16 | τ_b = 0,824 "(0.84 and 0.80 for each seed) despite very different shares" | **D** | NC N13, R6. Paylar: E29 C10 (FLOW_DURATION 0,83 → 0,04) |
| S17 | Tohum 1 ile tohum 0 ve 2 arasında τ_b 0,87 ve 0,86; uzaklık 0,86; oranlar 213 ve 93; tohum 0 ile 2 arasında 2,3 ve 0,08; diğer 31 çiftte ≤ 0,11 ve ≤ %4 | **D** | NC N14–N18 |
| S18 | "Why seed 1 differs is unknown; the models were not re-fitted." | **D** | E20 S-b; E29 R3 |
| S19 | Failed run: additivity, tanı değerleri, 12 koşudan 11'i | **D** | `results/E9/run_status.csv`; E29 C11 |
| S20 | Interpretation: ilişki, nedensellik değil; tohum 1 yoğunlaşma olmadan da aynı derecede kötü aktarıyor | **D** | S12, S13. Nedensellik iddiası yok |

## 4. Tartışma, sınırlılıklar ve sonuç
| # | Cümle | Sınıf | Dayanak ve not |
|---|---|---|---|
| D1 | RQ4: "global SHAP shares and rank stability did not indicate how much performance would change…" | **K** | Değişmedi. E6 ve E9 tek katlama gözlemi (E26). E29 ile **doğrulanamıyor** (C13); E29'a dayandırılmadı |
| D2 | "Attribution rankings can be similar without being evidence of transfer, and similar rankings coexisted with strongly seed-dependent attribution shares for one LightGBM model" | **D** | S3, S17 |
| D3 | "Rank agreement and share agreement therefore need to be reported separately." | **D** | Bu veride iki ölçünün ayrıştığı gösterildi (S17). Genel bir yöntem kuralı olarak değil, bu bulgudan çıkan raporlama sonucu olarak yazıldı |
| L1 | §10 SHAP iç geçerlilik (+ τ_b sıfır özelliklerle yükseliyor) | **D** | S6 |
| L2 | §10 SHAP kapsamı (rastgele bölme ve bir katlama; üç tohum; LGBM M5_SRC fold'da iki tohum; yeniden analiz) | **D** | E29R §4 |
| C1 | Sonuç bölümü | — | SHAP iddiası yok; değişmedi. SHAP dışı iddialar E26'da sınıflandırıldı |

## 5. Özet
| Sınıf | Sayı (bu denetimde) |
|---|---|
| Doğrudan destekleniyor | 26 (A1–A3, M1–M3, S3–S7, S9, S11–S20, D2, D3, L1, L2) |
| Kısmen destekleniyor | 6 (A4, S1, S2, S8, S10, D1). Hepsi E30'da değişmeyen, E26'da da "kısmi" sınıflandırılmış iddialar |
| Doğrulanamıyor | 0 cümle bütünüyle. D1'in başarım ilişkisi kısmı E29 ile doğrulanamıyor; E26 dayanağıyla "kısmi" |
| Mevcut kanıtla çelişiyor | **0** |

A5 Türkçe özeti, C1 ise SHAP iddiası içermeyen sonuç bölümünü kapsıyor; ikisi sayıma ayrıca katılmadı.

**E29 sonrasında yeniden sınıflandırılan E20 iddiaları:**
- **Kısmen → doğrudan destekleniyor:** E20'deki C1, C4, C5 ve C7. Değerler ve kapsam metne eklendiği için (X2, X4, X6).
- **Yeni metin:** X4b ve X8b yalnızca E29'un hesapladığı değerleri içeriyor.
