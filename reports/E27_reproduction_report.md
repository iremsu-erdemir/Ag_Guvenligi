# E27 — Dosya/Dönem Dışı Tek Hücrenin Yeniden Üretimi

Tarih: 19 Ekim 2026.
- **Hücre:** **E5 / fold 03-19 / RF / ALL26_M4 / tohum 0**.
- **Dayanaklar:** Ön denetim `reports/E27_preflight_audit.md`; protokol `reports/E27_protocol_and_selection_design.md`. İkisi de çalıştırmadan önce yazıldı.

## 1. Seçim
- **Gerekçe:** Hücre performansa göre seçilmedi. Merkezî P2 bulgusunun koşulu (M4); RF (E24'te deterministik); SHAP katlaması ve uygun bir katlama (03-19); E24/E25 ile tutarlı tohum (0).
- **Tanım:** Kayıtta tek ve benzersiz: `results/E5/runs.jsonl`.

## 2. Çalıştırma
| Alan | Değer |
|---|---|
| Kod | `results/E27/sandbox/xai_ids_audit_e27/e5_pipeline_select.py` (özgün `e5_pipeline`'ın tek hücre modlu kopyası; fark +47/−3, eğitim ve metrik kodu aynı) |
| Çalışma dizini | `<PROJECT>` (proje kökü); `PYTHONPATH=src;results/E27/sandbox` |
| Python ve paketler | `<USERHOME>\AppData\Local\Programs\Python\Python312\python.exe` 3.12.7; scikit-learn 1.8.0, imbalanced-learn 0.14.1, numpy 2.2.2, pandas 2.2.3, pyarrow 19.0.0 (E25 ön kontrolündeki sürümler) |
| Komut | `python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 --log results/E27/run/guard.jsonl --tag e27_e5_rf_m4_0319_s0 -- python -B -u -m xai_ids_audit_e27.e5_pipeline_select --config configs/e5.json --single-cell --fold 03-19 --feature-set ALL26_M4 --seed 0 --models RF --out results/E27/run/runs.jsonl` |
| Zaman (UTC) | 2026-10-18T23:22:27Z → 23:22:43Z |
| Çıkış kodu | **0**; standart hata boş |
| Kaynak koruyucu | status "ok", 15,0 s; disk 7,963 GB (değişmedi); sayfa dosyası değişmedi; en düşük RAM 0,77 GB |
| Çalışan hücre sayısı | 1 (`fold=03-19 RF ALL26_M4 seed=0 macroF1*=0.8681 mcc=0.8892 k=3`) |
| Çıktılar | `results/E27/run/runs.jsonl`, `folds.json`, `guard.jsonl`; `results/E27/run_stdout.txt`, `run_stderr.txt`, zaman damgaları, `run_exit_code.txt` |

`guard.jsonl` ve `run_stdout.txt` yorumlayıcının tam yolunu içeriyor; paylaşılmamalı.

## 3. Karşılaştırma
Betik: `results/E27/compare_e27.py`; tablo: `results/E27/comparison.csv`. **34/34 PASS** (+1 bilgi satırı: süre). **En büyük sayısal fark: 0,0.**

| Alan | Beklenen (kayıt) | Gözlenen | Sonuç |
|---|---|---|---|
| test_rows_sha | e01d4be744163237 | e01d4be744163237 | PASS |
| config_hash | cc734bc824f9569a | cc734bc824f9569a | PASS |
| features (22) | ALL26_M4 | aynı | PASS |
| n_train_fit | 401688 | 401688 | PASS |
| Karışıklık matrisi | [[13094,0,0],[1,16797,64],[0,2312,2416]] | aynı | PASS (birebir) |
| macro_f1_present_classes | 0.8680823553462673 | aynı | PASS (Δ=0) |
| balanced_accuracy_present_classes | 0.8357144954868367 | aynı | PASS (Δ=0) |
| mcc | 0.8892143566782257 | aynı | PASS (Δ=0) |
| accuracy | 0.9314669588282781 | aynı | PASS (Δ=0) |
| Sınıf bazında support, n_predicted, precision, recall, F1 (3 sınıf × 5) | kayıtlı | aynı | 15/15 PASS |
| `folds.json` 03-19 kaydı (eğitim/test sayıları, dosyalar, uygunluk, karma) | kayıtlı | aynı | PASS |
| `folds.json` (6 katlamanın tamamı) | `results/E5/folds.json` | aynı | PASS |

**Yuvarlama ve tam hassasiyet:** Raporlardaki yuvarlanmış değerler (ör. Tablo 3'te 0,8681) değil, kayıtlardaki tam hassasiyetli değerler karşılaştırıldı. Fark 0.

## 4. Sonuç: **YENİDEN ÜRETİLDİ**
Bu hücre **bu makine ve ortamda** birebir yeniden üretildi.

## 5. Değişen ve değişmeyen dosyalar
- **Değişmeyenler:** E27 öncesindeki 724 dosyanın (proje + kapsam dışı dosyalar) hepsi değişmedi (`results/E27_integrity/hash_comparison.csv`). Kapsananlar:
  - özgün `src/xai_ids_audit/e5_pipeline.py`;
  - `results/E5/*`;
  - E15, E19 ve E20 taslakları;
  - E11–E26 parmak izi listeleri (hepsi OK).
- **Yeni dosyalar:** Yalnızca `results/E27/`, `results/E27_integrity/` ve `reports/E27_*`. Karşılaştırma listesinde görünen 2 yeni dosya (`reports/E27_preflight_audit.md`, `reports/E27_protocol_and_selection_design.md`) çalıştırmadan önce yazılmış E27 raporlarıdır; beklenen değişiklik.
- **Denetim dışı:** İşletim sisteminin geçici dizini.

## 6. Bu sonucun doğrulamadıkları
- E5'in diğer 329 hücresi: diğer tohumlar, katlamalar, özellik kümeleri, LightGBM, DUMMY.
- Tablo 3'teki dört katlama ortalamaları (ör. 0,372 → 0,879) ve tohum aralıkları. Bu hücre ortalamanın beş tohumundan ve dört katlamasından yalnızca biri.
- Port ablasyonları (E7/E8), SHAP, hata analizleri, E0.
- Başka donanım, işletim sistemi veya kütüphane sürümündeki davranış.
- Dosya/dönem dışı değerlendirmenin takvim zamanı genellemesi olduğu (değildir).
- Bilimsel yorumların doğruluğu.
