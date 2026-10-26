# E20 — Değişiklik Günlüğü

Tarih: 18 Ekim 2026.

**Dosyalar:**
- Yeni taslak: `reports/E20_manuscript_revision.md`.
- Temel alınan taslak: `reports/E19_manuscript_revision.md` (değiştirilmedi).

**Yöntem:**
- 11 tam metin eşleşmeli değişiklik. Her eski ifadenin E19'da tam olarak bir kez bulunması zorunlu tutuldu. Betik var olan bir E20 dosyasının üzerine yazmayı reddeder; betik oturumun geçici klasöründe.
- E19 ile farkı: 11 satır (diff'te 22 satır).
- Yeni deney, model eğitimi, yeni SHAP veya sıra katsayısı hesabı yapılmadı. Hiçbir sayısal değer değişmedi.

**Ayrıntılı dayanak:** `reports/E20_shap_scope_audit.md` (iddia numaraları aşağıda).

| # | Bölüm | Önceki | Yeni | Gerekçe | Kaynak | Denetim # |
|---|---|---|---|---|---|---|
| 1 | Başlık notu | E19 notu | E20 notu (yalnızca SHAP karşılaştırmalarının tohum kapsamı ve özetleme biçimi) | İzlenebilirlik | — | — |
| 2 | Özet, "Explanations" | Sıralar tohumlar arasında kararlı ve protokoller arasında benzer | + "attribution shares, however, differed strongly between seeds for one LightGBM model" | Özet pay düzeyindeki tohum farkını gizliyordu (E19 N3) | `results/E19/shap_seed_scope_check.csv` | 1 |
| 3 | §5.2 Measures | Ölçütler listesi | + Kararlılık tohum çiftleriyle; protokol, özellik kümesi ve model karşılaştırmaları tohum ortalamalı önemlerle; büyük katkılı tohumlar daha çok ağırlık taşır | Yöntemde hesap biçimi yoktu | `shap_e3e6_summarize.py` l.81–105; `e9_summarize.py` | 3 |
| 4 | §8 Rankings | "rankings were stable across seeds (Kendall τ_b 0.80–0.95) and similar between P1 and P2 (τ_b 0.84–0.89)" | "pairwise Kendall τ_b, mean 0.80–0.95" + P1–P2 değerlerinin tohum ortalamalı olduğu ve LGBM M4'te ortalamayı tohum 0 ile 2'nin belirlediği | E19 N1 doğrulandı | `results/E6/stability.csv`, `rank_similarity.csv`; büyüklükler `shap_seed_scope_check.csv` | 4, 5 |
| 5 | §8 Model dependence | "(τ_b 0.53–0.62)" | "(τ_b 0.53–0.62, on seed-averaged importances)" | Aynı | `results/E6/rank_similarity.csv` | 6 |
| 6 | §8 Relation to E-XAI | "What we add is stability across protocols and ablations, examined alongside performance." | "What we add is rank agreement across protocols and ablations, examined alongside performance and attribution shares." | Sıra benzerliği tek başına açıklama kararlılığı gibi sunulmamalı | — | 7 |
| 7 | §8 RF (M5_SRC) | "*RF:*" | "*RF (seeds 0–2):*" | Tohum kapsamı | `results/E9/summary_tables.md` | 8 |
| 8 | §8 P1–P2 agreement | "(RF τ_b 0.849→0.912; LightGBM 0.867→0.922)" | "(RF, seeds 0–2: …; LightGBM, seeds 0–2 under P1 and seeds 0 and 2 in fold 19 March: …)" | Kapsam aynı cümlede olmalı (E19 N2) | `results/E9/rank_similarity.csv`; `e9_summarize.py` (`AV`) | 9 |
| 9 | §8 Rank measures | "…for LightGBM in fold 19 March was τ_b = 0.824" | "…for LightGBM in fold 19 March (seeds 0 and 2) was τ_b = 0.824" | Aynı | Aynı | 10 |
| 10 | §9 RQ4 | "Explanations can be stable without being evidence of transfer." | "Attribution rankings can be stable without being evidence of transfer, and stable rankings coexisted with seed-dependent attribution shares for one LightGBM model (Section 8)." | Genelleme daraltıldı | §8 | 13 |
| 11 | Türkçe Özet, "Açıklamalar" | Sıralar kararlı ve benzer | + "ancak bir LightGBM modelinde katkı payları tohumlar arasında belirgin biçimde farklılaşmıştır" | #2 ile tutarlılık | Aynı | 2 |

**Korunanlar:**
- E19'daki §8 LightGBM M4 maddesi, Interpretation paragrafı ve §10 SHAP notu.
- G4 ve port grup payları.
- Tüm tablolar ve SHAP dışı bölümler.
- E0/E1–E9 protokol ayrımı, D1/D3/D4 metinleri, yer tutucular.

**Sayısal kontrol** (`results/E20/numeric_check_E20.py`): 143 doğrulandı.
- **4 "taslakta bulunamadı" kaydı (S1, S3, S13, S16):** Yeniden ifade edilmiş cümlelere ait. Değerler taslakta birebir duruyor ve yeniden hesaplanan değerlerle aynı.
- **4 sabit kodlu eski kayıt (E0h, D21, D22, X13):** İfadeleri E20'de yok.
- Ayrıntı: `reports/E20_shap_scope_audit.md` §4.
