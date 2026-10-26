# E19 — SHAP İddiaları Kanıt Matrisi

Tarih: 18 Ekim 2026.

**Kanıt dosyaları:**
- `results/E19/shap_seed_scope_check.csv`; üreten betik `results/E19/shap_seed_scope_check.py`. Salt okuma: yalnızca toplulaştırılmış değerler, satır indeksi yok.
- `results/E18/shap_feature_importance_per_run.csv`: E6/E9 `.npz` dosyalarından; yalnızca `shap` ve `features` dizileri okundu.
- `results/E9/summary_tables.md`, `results/E6/stability.csv`, `results/E6/rank_similarity.csv`, `results/E9/rank_similarity.csv`, `results/E8/per_run_fold.csv`.
- `results/E19/numeric_claim_check_E19.csv`: E12 sayısal kontrolünün E19 taslağına uygulanması.

**Tanımlar:**
- **Tohum bazında pay:** `mean_abs_shap[f,s] / Σ_f mean_abs_shap[f,s]`; mean_abs = 900 açıklanan satır ve 3 sınıf çıktısı üzerinden ortalama |φ|. LightGBM'de birim log-odds.
- **Havuzlanmış pay (E9 tablo formülü):** Önce tohumlar üzerinden ortalama önem alınır, sonra normalize edilir (`reports/E9_SHAP_source_port_report.md` l.40).

## 1. Değiştirilen iddialar
| Taslak bölümü | Mevcut iddia (E15) | Kaynak kanıt | Tohum/koşul kapsamı | Karar | Yeni ifade (E19) | Belirsizlik |
|---|---|---|---|---|---|---|
| §8, "Source-port removal", LightGBM maddesi | "the M4 explanation was concentrated on two features (flow duration 0.807, L4_SRC_PORT 0.184; all others <0.005)" | **0,807** = FLOW_DURATION_MILLISECONDS, **0,184** = L4_SRC_PORT, havuzlanmış pay, tohum 0+2: betikte 0,8070 / 0,1837; E9 tablosunda l.90 ve l.93'te 0,807 / 0,184. En büyük diğer pay 0,0043 (<0,005). Tohum bazında: s0 0,831/0,161; s2 0,751/0,235 | LightGBM, ALL26_M4, P2 fold 19 Mart, E6, tohum 0 ve 2 | **Doğrulandı; kapsam eksik → düzeltildi** | Tohum 0 ve 2 için yoğunlaşma (değerler aynı, formül belirtildi) + tohum 1'in farklı olduğu + büyüklük farkı + üç tohum havuzlamasının paylarının (0,805/0,183) + başarımın tohumlar arasında aynı olduğu + "tüm tohumlara genellenemez" | Tohum 1 açıklamasının neden farklı olduğu belirlenmedi. Hata analizinde tohum-0 modelinde uç yaprak değerleri raporlanmıştı (`reports/error_analysis_report.md` l.45); tohum 1 modeli için bu analiz yapılmadı |
| §8 (yeni cümle) | — | Tohum 1: süre payı **0,0430**; en büyük paylar L4_DST_PORT 0,1960, TCP_WIN_SCALE_IN 0,1379, TCP_WIN_MSS_IN 0,1294; L4_SRC_PORT 0,0850 | LightGBM, ALL26_M4, fold 19 Mart, E6, tohum 1 (900 satır; model kayıtlı karışıklık matrisiyle doğrulanmış: `results/E6/verification.json`) | **Doğrulandı → eklendi** | "In seed 1 it was not concentrated (flow duration 0.043; largest shares L4_DST_PORT 0.196, TCP_WIN_SCALE_IN 0.138 and TCP_WIN_MSS_IN 0.129)" | — |
| §8 (yeni cümle) | — | Σ mean\|SHAP\|: s0 **1194,76**; s1 **5,61**; s2 **521,41** (log-odds). Oranlar ≈213× ve ≈93× | Aynı koşul, üç tohum | **Doğrulandı → eklendi** ("about two orders of magnitude") | "attributions were about two orders of magnitude smaller in total (sum of mean \|SHAP\| 5.6 vs. 1,195 and 521 log-odds units)" | Büyüklük farkının mekanizması test edilmedi |
| §8 (yeni cümle) | — | Üç tohum havuzlanmış pay: süre **0,8045**, L4_SRC_PORT **0,1834** | Aynı koşul, tohum 0–2 | **Doğrulandı → eklendi** | "Averaging importances over all three seeds still gives shares of 0.805 and 0.183, because seeds 0 and 2 dominate in magnitude." | — |
| §8 (yeni cümle) | — | Dosya dışı macro-F1: s0 0,6252; s1 0,6261; s2 0,6254. PortScan recall: 0,0006 / 0,0006 / 0,0008 | LightGBM, ALL26_M4, fold 19 Mart, tohum 0–2 (`results/E8/per_run_fold.csv`) | **Doğrulandı → eklendi** | "Held-out performance was nearly identical in the three seeds (macro-F1 0.625–0.626; PortScan recall ≤0.001)." | — |
| §8 "Interpretation" | "The co-occurrence of concentrated attributions with poor transfer is an association, not evidence…" | Tohum 1'de zayıf aktarım var (yukarıdaki başarım), yoğunlaşma yok | Aynı koşul | **Daraltıldı** | "Where concentrated attributions co-occurred with poor transfer, this is an association…; for LightGBM in fold 19 March, seed 1 transferred equally poorly without this concentration." | — |
| §10 Internal validity, SHAP maddesi | Başarısız koşu ve örneklem notları | Yukarıdaki tohum farkı | — | **Eklendi** | "attribution shares of the LightGBM M4 model in fold 19 March differed strongly between seeds (Section 8)" | — |

## 2. Kontrol edilen ve değiştirilmeyen iddialar
| Taslak bölümü | Mevcut iddia | Kaynak kanıt | Tohum/koşul kapsamı | Karar | Belirsizlik |
|---|---|---|---|---|---|
| §8 ALL26 vs M4 | G4 grup payı 0,132–0,154 (RF 0,145/0,154; LGBM 0,153/0,132) | `results/E18/shap_group_shares.csv` (tohum bazında grup paylarının ortalaması) | E6, 3 tohum, iki protokol | Korundu (sayısal kontrol: doğrulandı) | — |
| §8 | Tohumlar arası τ_b 0,80–0,95 | `results/E6/stability.csv` (`kendall_mean`). LGBM fold M4 ortalama 0,899, en düşük 0,858 | E6, 3 tohum | Korundu | **Not:** Sıra kararlılığı, tohum 1'deki pay farkına rağmen yüksek. §8'deki "rank measures can hide concentration" uyarısıyla tutarlı |
| §8 | P1–P2 τ_b 0,84–0,89; RF–LGBM τ_b 0,53–0,62 | `results/E6/rank_similarity.csv` (tohum ortalamalı önemler üzerinden) | E6, 3 tohum havuzlanmış | Korundu; **kapsam notu açık** | LGBM fold M4 havuzlanmış önemleri tohum 0 ve 2 tarafından baskın (§3) |
| §8 | LGBM port grup payı 0,16–0,27 | `results/E18/shap_group_shares.csv` | E6, 3 tohum | Korundu | Tohum bazında ortalama. LGBM fold M4'te tohum 1 farklı olabilir; grup ortalaması yine de raporlanan aralıkta (E12 doğrulaması) |
| §8 RF M5_SRC | L4_SRC_PORT payı 0,031 / 0,097; τ_b 0,93–0,96 | `results/E9/summary_tables.md`, `rank_similarity.csv` | RF, tohum 0–2 | Korundu (sayısal kontrol: doğrulandı) | — |
| §8 | P1–P2 uyumu 0,849→0,912 (RF), 0,867→0,922 (LGBM); M4–M5_SRC τ_b 0,824 (LGBM) | `results/E9/rank_similarity.csv` | LGBM fold: **tohum 0 ve 2** | Korundu | Tohum kapsamı aynı alt bölümün "Failed run" paragrafında belirtiliyor ("LightGBM results for that fold rest on seeds 0 and 2"). Maddenin içinde ayrıca belirtilmesi isteğe bağlı iyileştirme (`E19_remaining_issues.md`) |
| §8 "Failed run" | Toplamsallık hatası, tanı değerleri, 11/12 koşu | `results/E9/shap_runs.jsonl`, `diagnostic_only` JSON | — | Korundu (doğrulandı) | Neden belirlenmedi (taslakta belirtiliyor) |
| Özet ve Türkçe özet | "TreeSHAP attribution rankings were stable across seeds…" | `results/E6/stability.csv` | Sıra kararlılığı | Korundu | İddia sıralara ilişkin ve geçerli. Pay düzeyindeki tohum farkı özette yok; eklenip eklenmeyeceği yazar kararı (`E19_remaining_issues.md`) |

## 3. Kontrol sırasında ortaya çıkan kapsam notu (taslak değiştirilmedi)
Tohum başına toplam büyüklük (Σ mean|SHAP|):

| Koşul | Tohum 0 | Tohum 1 | Tohum 2 | Değerlendirme |
|---|---|---|---|---|
| E6 LGBM fold ALL26_M4 | 1194,76 | 5,61 | 521,41 | Aşırı fark |
| Diğer tüm koşullar (E6 ve E9; RF ve LGBM; ALL26, M4, M5_SRC) | tutarlı | tutarlı | tutarlı | LGBM 5,3–7,2; RF 0,36–0,48 |

Havuzlanmış önem kullanan E6 sıra benzerlikleri (P1–P2, ALL26–M4, RF–LGBM), LGBM fold M4 için fiilen tohum 0 ve 2'yi yansıtıyor.
- **E19'da yapılan:** Bu, sayısal bir hata değil, bir kapsam notudur. Taslakta değiştirilmedi; değişiklik önerisi `E19_remaining_issues.md` dosyasında.
- **Etki ölçümü:** Tohum bazında sıra benzerliği hesaplamak mevcut sonuçlardan mümkün, ama E19'un kapsamı dışında tutuldu.
