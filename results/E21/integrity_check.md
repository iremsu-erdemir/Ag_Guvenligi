# E21 — Bütünlük Kontrolü

Tarih: 19 Ekim 2026.

## Başlangıç
- **E20 listesinin kontrolü:** `sha256sum -c --quiet results/E20/pre_hashes.sha256` → **OK**.
- **Taslak karmaları:** `results/E21/draft_hashes_start.txt` dosyasına kaydedildi.

  | Dosya | SHA-256 |
  |---|---|
  | `reports/E15_manuscript_revision.md` | `9cd4ce26c657b0e9ca9de07467de5f4d1a839788cf64df7da1db71836c6f0188` |
  | `reports/E19_manuscript_revision.md` | `e2d846515cd1be06593d26a258042a2a7cbe0bfe715b929e8f211acfbfed99bb` |
  | `reports/E20_manuscript_revision.md` | `c41f755de4c22203aad7c8369b08a1f9c96e84a31b86f7dba3839d67b05d114b` |

- **Kapsam içi liste:** `results/E21/pre_hashes.sha256`, **421 dosya** (`results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests`; `results/E21`, `reports/E21`, `*.npy`, `__pycache__` hariç).
- **Kapsam dışı ek liste (E21'de ilk kez):** `results/E21/pre_hashes_out_of_scope.sha256`, **152 dosya**:
  - `data/**/*.npy` (tekilleştirme maskeleri);
  - `data/raw/` (ham veri);
  - `external/` (XAI_NIDS);
  - `experiments/`;
  - kök dizindeki `README.md`, `requirements.txt`, `.docx`;
  - mevcut `src/**/__pycache__/*`.

  Amaç, salt okunur kontrollerin bu dosyalara dokunmadığını göstermek.

## Bitiş
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c --quiet results/E21/pre_hashes.sha256` | 421 | **OK** |
| `sha256sum -c --quiet results/E21/pre_hashes_out_of_scope.sha256` | 152 (kapsam dışı dosyalar) | **OK** |
| `sha256sum -c results/E21/draft_hashes_start.txt` | E15, E19, E20 taslakları | **OK** (üçü de aynı) |
| `sha256sum -c --quiet results/E20/pre_hashes.sha256` | 412 | **OK** |
| `sha256sum -c --quiet results/E19/pre_hashes.sha256` | 401 | **OK** |
| `sha256sum -c --quiet results/E18/pre_hashes.sha256` | 388 | **OK** |
| `sha256sum -c --quiet results/E17/pre_hashes.sha256` | 381 | **OK** |
| `sha256sum -c --quiet results/E16/pre_hashes.sha256` | 364 | **OK** |
| `sha256sum -c --quiet results/E15/pre_hashes.sha256` | 354 | **OK** |
| `sha256sum -c --quiet results/E14/pre_hashes.sha256` | 302 | **OK** |
| `sha256sum -c --quiet results/E13/pre_hashes.sha256` | 295 | **OK** |
| `sha256sum -c --quiet results/E12/pre_hashes.sha256` | 260 | **OK** |
| `sha256sum -c --quiet results/E11/pre_hashes.sha256` | 235 | **OK** |
| `find . -newer …` (E21 klasörleri hariç) | Tüm proje | Yeni veya değişmiş dosya yok; yeni `__pycache__` veya `.pytest_cache` yok |

**Kapsam notu:** E11–E20 listeleri `.npy`, ham veri, `external/` ve kök dosyaları içermiyordu. Bu dosyalar için doğrulama yalnızca **E21 içinde** yapıldı: başlangıç ve bitiş karşılaştırması. Önceki aşamalarda değişip değişmedikleri bu yolla gösterilemez. Ancak ham dosyaların SHA-256'ları ingest sırasında kaydedilen değerlerle aynı (`logs/06_inputs.txt`).

## Yeni E21 dosyaları
**reports/E21/:**
- `E21_environment_audit.md`
- `E21_reproduction_audit.md`
- `E21_deduplication_review.md`
- `E21_remaining_issues.md`
- `E21_submission_readiness.md`

**results/E21/:**
- `reproducibility_status.csv`, `build_status_csv.py`
- `environment_probe.txt`
- `logs/01_syntax.txt` … `logs/11_fold_split.txt`, `logs/05_help_*.txt` (9 dosya)
- `draft_hashes_start.txt`
- `pre_hashes.sha256`, `pre_hashes_out_of_scope.sha256`
- `integrity_check.md` (bu dosya)

**Gizlilik taraması:** E21 çıktılarında kullanıcı adı, kullanıcının IP adresi veya veri kümesi IP adresi yok (`grep`: 0 dosya).

## Sınır
Hash kontrolleri yalnızca dosyaların iki an arasında değişmediğini gösterir. Bilimsel doğruluğu veya deneylerin yeniden üretilebilirliğini kanıtlamaz.
