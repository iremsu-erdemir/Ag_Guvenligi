# E28 — Ön Denetim (Kaynak Port Çıkarma, Tek Hücre)

Tarih: 19 Ekim 2026. Bu belge çalıştırmadan önce yazıldı. Model eğitilmedi, SHAP hesaplanmadı.

## 1. Kayıtlı E8 deneyi
| Öğe | Durum |
|---|---|
| Konfigürasyon | `configs/e8.json`. Özellik kümeleri: `ALL26_M5_SRC` (M4 eksi `L4_SRC_PORT`, 21 özellik) ve `ALL26_M5_DST`. Tohumlar 0–4. `data` bloğu `configs/e5.json` ile aynı. M4/M6 referansları E7'den alınıyor (konfigürasyon açıklaması). |
| Dosya/dönem dışı kayıtlar | `results/E8/fold/runs.jsonl`: **120** kayıt = {RF, LGBM} × {M5_SRC, M5_DST} × 6 katlama × 5 tohum. Tek config_hash `9acae3aad181c20e`. Yinelenen anahtar yok. |
| Katlamalar | `results/E8/fold/folds.json`, `results/E5/folds.json` ile birebir aynı |
| Günlük | `results/logs/e8_fold.log`: 120 sonuç satırı; hata veya traceback yok |
| Özgün çalıştırma | `e5_pipeline --config ../configs/e8.json --models RF LGBM --out ../results/E8/fold/runs.jsonl`. Koruyucu etiketi "fold"; status "ok"; çıkış 0; 671,8 s |
| Hiperparametreler | Kodda (`e1_pipeline`), kayıtlarda değil. LGBM: `LGBMClassifier(random_state=seed, verbose=-1, n_jobs=-1)`, lightgbm 4.6.0 varsayılanları |

## 2. Hedef hücre kaydı
`LGBM / ALL26_M5_SRC / 03-19 / tohum 0`: kayıtlarda **tek** kayıt var.
- test_rows_sha `e01d4be744163237`: E27 ve SHAP katlamasıyla aynı test satırları.
- Tam beklenen değerler protokolde: `reports/E28_protocol_and_selection_design.md` §4.

## 3. Kod
- **Kullanılacak kod:** E27 seçim mekanizması, değiştirilmeden ve yalnızca okunarak (`results/E27/sandbox/xai_ids_audit_e27/e5_pipeline_select.py`, sha256 ilk 16 karakter `4a679640e3048b0e`). `--config configs/e8.json` ile çağrılacak.
- **Özgün kod:** `src/xai_ids_audit/e5_pipeline.py` ve E8 kodu değiştirilmedi.
- **Konfigürasyon:** E8, E5 ile aynı betiği farklı konfigürasyonla kullanıyor. Bu yüzden E8 için ayrı bir seçim kopyası gerekmedi.

## 4. Seçim testleri (model eğitimi yok)
Ayrıntı: `results/E28/selector_tests/` (yollar maskelendi).

| # | Test | Sonuç |
|---|---|---|
| 01 | `--fold` verildi, `--single-cell` yok | hata |
| 02 | tohum eksik | hata |
| 03 | iki model | hata |
| 04 | E8 konfigürasyonunda olmayan küme (`ALL26_M4`) | hata |
| 05 | konfigürasyonda olmayan tohum (7) | hata |
| 06 | `--out` = `results/E8/fold/runs.jsonl` (mevcut), prova olmadan | hata (veri yüklenmeden ve dizin oluşturulmadan önce) |
| 07 | dolu dizin `results/E8/fold/`, prova olmadan | hata (aynı) |
| 08 | prova, varsayılan tüm hücreler (`--models RF LGBM`), yeni yol | **120** hücre (E8 kayıt sayısıyla aynı) |
| 09 | prova, tek hücre | **1**: `('03-19', 'LGBM', 'ALL26_M5_SRC', 0)` |
| 10 | prova, olmayan katlama | hata |
| 11 | prova, mevcut `results/E8/fold/runs.jsonl` | 0 hücre; yazım yok |

**Prova notu:** Prova modu `--out` korumalarını tasarım gereği atlıyor. Bu yüzden 06 ve 07 prova olmadan çalıştırıldı; ikisi de veri yüklenmeden önce durdu. `results/E8/fold/runs.jsonl` karması testlerden önce ve sonra aynı. `results/E8/fold/` içinde yeni dosya oluşmadı.

## 5. Bütünlük
- Başlangıç listesi: `results/E28_integrity/pre_hashes.sha256`, **761** dosya (proje kapsamı + kapsam dışı dosyalar). Testlerden sonra tamamı OK.
- Taslak karmaları: `results/E28_integrity/draft_hashes_start.txt`.

## 6. Engel
Yok. Hedef yollar (`results/E28/run/`, `reports/E28_*`) boş veya yok.
