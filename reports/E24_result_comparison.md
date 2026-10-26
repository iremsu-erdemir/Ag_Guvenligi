# E24 — Sonuç Karşılaştırması

Tarih: 19 Ekim 2026.
- **Karşılaştırılan:** `results/E1/runs.jsonl` (RF, ALL26, tohum 0; kayıtlı) ile `results/E24_repro/E1/runs.jsonl` (yeniden üretilen).
- **Ölçütler:** `reports/E23_reproduction_protocol.md` §2. Çalıştırmadan önce sabitlendi; değiştirilmedi.
- **Betik ve tam tablo:** `results/E24_repro/compare_c1.py` → `results/E24_repro/comparison.csv` (46 satır).

## Sonuç: **YENİDEN ÜRETİLDİ**
45 ölçütün 45'i geçti (+1 bilgi satırı: süre, karşılaştırılmadı). **En büyük sayısal fark: 0,0**; değerler bit düzeyinde aynı.

| Ölçüt (E23 §2) | Kayıtlı | Yeniden üretilen | Ölçüt | Sonuç |
|---|---|---|---|---|
| S2 config_hash | 1f23d5bd5579b962 | 1f23d5bd5579b962 | birebir | PASS |
| S2 tohum / model / özellik kümesi / 26 özellik listesi | 0 / RF / ALL26 / aynı | aynı | birebir | PASS |
| S3 row_ids_test_sha | 245e102b7ed57453 | 245e102b7ed57453 | birebir | PASS |
| S3 n_test | 73123 | 73123 | birebir | PASS |
| S4 karışıklık matrisi (labels: DoS, None, PortScan) | [[15403,1,0],[0,45190,38],[0,1,12490]] | [[15403,1,0],[0,45190,38],[0,1,12490]] | birebir | PASS |
| S5 accuracy | 0.9994529764916648 | 0.9994529764916648 | ≤1e-12 | PASS (Δ=0) |
| S5 macro-F1 | 0.9993221148466817 | 0.9993221148466817 | ≤1e-12 | PASS (Δ=0) |
| S5 MCC | 0.9989951620451271 | 0.9989951620451271 | ≤1e-12 | PASS (Δ=0) |
| S5 balanced accuracy, macro precision/recall, weighted-F1 | kayıtlı | aynı | ≤1e-12 | PASS (Δ=0) |
| S5 sınıf bazında precision / recall / F1 / support (3 sınıf) | kayıtlı | aynı | ≤1e-12 (support birebir) | 12/12 PASS |
| S5 XAI-IDS birleştirilmiş metrikleri (repo_*) ve sınıf bazında repo doğrulukları | kayıtlı | aynı | ≤1e-12 | PASS |
| S6 AUC OvR macro | kayıtlı | aynı | ≤1e-12 | PASS (Δ=0) |
| S7 data_info: n_train öncesi/sonrası oversampling, n_test, test ve eğitim sınıf sayıları | 170620 / 316590 / 73123 / … | aynı | birebir | PASS |
| S7 test_feature_vectors_seen_in_train | 0.00028718734187601713 | aynı | ≤1e-12 | PASS (Δ=0) |
| S1/S8 girdi ve proje dosyalarının karmaları | — | 679/679 aynı | birebir | PASS (`reports/E24_integrity_report.md`) |
| S9 yalıtım | — | Yalnızca `results/E24_repro/` ve `results/E24_integrity/` içinde yeni dosya | — | PASS |

**Doğrulanamayan ölçüt:** Yok. Karşılaştırılan tüm metrikler kayıtta aynı adla bulunuyordu ve aynı kodla (`metrics.all_metrics`) hesaplandı.

## Yorum ve sınırlar
- **Ne gösteriyor:** Bu sonuç, kayıtlı E1 RF/ALL26/tohum 0 koşulunun **aynı makinede, aynı kod ve kütüphane sürümleriyle** birebir yeniden üretilebildiğini gösteriyor.
- **Ne göstermiyor:**
  - Diğer tohumları, LightGBM'i, diğer özellik kümelerini, P2 dosya/dönem dışı sonuçlarını, port ablasyonlarını, hata analizlerini veya SHAP analizlerini doğrulamaz.
  - Farklı bir işletim sistemi, donanım veya kütüphane sürümünde aynı sonucun çıkacağını göstermez.
  - Bilimsel yöntemin bütününün veya makalenin yorumlarının doğru olduğunu göstermez.
- **Hiperparametre notu:** Model hiperparametreleri çalıştırma kaydında değil, kodda tanımlı. `src/` dosyaları E13'ten beri parmak izi listelerinde değişmeden duruyor, ama E1'in çalıştırıldığı andan beri değişmediği bu listelerle kanıtlanamaz. Birebir eşleşme, aynı ayarların kullanıldığıyla **tutarlıdır**.
