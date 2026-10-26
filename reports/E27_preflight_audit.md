# E27 — Salt Okunur Ön Denetim

Bu belge çalıştırmadan önce yazıldı (19 Ekim 2026). Bu denetim sırasında model eğitimi yapılmadı.

## 0. Dosya sistemi ve taslak zinciri
- **Taslaklar:** Mevcut taslaklar E10, E11, E13, E15, E19, E20. E20'den sonra taslak yok. Zincir E13 → E15 → E19 → E20, başlık notlarıyla tutarlı; E20 güncel.
- **Okunan raporlar:** Hepsi beklenen konumlarda: `reports/E18_reproduction_guide.md`, E19/E20 taslakları, `reports/E20_shap_scope_audit.md`, `reports/E20_remaining_issues.md`, `reports/E20_submission_readiness.md`, E26 raporları ve `results/E26/claim_evidence_matrix.csv`.
- **Farklı konum:** E21 raporları `reports/E21/` altında.
- **E27 hedef yolları:** `reports/E27_*`, `results/E27/` ve `results/E27_integrity/` önceden yoktu.

## 1. E5 kodu ve kayıt biçimi
- **Kod:** `src/xai_ids_audit/e5_pipeline.py`. Okunanlar: `main`, `group_of`, `fold_metrics`, ayrıca `e1_pipeline.load` ve `make_model`.
- **Döngü sırası:** katlama (dosya adındaki gün) → tohum → özellik kümesi → model.
- **Atlama kuralları:** `(fold, model, feature_set, seed)` anahtarı `--out` dosyasında varsa atlanır. DUMMY yalnızca ALL26 ile çalışır.
- **Ön işleme** (her hücrede bağımsız):
  - MinMax yalnızca eğitimde;
  - `RandomOverSampler("not majority", random_state=seed)` yalnızca eğitimde;
  - model `make_model(model, seed)` (RF: 50 ağaç, derinlik 10, min. bölme 2, `n_jobs=-1`, `random_state=seed`);
  - tahmin `clf.predict`;
  - metrikler `fold_metrics`: mevcut sınıflar üzerinden macro-F1, balanced accuracy, MCC, accuracy, sınıf bazında precision/recall/F1/support/n_predicted, karışıklık matrisi.
- **Rastgele durum:** Hücreler arasında paylaşılmıyor. Tek hücre çalıştırmanın tam döngüdekiyle aynı girdi ve tohumu kullanması beklenir.
- **Yazımlar:** `--out` dosyasına ekleme; döngü sonunda `--out` dizinine `folds.json` (**üzerine yazar**).
- **Kayıt biçimi (`results/E5/runs.jsonl`):** Satır başına bir hücre. Alanlar: fold, model, feature_set, features, seed, config_hash, test_rows_sha, n_train_fit, time_s, eval.

## 2. E5'in kapsamı
- **Hücre sayısı:** 330 kayıt = 6 katlama × 5 tohum × {RF, LGBM} × 5 özellik kümesi (ALL26, M3, M4, THREE, FS) + DUMMY × 6 × 5.
- **Benzersizlik:** Yinelenen anahtar yok. Tek config karması: `cc734bc824f9569a`.
- **Kayıt sırası:** Döngü sırasıyla aynı (ilk satırlar `03-15, 0, ALL26, RF/LGBM/DUMMY …`).
- **Günlük (`results/logs/e5_runs.log`):** 330 sonuç satırı. Hata veya traceback yok. 29 uyarı "y_pred contains classes not in y_true"; PortScan içermeyen 18 Mart katlamasında beklenen sklearn uyarısı. **Başarısız hücre yok.**

## 3. Seçilen hücre ve katlama tanımı
- **Hücre:** `fold=03-19, model=RF, feature_set=ALL26_M4, seed=0`. `results/E5/runs.jsonl` içinde **tek kayıt**.
- **Katlama 03-19** (`results/E5/folds.json`):

  | Alan | Değer |
  |---|---|
  | Test dosyaları | `dos-03-19-…`, `normal-03-19-…`, `portscanning-03-19-…` |
  | n_train / n_test | 209.059 / 34.684 |
  | Eğitim sınıfları | DoS 38.253; None 133.896; PortScan 36.910 |
  | Test sınıfları | DoS 13.094; None 16.862; PortScan 4.728 |
  | Uygunluk | Ana özete uygun (her sınıf ≥100) |
  | Eğitimde eksik sınıf | Yok |
  | test_rows_sha | `e01d4be744163237` |

- **Özellik listesi:** 22 özellik, `configs/e5.json` içindeki `ALL26_M4` ile birebir.
- **Bölme doğrulaması:** E21'de bu katlamanın test karması yeniden kurulup kayıtla eşleşmişti (6/6).

## 4. Kaynak kod sürümü
- **Sürüm kontrolü:** Proje bir git deposu değil; sürüm kontrol kaydı yok. E5 kayıtlarında kod karması da yok.
- **Belgelenen tek değişiklik:** E5'ten sonra E7'de `folds.json`'ın `--out` dosyasının yanına yazılması (`reports/E7_port_ablation_report.md` l.16). Varsayılan `--out` değişmediği için E5 davranışı aynı. Eğitim ve metrik kodu bu değişiklikten etkilenmez.
- **Karma kayıtları:** `src/xai_ids_audit/e5_pipeline.py` ve `e1_pipeline.py` karmaları E13 ile E26 listeleri arasında aynı (`64bb9f1f…`, `ae00274d…`). E5 anındaki karma bilinmiyor; bu bir sınırdır.

## 5. Güvenlik önlemleri (E21–E25'ten)
- **Ayrı çıktı kökü;** önce ve sonra karmaları (proje + kapsam dışı dosyalar).
- **Kaynak koruyucu:** `run_guarded`; hacim tabanlı, küçük yazımları durduramaz.
- **Bayt kodu kapalı:** `-B`, `PYTHONDONTWRITEBYTECODE=1`.
- **Gizlilik:** Kullanıcı yollarının paylaşılabilir raporlarda maskelenmesi.

## 6. Ön denetim sonucu
Seçilen hücre kayıtlı, benzersiz ve tam tanımlı. Girdiler mevcut. Ancak özgün `e5_pipeline` tek hücre seçimi sunmuyor; olduğu gibi çalıştırılırsa 330 hücrenin hepsini çalıştırır. Bu nedenle `reports/E27_protocol_and_selection_design.md` içindeki kontrollü seçim mekanizması gerekli.
