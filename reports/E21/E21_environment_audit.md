# E21 — Ortam Denetimi

Tarih: 19 Ekim 2026. Ortam değiştirilmedi: paket kurulmadı, internete erişilmedi. Kişisel yollar maskelendi: `<PROJECT>` = proje kökü, `<user>` = kullanıcı adı.

## 1. Python ve işletim sistemi
| Öğe | Gözlenen | Kaynak |
|---|---|---|
| Python | CPython 3.12.7 | `results/E21/environment_probe.txt` |
| İşletim sistemi | Windows 11 (sürüm 10.0.26300), AMD64 | Aynı |
| Yorumlayıcı konumu | Kullanıcının kendi Python 3.12 kurulumu (sanal ortam yok) | `requirements.txt` yorumu |

## 2. Paket sürümleri
11 sabitlenmiş paketin **11'i de** `requirements.txt` ile birebir aynı:

| Paket | Sürüm |
|---|---|
| numpy | 2.2.2 |
| pandas | 2.2.3 |
| pyarrow | 19.0.0 |
| scipy | 1.15.1 |
| scikit-learn | 1.8.0 |
| imbalanced-learn | 0.14.1 |
| lightgbm | 4.6.0 |
| tensorflow | 2.20.0 |
| shap | 0.51.0 |
| matplotlib | 3.9.2 |
| psutil | 6.0.0 |

Sabitlenmemiş olanlar:
- **PyMuPDF:** 1.26.0 kurulu; yalnızca literatür PDF'leri için, deneylerde kullanılmıyor.
- **pytest:** 9.0.3 kurulu; `requirements.txt`'te yok. Testler `python tests/<dosya>.py` biçiminde pytest olmadan da çalışıyor.

Eksik bağımlılık yok.

## 3. Sabit yerel yollar
- **`src/`, `tests/`, `configs/`:** Kullanıcı yolu, `C:\` veya `AppData` geçmiyor (grep: 0 eşleşme).
- **Yol çözümü:** Tüm yollar `src/xai_ids_audit/paths.py` içinde `ROOT = Path(__file__).resolve().parents[2]` üzerinden görelidir.
- **Konfigürasyonlar:** Veri dizinleri göreli yazılmış (`data/interim/…`) ve `ROOT` ile birleştiriliyor (`e1_pipeline.load`).
- **`requirements.txt` (2. satır, yorum):** Yorumlayıcının tam yolu yazılı (`C:\Users\<user>\AppData\Local\Programs\Python\Python312`).
  - **Öneri (uygulanmadı):** Yorum satırı "Installed in the user's existing Python 3.12 interpreter; no virtual environment was created" biçiminde yol içermeyecek şekilde değiştirilmeli.
  - `pytest` ve sabit sürümlü `PyMuPDF` eklenmesi düşünülebilir.
- **Günlükler:** `results/E8/guard.jsonl`, `results/E9/guard.jsonl` ve `results/logs/e8_*.log`, `e9_*.log` yorumlayıcı yolunu içeriyor (E18 envanteri). Kodla ilgisi yok; paylaşılmamalı.

## 4. Rastgelelik tohumları
| Kullanım | Tanım | Kaynak |
|---|---|---|
| Satır örneklemesi | `Generator(PCG64(SeedSequence([20261018, file_idx])))`, satır başına bir U | `ingest_simargl2022.py` l.151, l.161 |
| Bölme (P1) | `train_test_split(…, stratify=y, random_state=seed)`, tohum 0–4 | `e1_pipeline.split_ids` |
| Oversampling | `RandomOverSampler(sampling_strategy="not majority", random_state=seed)` | `e5_pipeline.py` l.130; E1 aynı |
| SHAP satırları ve arka plan | Sabit RNG (açıklanan satırlar 20261018; arka plan 1000+tohum) | `shap_e3e6.py`; E3/E6 ve E9 raporları |
| Gürültü özelliği | `noise_seed` (config) | `configs/e1.json` |

**Doğrulama (salt okuma):**
- Örnekleme RNG'si 19/19 dosyada saklanan seçim ve U değerlerini birebir üretti (`logs/08`).
- P1 bölmesi 5/5 tohumda kayıtlı test karmasını üretti (`logs/10`).

## 5. Çıktı dizinleri
- **Boru hatları:** `RESULTS / …` (paths.py) veya `--out`. E1/E5 boru hatları **ekleme modunda** çalışır; farklı config karması içeren bir dosyada durur.
- **Özetleyiciler, `e3_row_index`, `e3_diagnostics`, `ingest_simargl2022`:** Çıktı yolları **sabit** ve mevcut dosyaların **üzerine yazar** (ör. `results/E1/per_seed.csv`, `data/interim/dedup_v1/*.dup.npy`). Bu yüzden E21'de çalıştırılmadılar.

## 6. Veri dosyaları
| Öğe | Durum | Kanıt |
|---|---|---|
| Ham veri | `data/raw/simargl2022/`: 17 `.csv.zip` + 2 `.csv` (yazarların 19 dosyası). **19/19 dosyanın SHA-256'sı** `results/data_audit/file_stats_seed20261018.json` kaydıyla aynı | `logs/06` |
| Ara veri | `…_seed20261018/` (19 parquet), `…_dedup_v1/` (19 parquet), `dedup_v1/` (19 `.dup.npy`) mevcut. **`row_index_v1/` yok** | `logs/06` |
| Biçimler | Ara örneklemler parquet. Sütunlar: 31 ortak sütun + `SAMPLE_U`, `ROW_IDX`, `SOURCE_FILE`, `FILE_IDX` (IP sütunları dahil; paylaşılmamalı) | E18 envanteri |

## 7. Yapılan güvenli kontroller ve yan etkiler
- **Ortam:** Bayt kodu yazımı kapatıldı (`PYTHONDONTWRITEBYTECODE=1`, `python -B`); pytest önbelleği kapatıldı (`-p no:cacheprovider`).
- **Sonrasında doğrulananlar:**
  - Projede yeni dosya veya `__pycache__`/`.pytest_cache` oluşmadı.
  - Kapsam dışı 152 dosyanın karması da değişmedi: `.npy`, ham veri, `external/`, kök dosyalar, mevcut `__pycache__` (`results/E21/integrity_check.md`).
