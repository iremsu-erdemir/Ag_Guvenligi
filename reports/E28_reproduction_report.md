# E28 — Kaynak Port Çıkarma Tek Hücresinin Yeniden Üretimi

Tarih: 19 Ekim 2026.
- **Hücre:** **E8 / fold 03-19 / LGBM / ALL26_M5_SRC / tohum 0**.
- **Dayanaklar:** Ön denetim `reports/E28_preflight_audit.md`; protokol `reports/E28_protocol_and_selection_design.md`. İkisi de çalıştırmadan önce yazıldı.

## 1. Seçim
- **Gerekçe:** Hücre performansa göre seçilmedi.
  - Kaynak port bulgusu (C20) LightGBM'e özgü.
  - Aynı katlama (03-19) E27 ve SHAP analizlerinde kullanılan katlama.
  - Tohum 0, önceki aşamalarla tutarlı.
- **Tanım:** Kayıtta tek ve benzersiz: `results/E8/fold/runs.jsonl`.

## 2. Çalıştırma
| Alan | Değer |
|---|---|
| Kod | E27 seçim mekanizması, değiştirilmeden (`results/E27/sandbox/xai_ids_audit_e27/e5_pipeline_select.py`, sha256 ilk 16 karakter `4a679640e3048b0e`); `--config configs/e8.json` |
| Çalışma dizini | `<PROJECT>`; `PYTHONPATH=src;results/E27/sandbox` |
| Python | `<USERHOME>\AppData\Local\Programs\Python\Python312\python.exe` 3.12.7. Paket sürümleri E25 ön kontrolündekilerle aynı ortam (lightgbm 4.6.0 dahil) |
| Komut | `python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 --log results/E28/run/guard.jsonl --tag e28_e8_lgbm_m5src_0319_s0 -- python -B -u -m xai_ids_audit_e27.e5_pipeline_select --config configs/e8.json --single-cell --fold 03-19 --feature-set ALL26_M5_SRC --seed 0 --models LGBM --out results/E28/run/runs.jsonl` |
| Zaman (UTC) | 2026-10-18T23:30:44Z → 23:30:56Z |
| Çıkış kodu | **0**; standart hata boş |
| Kaynak koruyucu | status "ok"; 10,0 s; boş disk 7,964 GB (değişmedi); sayfa dosyası değişmedi; en düşük RAM 1,07 GB |
| Çalışan hücre sayısı | 1 (`fold=03-19 LGBM ALL26_M5_SRC seed=0 macroF1*=0.9938 mcc=0.9934 k=3`) |
| Çıktılar | `results/E28/run/runs.jsonl`, `folds.json`, `guard.jsonl`; `results/E28/run_stdout.txt`, `run_stderr.txt`, `run_start_utc.txt`, `run_end_utc.txt`, `run_exit_code.txt` |

`guard.jsonl` ve `run_stdout.txt` yorumlayıcının tam yolunu içeriyor. Bu iki dosya paylaşılmamalı.

## 3. Karşılaştırma
- Betik: `results/E28/compare_e28.py`. `compare_e27.py`'den yalnızca hücre anahtarı ve dosya yolları değiştirilerek türetildi; ölçütler aynı.
- Tablo: `results/E28/comparison.csv`.
- Sonuç: **34/34 PASS** (+1 bilgi satırı: süre). **En büyük sayısal fark: 0,0.**

| Alan | Beklenen (kayıt) | Gözlenen | Sonuç |
|---|---|---|---|
| test_rows_sha | e01d4be744163237 | e01d4be744163237 | PASS |
| config_hash | 9acae3aad181c20e | 9acae3aad181c20e | PASS |
| features (21) | ALL26_M5_SRC | aynı | PASS |
| n_train_fit | 401688 | 401688 | PASS |
| Karışıklık matrisi | [[13094,0,0],[0,16726,136],[0,3,4725]] | aynı | PASS (birebir) |
| macro_f1_present_classes | 0.9937887368104145 | aynı | PASS (Δ=0) |
| balanced_accuracy_present_classes | 0.9971000031910275 | aynı | PASS (Δ=0) |
| mcc | 0.9933901890908149 | aynı | PASS (Δ=0) |
| accuracy | 0.995992388421174 | aynı | PASS (Δ=0) |
| Sınıf bazında support, n_predicted, precision, recall, F1 (3 sınıf × 5) | kayıtlı | aynı | 15/15 PASS |
| `folds.json` 03-19 kaydı | kayıtlı | aynı | PASS |
| `folds.json` (6 katlamanın tamamı) | `results/E8/fold/folds.json` | aynı | PASS |

Karşılaştırmada raporlardaki yuvarlanmış değerler değil, kayıtlardaki tam hassasiyetli değerler kullanıldı.

## 4. Sonuç: **YENİDEN ÜRETİLDİ**
Bu hücre **bu makine ve ortamda** birebir yeniden üretildi.

LightGBM (`n_jobs=-1`) bu hücrede de deterministik davrandı. Bu, E25'teki gözlemle tutarlı; ama başka donanım veya iş parçacığı sayısı için güvence değildir.

## 5. Değişen ve değişmeyen dosyalar
- **Değişmeyenler:** E28 öncesindeki 761 dosyanın hepsi değişmedi (`results/E28_integrity/hash_comparison.csv`: 761 unchanged, 0 changed, 0 missing). Kapsananlar:
  - özgün `src/` kodu ve E27 seçim mekanizması;
  - `configs/e8.json`;
  - `results/E8/*` ve `results/E5/*`;
  - E15, E19 ve E20 taslakları (`draft_hashes_start.txt`: OK).
- **Önceki listeler:** Hepsi OK, 0 başarısız. Denetlenenler:
  - E11–E23 `pre_hashes` (E21–E23 kapsam dışı listeleri dahil);
  - E24/E25 `post_hashes`;
  - E26 `pre_hashes`;
  - E27 `pre_hashes` ve `post_hashes`.
- **Yeni dosyalar:** Yalnızca `results/E28/`, `results/E28_integrity/` ve `reports/E28_*`.
  - Karşılaştırma listesindeki 2 yeni dosya (`reports/E28_preflight_audit.md`, `reports/E28_protocol_and_selection_design.md`) çalıştırmadan önce yazılmış E28 raporları; beklenen değişiklik.
- **Denetim dışı:** İşletim sisteminin geçici dizini.

## 6. Bu sonucun destekledikleri ve desteklemedikleri
**Destekler:**
- Kayıtlı E8 M5_SRC / LGBM / 03-19 / s0 değerleri bu ortamda aynı kod, veri ve tohumla birebir elde ediliyor.
- E8 konfigürasyonunun (config_hash) ve katlama tanımlarının kayıtlarla tutarlı olduğu.

**Desteklemez:**
- **Kaynak port etkisinin büyüklüğü (0,498 → 0,908):**
  - Eşli M4 hücresi (LGBM/M4/03-19/s0, kayıtlı macro-F1 0.6252) bu aşamada yeniden üretilmedi.
  - Etki, dört katlama × beş tohum ortalamasıdır; bu hücre o ortalamanın yalnızca bir parçası.
- E8'in diğer 119 hücresi: RF, M5_DST, diğer katlamalar ve tohumlar, rastgele bölme.
- **Kaynak port bulgusunun yorumu:**
  - Bulgu bu tek hücreden veri sızıntısı, nedensellik veya başka ağlara genellenebilirlik kanıtı olarak yorumlanamaz.
  - `L4_SRC_PORT` çıkarıldığında LightGBM'in bu katlamada PortScan'i yakalaması, alanın bu veri ve bu bölmede modelin karar yolunu etkilediğini gösterir. Nedenini göstermez.
- SHAP, hata analizleri, E0.
- Başka donanım, işletim sistemi veya kütüphane sürümündeki davranış.
- Bilimsel yorumların doğruluğu.
