# E25 — Ön Kontrol ve Sabitlenmiş Ölçütler

Bu belge **çalıştırmadan önce** yazıldı (19 Ekim 2026). Koşul: **E1 / LightGBM / ALL26 / tohum 0**. Çıktı kökü: `results/E25_repro/`.

## 1. Okunan kaynaklar (gerçek yollar)
- E24 raporları: `reports/E24_execution_report.md`, `reports/E24_result_comparison.md`, `reports/E24_integrity_report.md`, `reports/E24_remaining_issues.md`.
- Protokol: `reports/E23_reproduction_protocol.md`.
- E1: `reports/E1_report.md`, `results/E1/runs.jsonl`.
- Kod: `src/xai_ids_audit/e1_pipeline.py`, `src/xai_ids_audit/run_guarded.py`.
- E24 karşılaştırma: `results/E24_repro/compare_c1.py`, `results/E24_repro/comparison.csv`, `results/E24_repro/guard.jsonl`.
- `results/E22/sandbox/`: E1 için gerekli değil (`e1_pipeline --out` mevcut).

## 2. Ön kontroller
| # | Kontrol | Sonuç |
|---|---|---|
| 1 | Python ve paketler | Python 3.12.7. E24'teki yorumlayıcı (maskeli: `<USERHOME>\AppData\Local\Programs\Python\Python312\python.exe`). numpy 2.2.2, pandas 2.2.3, pyarrow 19.0.0, scipy 1.15.1, scikit-learn 1.8.0, imbalanced-learn 0.14.1, psutil 6.0.0 → **OK** |
| 2 | LightGBM | **4.6.0** kurulu; `requirements.txt` ile aynı |
| 3 | Referans, konfigürasyon, bölme | `results/E1/runs.jsonl` içinde LGBM/ALL26/0 için **1 kayıt**; `configs/e1.json`; veri dizini 19/19 parquet |
| 4 | LightGBM parametreleri | Kayıtta parametre alanı **yok** (kayıt alanları: config_hash, data_info, eval, feature_set, features, model, row_ids_test_sha, seed, time_fit_s). Kod (`make_model`): `LGBMClassifier(random_state=0, verbose=-1, n_jobs=-1)`; diğerleri lightgbm 4.6.0 varsayılanları (n_estimators 100, learning_rate 0,1, num_leaves 31, max_depth −1). `deterministic` parametresi verilmemiş. Kayıttaki 26 özellik konfigürasyonla birebir. Parametreler koddan; çalıştırma anındaki değerlerle aynı olduğu kayıttan **kanıtlanamaz** |
| 5 | Test kümesi karması | Yeniden hesaplanan `245e102b7ed57453` = kayıt; n_train 170.620, n_test 73.123 |
| 6 | Konfigürasyon karması | `1f23d5bd5579b962` = kayıt |
| 7 | Girdi karmaları | Çalıştırmadan hemen önce `results/E25_integrity/pre_hashes.sha256` dosyasına alınacak |
| 8 | Çıktı kökü | `results/E25_repro/`, `results/E25_integrity/` ve tüm `reports/E25_*` yolları **mevcut değil** |
| 9 | Yazma yolları (koddan) | `e1_pipeline`: yalnızca `args.out.parent.mkdir` ve `open(args.out, "a")`. `metrics.py`: yazma yok. `run_guarded`: yalnızca `--log` ekleme. LightGBM `fit`/`predict_proba` kod içinde dosya yazmıyor (model kaydı yok). Hepsi `results/E25_repro/` altına yönlendiriliyor |
| 10 | Kaynak koruyucu | Bkz. §3 |

## 3. Kaynak koruyucunun kapsamı
`run_guarded` (koddan doğrulandı) alt süreci başlatır ve her 5 s'de şunları ölçer:
- proje sürücüsünün boş alanı (`psutil.disk_usage(ROOT)`, sürücü geneli);
- kullanılabilir RAM;
- her 30 s'de sayfa dosyası boyutu.

Süreci şu durumlarda **durdurur**:
- boş alan < 1 GB;
- başlangıca göre düşüş > 0,5 GB;
- sayfa dosyası büyümesi > 512 MB;
- RAM < 0,25 GB (3 ardışık ölçüm).

**Kapsam yorumu (açık beyan):**
- Koruyucu **hacim tabanlıdır** ve proje sürücüsündeki **bütün yollar** için geçerlidir; işletim sisteminin geçici dizini de aynı sürücüde.
- **Küçük, beklenmeyen dosya yazımlarını durduramaz.** Bu tür yazımlara karşı güvence iki kaynaktan gelir: (a) kod incelemesi (§2, madde 9), (b) çalıştırma sonrası karma karşılaştırması. Bu, önleme değil **tespittir**.
- E24'te aynı düzenle 679/679 dosya değişmeden kalmıştı.
- Bu sınır kritik uyuşmazlık sayılmadı, çünkü koddaki yazma yolu tektir ve doğrulanmıştır. Bu bir değerlendirmedir ve raporlarda açıkça belirtilecek.

## 4. Sabitlenmiş referans değerler
Kaynak: `results/E1/runs.jsonl`; LGBM/ALL26/0.

| Alan | Kayıtlı değer |
|---|---|
| config_hash | 1f23d5bd5579b962 |
| row_ids_test_sha | 245e102b7ed57453 |
| labels | Denial of Service, None, Port Scanning |
| confusion_matrix | [[15404, 0, 0], [0, 45221, 7], [0, 3, 12488]] |
| n_test | 73123 |
| accuracy | 0.9998632441229162 |
| balanced_accuracy | 0.9998683518983112 |
| macro_precision | 0.999791146483949 |
| macro_recall | 0.9998683518983112 |
| macro_f1 | 0.9998297399998503 |
| weighted_f1 | 0.9998632520456833 |
| mcc | 0.9997485712556217 |
| auc_ovr_macro | 0.9999996856739165 |
| repo_Acc / Prec / Rec / F1 / Bacc / Mcc | 0.9999088294152775 / 0.9998632441229162 / 0.9998632441229162 / 0.9998632441229162 / 0.9998974330921871 / 0.9997948661843743 |
| DoS precision / recall / F1 / support | 1.0 / 1.0 / 1.0 / 15404 |
| None precision / recall / F1 / support | 0.9999336635414824 / 0.9998452286194393 / 0.9998894441250608 / 45228 |
| PortScan precision / recall / F1 / support | 0.9994397759103641 / 0.9997598270754944 / 0.9995997758744897 / 12491 |
| repo_per_class_acc | DoS 1.0; None 0.9998632441229162; PortScan 0.9998632441229162 |
| data_info | n_train_before_os 170620; n_train_after_os 316590; n_test 73123; test_counts {None 45228, PortScan 12491, DoS 15404}; train_counts_after_os 105530 × 3; test_feature_vectors_seen_in_train 0.00028718734187601713 |
| time_fit_s | 3.18 (karşılaştırılmayacak) |

## 5. Ölçütler ve sonuç sınıfları (E23 §2 ve E24 ile aynı)
**Ölçütler:**
- **Birebir eşleşmesi gerekenler:** karışıklık matrisi, etiket sırası, sayılar ve support değerleri, test kümesi karması, config karması, özellik listesi.
- **Mutlak farkı ≤ 1e-12 olması gerekenler:** accuracy, balanced accuracy, macro precision/recall, macro-F1, weighted-F1, MCC, AUC OvR, repo_* metrikleri, sınıf bazında precision/recall/F1, `test_feature_vectors_seen_in_train`.
- **Dosya bütünlüğü:** önce ve sonra karmaları aynı; yeni dosyalar yalnızca E25 yollarında.

**Sonuç sınıfları:**
- **Yeniden üretildi:** hepsi sağlandı.
- **Eşleşmedi:** karışıklık matrisi veya bölme farklı, ya da bir metrikte fark > 1e-12.
- **Açıklama gerekiyor:** yalnızca AUC'de fark > 1e-12, matris ve diğer metrikler aynı.
- **Geçersiz çalıştırma:** girdi veya bütünlük kontrolü başarısız.

LightGBM'in çok iş parçacıklı çalışması farklı bir sonucu otomatik olarak kabul etmek için gerekçe **değildir**. Toleranslar sonuç görüldükten sonra değiştirilmeyecek.

## 6. Çalıştırılacak komut
E24 ile aynı; yalnızca model, etiket ve yollar farklı. Çalışma dizini `src/`:

```
python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 \
  --log ../results/E25_repro/guard.jsonl --tag e1_lgbm_all26_s0 -- \
  python -B -u -m xai_ids_audit.e1_pipeline --config ../configs/e1.json --models LGBM --feature-sets ALL26 --seeds 0 \
  --out ../results/E25_repro/E1/runs.jsonl
```

**Karar:** Ön kontrollerin tamamı geçti; çalıştırmaya geçilebilir.
