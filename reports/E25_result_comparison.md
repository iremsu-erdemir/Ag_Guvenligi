# E25 — Sonuç Karşılaştırması

Tarih: 19 Ekim 2026.
- **Karşılaştırılan:** `results/E1/runs.jsonl` (LGBM, ALL26, tohum 0) ile `results/E25_repro/E1/runs.jsonl`.
- **Ölçütler:** `reports/E25_preflight.md` §5. E23 §2 ve E24 ile aynı; çalıştırmadan önce sabitlendi, değiştirilmedi.
- **Betik ve tam tablo:** `results/E25_repro/compare_lgbm.py` → `results/E25_repro/comparison.csv` (46 satır).

## Sonuç: **YENİDEN ÜRETİLDİ**
45 ölçütün 45'i geçti (+1 bilgi satırı: süre). **En büyük sayısal fark: 0,0**; olasılık tabanlı AUC dahil bütün değerler bit düzeyinde aynı.

| Ölçüt | Kayıtlı | Yeniden üretilen | Sonuç |
|---|---|---|---|
| config_hash | 1f23d5bd5579b962 | 1f23d5bd5579b962 | PASS |
| row_ids_test_sha | 245e102b7ed57453 | 245e102b7ed57453 | PASS |
| Model, özellik kümesi, tohum, 26 özellik | LGBM, ALL26, 0, aynı | aynı | PASS |
| Karışıklık matrisi | [[15404,0,0],[0,45221,7],[0,3,12488]] | [[15404,0,0],[0,45221,7],[0,3,12488]] | PASS (birebir) |
| accuracy | 0.9998632441229162 | aynı | PASS (Δ=0) |
| macro-F1 | 0.9998297399998503 | aynı | PASS (Δ=0) |
| MCC | 0.9997485712556217 | aynı | PASS (Δ=0) |
| AUC OvR macro | 0.9999996856739165 | aynı | PASS (Δ=0) |
| balanced accuracy, macro precision/recall, weighted-F1, repo_* (6), repo_per_class_acc (3) | kayıtlı | aynı | PASS (Δ=0) |
| Sınıf bazında precision / recall / F1 / support (3 sınıf) | kayıtlı | aynı | 12/12 PASS |
| data_info (5 sayı alanı + görülen vektör oranı) | 170620 / 316590 / 73123 / … / 0.00028718734187601713 | aynı | PASS |
| Girdi ve proje karmaları | — | 697/697 aynı | PASS |
| Yalıtım | — | Yeni dosyalar yalnızca E25 yollarında | PASS |

**Doğrulanamayan ölçüt:** Yok.

## Yorum ve sınırlar
- **Çok iş parçacığı riski:** E23'te çok iş parçacıklı LightGBM için kayan nokta farkı riski öngörülmüştü. Bu çalıştırmada **fark gözlenmedi**. Bu, aynı makinede, aynı çekirdek sayısında ve aynı kütüphane sürümünde geçerli. Farklı donanımda veya iş parçacığı sayısında aynı sonucun çıkacağını göstermez.
- **Kapsam:** Bu ortamda E1 rastgele bölmesinde iki model için (E24 RF, E25 LightGBM) tohum 0 / ALL26 hücresi yeniden üretildi.
- **Doğrulanmayanlar:** Diğer tohumlar ve özellik kümeleri, E5 dosya/dönem dışı sonuçları, port ablasyonları, hata analizleri, SHAP sonuçları ve makalenin bilimsel iddiaları.
- **Hiperparametreler:** Kayıtta değil, kodda tanımlı. Birebir eşleşme aynı ayarlarla **tutarlı**, ama E1 anındaki kodun aynısı olduğunu kanıtlamaz.
