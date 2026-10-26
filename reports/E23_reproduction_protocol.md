# E23 — Yeniden Üretim Protokolü (C1: E1, RF, ALL26, tohum 0)

Tarih: 19 Ekim 2026.

> **DURUM: TASLAK. E23'te çalıştırılmadı.** Çalıştırma model eğitimi içerir ve **ayrıca kullanıcı onayı gerektirir.** Önerilen aşama: E24.

## 1. Önceden tanımlanmış referans değerler
Kaynak: `results/E1/runs.jsonl`; `model=RF, feature_set=ALL26, seed=0` için tek kayıt var.

| Alan | Kayıtlı değer |
|---|---|
| `config_hash` | `1f23d5bd5579b962` |
| `row_ids_test_sha` | `245e102b7ed57453` |
| `eval.test_natural.n_test` | 73123 |
| `eval.test_natural.labels` | ['Denial of Service', 'None', 'Port Scanning'] |
| `eval.test_natural.confusion_matrix` | [[15403, 1, 0], [0, 45190, 38], [0, 1, 12490]] |
| `accuracy` | 0.9994529764916648 |
| `macro_f1` | 0.9993221148466817 |
| `mcc` | 0.9989951620451271 |
| `balanced_accuracy` | 0.9996716122203205 |
| Sınıf bazında precision / recall | DoS 1.0 / 0.999935…; None 0.999956… / 0.999160…; PortScan 0.996967… / 0.999920… (tam değerler kayıtta) |
| `data_info` | n_train_before_os 170620; n_train_after_os 316590; n_test 73123; test_counts {None 45228, PortScan 12491, DoS 15404}; train_counts_after_os 105530 × 3; test_feature_vectors_seen_in_train 0.00028718734187601713 |

## 2. Başarı ölçütleri (çalıştırmadan önce sabitlendi)
| # | Doğrulama | Ölçüt | Uygulanabilir mi |
|---|---|---|---|
| S1 | Girdi verisi | Ham ZIP SHA-256'ları ve 19 ara parquet dosyasının karmaları çalıştırmadan önce ve sonra aynı. E21'de: 19/19 ham dosya kayıtla aynı | Evet |
| S2 | Konfigürasyon ve tohum | Yeni kaydın `config_hash` değeri `1f23d5bd5579b962`. `seed=0`; `configs/e1.json` karması başlangıç listesindekiyle aynı | Evet |
| S3 | Test satırı kimliği | `row_ids_test_sha` = `245e102b7ed57453`; `n_test` = 73123 | Evet |
| S4 | Karışıklık matrisi | **Birebir** eşit (tolerans yok) | Evet |
| S5 | Metrikler | accuracy, macro-F1, MCC, balanced accuracy, weighted-F1, macro precision/recall, sınıf bazında precision/recall/F1: **\|Δ\| ≤ 1e-12** | Evet |
| S6 | Olasılık tabanlı metrik (AUC OvR) | \|Δ\| ≤ 1e-12. Daha büyük fark: "açıklama gerektiren" | Evet |
| S7 | `data_info` | Sayılar birebir; `test_feature_vectors_seen_in_train` \|Δ\| ≤ 1e-12 | Evet |
| S8 | Dosya karmaları | E23/E24 kapsam içi ve kapsam dışı listeleri `sha256sum -c` ile OK. E15, E19, E20 karmaları aynı | Evet |
| S9 | Yalıtım | Proje içinde yalnızca yeni çıktı kökünde yeni dosya | Evet (`find -newer`) |

**Karşılaştırılmayanlar:** `time_fit_s` (süre) ve kayıttaki `features` listesinin sırası. Liste konfigürasyondan gelir; ayrıca birebir kontrol edilir.

**Sonuç sınıfları:**
- **Yeniden üretildi:** S1–S9'un tamamı sağlandı.
- **Başarısız:** S3 veya S4 sağlanmadı, ya da S5/S7'de fark >1e-12.
- **Açıklama gerektiren:** Yalnızca S6'da fark var. Fark raporlanır, gizlenmez, ayrıca incelenir.
- **Geçersiz çalıştırma:** S1, S2, S8 veya S9 sağlanmadı.

Toleranslar sonuç görüldükten sonra **değiştirilmeyecek**.

## 3. Yalıtım tasarımı
- **Çıktı kökü:** `results/E24_repro/` (önerilen ad). Çalıştırmadan önce **mevcut olmamalı**. Mevcutsa çalıştırma yapılmaz ve yeni bir ad seçilir.
- **Deney çıktısı:** `results/E24_repro/E1/runs.jsonl`.
  - `e1_pipeline` dosya varsa ekleme yapar ve aynı (model, özellik kümesi, tohum) zaten varsa **sessizce atlar**. Bu yüzden dosyanın yokluğu ayrıca kontrol edilir.
  - Farklı config karması içeren mevcut bir dosyada `e1_pipeline` durur.
- **Kaynak koruyucu kaydı:** `results/E24_repro/guard.jsonl` (`run_guarded`, ekleme modu). Bu kayıt yorumlayıcının tam yolunu içerir; paylaşılmamalı.
- **Kod ve çıktı ayrımı:** Kod `src/xai_ids_audit/` (özgün, salt okunur kullanılır). E22 sandbox **gerekmiyor**: `e1_pipeline` zaten `--out` sunuyor. Karşılaştırma betiği ayrı bir dosyada olacak (`results/E24_repro/compare_c1.py`, E24'te yazılacak).
- **Girdilerin değişmediğinin kanıtı:** Önce ve sonra iki karma listesi:
  - kapsam içi: `results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests`;
  - kapsam dışı: `data/raw`, `*.npy`, `external/`, kök dosyalar.

## 4. Komut taslakları (ÇALIŞTIRILMADI)
Parametreler koddan doğrulandı (`e1_pipeline.main`, `run_guarded.main`). Python yolu ortama göre yazılmalı.

```bash
# 0) Proje kökü. Ön koşullar
test ! -e results/E24_repro || { echo "results/E24_repro exists - choose a new name"; exit 1; }
sha256sum -c --quiet results/E23/pre_hashes.sha256
sha256sum -c --quiet results/E23/pre_hashes_out_of_scope.sha256
# (E24 başında yeni pre_hashes listeleri alınır)
mkdir results/E24_repro   # run_guarded günlük dizinini oluşturmuyor (open(log, "a")); kök boş olarak önceden oluşturulur

# 1) Çalıştırma: src/ dizininden, kaynak koruyucuyla (E8/E9'daki eşiklerle)
cd src
PYTHONDONTWRITEBYTECODE=1 python -B -m xai_ids_audit.run_guarded \
    --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 \
    --log ../results/E24_repro/guard.jsonl --tag e1_rf_all26_s0 -- \
    python -B -u -m xai_ids_audit.e1_pipeline --config ../configs/e1.json \
        --models RF --feature-sets ALL26 --seeds 0 --out ../results/E24_repro/E1/runs.jsonl
cd ..

# 2) Sonrası: karmalar ve yalıtım
sha256sum -c --quiet results/E24/pre_hashes.sha256
find . -type f -newer results/E24/pre_hashes.sha256 ! -path "./results/E24*" ! -path "./reports/E24*"
```

**Koddan doğrulanan noktalar:**
- **Günlük dizini:** `run_guarded`, `--log` dosyasını `open(a.log, "a")` ile açıyor ve dizini oluşturmuyor. Bu yüzden `results/E24_repro/` adımda gösterildiği gibi önceden ve boş olarak oluşturulur.
- **Bayt kodu:** `run_guarded` alt süreci `subprocess.Popen(cmd)` ile başlatıyor; ortam değişkenleri (`PYTHONDONTWRITEBYTECODE=1`) kalıtılır. Alt komutta ayrıca `python -B` var.
- **Çalıştırma dizini:** Kayıtlı komutlar `src/` altından çalıştırılmış (guard kayıtları); burada da öyle.

**Çalıştırmadan önce kesinleştirilecek:**
- **Python yolu:** Ortama göre yazılmalı. Tam yol rapora yazılmamalı.
- **Bayt kodu dosyaları:** `__pycache__` dosyalarının değişmediği kapsam dışı listeyle doğrulanacak.

## 5. Karşılaştırma yöntemi (taslak)
- Yeni dosyadaki tek kayıt ile kayıtlı kayıt `(model, feature_set, seed)` anahtarıyla eşleştirilir.
- §2 tablosundaki alanlar alan alan karşılaştırılır.
- Sonuç tablosu `results/E24_repro/comparison.csv` dosyasına yazılır. Her alan için kayıtlı değer, yeni değer, mutlak fark, ölçüt ve geçti/kaldı.
- Fark varsa sonuç sınıfı §2'ye göre belirlenir; fark ve olası nedenler raporlanır (kütüphane sürümü, iş parçacığı sayısı, işletim sistemi).

## 6. Onay
Bu protokolün uygulanması **model eğitimi** içerir. E23 kuralları gereği çalıştırılmadı. Uygulanması için kullanıcının açık onayı gerekir.
