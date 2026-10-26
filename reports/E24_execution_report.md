# E24 — Çalıştırma Raporu

Tarih: 19 Ekim 2026 (yerel) · Çalıştırılan koşul: **E1 / Random Forest / ALL26 / tohum 0**. Başka hiçbir koşul çalıştırılmadı.

## 1. Okunan kaynaklar (gerçek yollar)
- `reports/E23_reproduction_protocol.md`
- `reports/E23_experiment_candidate_review.md`
- `reports/E22_reproduction_safety_plan.md`
- `reports/E22_technical_changes.md`
- `reports/E1_report.md`
- `results/E1/summary_tables.md`
- `results/E1/per_seed.csv`
- `results/E1/paired_diffs.csv`
- `results/E1/runs.jsonl`
- `src/xai_ids_audit/e1_pipeline.py`
- `src/xai_ids_audit/metrics.py` (içe aktarılan modül)
- `src/xai_ids_audit/run_guarded.py`
- `results/E22/sandbox/`: kullanılmadı; `e1_pipeline` zaten `--out` sunuyor ve E1 için yamalı sürüm yok.

## 2. Ön kontroller (hepsi geçti)
| # | Kontrol | Sonuç |
|---|---|---|
| 1 | Python ve ortam | Python 3.12.7. Kayıtlı yorumlayıcı yolu (önceki guard kayıtlarındaki yol; burada maskeli: `<USERHOME>\AppData\Local\Programs\Python\Python312\python.exe`) aynı. numpy 2.2.2, pandas 2.2.3, pyarrow 19.0.0, scipy 1.15.1, scikit-learn 1.8.0, imbalanced-learn 0.14.1 → `requirements.txt` ile aynı |
| 2 | Girdiler | `configs/e1.json`; `data/interim/simargl2022_sample_u0.05_seed20261018_dedup_v1/` (19/19 parquet) |
| 3 | Test bölmesi karması | Yeniden hesaplanan `245e102b7ed57453` = kayıt = E23 protokolü |
| 4 | Parametreler | Kayıt: model RF, özellik kümesi ALL26 (26 özellik, konfigürasyonla birebir), tohum 0, n_train 170.620, n_test 73.123. **Model hiperparametreleri kayıtta yok**; koddan (`make_model`): `RandomForestClassifier(n_estimators=50, max_depth=10, min_samples_split=2, n_jobs=-1, random_state=0)`. Oversampling `RandomOverSampler("not majority", random_state=0)`, MinMax yalnızca eğitimde |
| 5 | Konfigürasyon karması | Hesaplanan `1f23d5bd5579b962` = kayıt |
| 6 | Çıktı kökü | `results/E24_repro/` önceden yoktu; bu aşamada boş olarak oluşturuldu. `results/E24_integrity/` ve `reports/E24_*` de yoktu |
| 7 | Tek koşul ve yönlendirme | `e1_pipeline` `--models RF --feature-sets ALL26 --seeds 0 --out ../results/E24_repro/E1/runs.jsonl` ile tek hücreye sınırlanıyor. Hedef dosya önceden yoktu (yoksa ekleme modu atlama yapabilirdi) |
| 8 | Bütün yazma yolları (koddan) | `e1_pipeline`: yalnızca `args.out.parent.mkdir` ve `open(args.out, "a")`. `metrics.py`: yazma yok. `run_guarded`: yalnızca `--log` dosyasına ekleme (başta ve sonda); PowerShell ile sayfa dosyası sorgusu (salt okuma) |
| 9 | Sabit yazma yolu riski | Proje içinde bulunmadı. **Not:** scikit-learn/joblib `n_jobs=-1` ile gerekirse işletim sisteminin geçici dizinine yazabilir; proje dışında ve izlenmedi |
| 10 | Başlangıç karmaları | `results/E24_integrity/pre_hashes.sha256`: 679 dosya (proje kapsamı + `.npy`, `data/raw`, `external/`, `experiments/`, kök dosyalar, mevcut `__pycache__`). E15/E19/E20 karmaları dahil |
| 11 | Girdilerin salt okunur kullanımı | Kodda girdi dosyalarına yazma yok. Sonrası karmalarıyla doğrulandı (`reports/E24_integrity_report.md`) |

Ek: Boş disk alanı 7,7–8,2 GB (eşik 1 GB). E22 ve E23 parmak izi listeleri çalıştırmadan önce OK.

## 3. Çalıştırma
| Alan | Değer |
|---|---|
| Çalışma dizini | `<PROJECT>\src` |
| Python | `<USERHOME>\AppData\Local\Programs\Python\Python312\python.exe` (3.12.7) |
| Ortam | `PYTHONDONTWRITEBYTECODE=1`, `PYTHONIOENCODING=utf-8`; her iki süreçte `-B` |
| Komut | `python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 --log ../results/E24_repro/guard.jsonl --tag e1_rf_all26_s0 -- python -B -u -m xai_ids_audit.e1_pipeline --config ../configs/e1.json --models RF --feature-sets ALL26 --seeds 0 --out ../results/E24_repro/E1/runs.jsonl` |
| Başlangıç (UTC) | 2026-10-18T22:28:29Z (`results/E24_repro/start_utc.txt`) |
| Bitiş (UTC) | 2026-10-18T22:28:50Z (`end_utc.txt`) |
| Çıkış kodu | **0** (`exit_code.txt`) |
| Kaynak koruyucu | status "ok", returncode 0, 20,0 s; boş disk 8,169 GB (değişmedi); sayfa dosyası 9097 MB (değişmedi); en düşük kullanılabilir RAM 0,68 GB (`guard.jsonl`) |
| Standart hata | **Boş** (`stderr.txt`, 0 bayt) |
| Standart çıktı | `loaded 243,743 rows {...}; config 1f23d5bd5579b962` · `RF ALL26 seed=0 macroF1=0.9993 mcc=0.9990 bacc=0.9997 seen=0.000` (`stdout.txt`) |
| Model eğitimi süresi | 6,87 s (kayıtlı E1: 6,77 s; karşılaştırılmadı) |

## 4. Oluşan dosyalar (yalnızca yeni kökte)
**`results/E24_repro/`:**
- `E1/runs.jsonl`: tek koşulun kaydı.
- `guard.jsonl`, `stdout.txt`, `stderr.txt`, `start_utc.txt`, `end_utc.txt`, `exit_code.txt`
- `compare_c1.py`, `comparison.csv`: karşılaştırma.

**`results/E24_integrity/`:**
- `pre_hashes.sha256`, `post_hashes.sha256`, `hash_comparison.csv`

**Gizlilik:** `guard.jsonl` ve `stdout.txt` yorumlayıcının tam yolunu, dolayısıyla kullanıcı adını içeriyor. Ham çalıştırma kanıtı olarak değiştirilmediler; **paylaşılmamalı**.

Mevcut hiçbir dosyanın üzerine yazılmadı.
