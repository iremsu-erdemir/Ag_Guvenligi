# E25 — Çalıştırma Raporu

Tarih: 19 Ekim 2026 (yerel) · Koşul: **E1 / LightGBM / ALL26 / tohum 0**. Başka hiçbir koşul çalıştırılmadı.

Ön kontroller ve sabitlenmiş ölçütler: `reports/E25_preflight.md`. Bu rapor çalıştırmadan önce yazıldı; 10/10 kontrol geçti.

## Çalıştırma
| Alan | Değer |
|---|---|
| Çalışma dizini | `<PROJECT>\src` |
| Python | `<USERHOME>\AppData\Local\Programs\Python\Python312\python.exe` (3.12.7; E24 ile aynı yorumlayıcı) |
| Paketler | lightgbm 4.6.0, scikit-learn 1.8.0, imbalanced-learn 0.14.1, numpy 2.2.2, pandas 2.2.3, pyarrow 19.0.0, scipy 1.15.1, psutil 6.0.0 |
| Ortam | `PYTHONDONTWRITEBYTECODE=1`, `PYTHONIOENCODING=utf-8`; her iki süreçte `-B` |
| Komut | `python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 --log ../results/E25_repro/guard.jsonl --tag e1_lgbm_all26_s0 -- python -B -u -m xai_ids_audit.e1_pipeline --config ../configs/e1.json --models LGBM --feature-sets ALL26 --seeds 0 --out ../results/E25_repro/E1/runs.jsonl` |
| Başlangıç / bitiş (UTC) | 2026-10-18T22:41:39Z / 2026-10-18T22:42:00Z |
| Çıkış kodu | **0** |
| Model eğitimi süresi | 3,69 s (kayıtlı: 3,18 s; karşılaştırılmadı) |
| Kaynak koruyucu | status "ok", returncode 0, 20,0 s. Boş disk 8,166 → 8,171 GB; sayfa dosyası 9097 MB (değişmedi); kullanılabilir RAM başlangıçta 0,96 GB, en düşük **0,40 GB** (eşik 0,25 GB) |
| Standart hata | Boş (0 bayt) |
| Standart çıktı | `loaded 243,743 rows …; config 1f23d5bd5579b962` · `LGBM ALL26 seed=0 macroF1=0.9998 mcc=0.9997 bacc=0.9999 seen=0.000` |

## Oluşan dosyalar (yalnızca yeni kökte)
**`results/E25_repro/`:**
- `E1/runs.jsonl`: LightGBM kaydı; yeni üretildi, E24 RF sonucu kullanılmadı.
- `guard.jsonl`, `stdout.txt`, `stderr.txt`, `start_utc.txt`, `end_utc.txt`, `exit_code.txt`
- `compare_lgbm.py`, `comparison.csv`

**`results/E25_integrity/`:**
- `pre_hashes.sha256`, `post_hashes.sha256`, `hash_comparison.csv`

**Gizlilik:** `guard.jsonl` ve `stdout.txt` yorumlayıcının tam yolunu, dolayısıyla kullanıcı adını içeriyor. Bu rapora maskelenerek aktarıldı; özgün dosyalar **paylaşılabilir değil**.

## Notlar
- **Bellek:** Kullanılabilir RAM eşiğe 0,15 GB yaklaştı. Daha büyük koşularda bellek baskısı riski var.
- **Koruyucu sınırı:** Koruyucu hacim tabanlıdır ve küçük beklenmeyen yazımları durduramaz (`reports/E25_preflight.md` §3). Bu tür yazımlar sonrası karma kontrolüyle tespit edilir; bu çalıştırmada yeni veya değişmiş dosya bulunmadı.
