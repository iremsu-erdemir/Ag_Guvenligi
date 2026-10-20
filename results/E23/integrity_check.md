# E23 — Bütünlük Kontrolü

Tarih: 19 Ekim 2026.

## Başlangıç
- **E22 listesinin kontrolü:** `sha256sum -c --quiet results/E22/pre_hashes.sha256` → **OK**.
- **Taslak karmaları:** `results/E23/draft_hashes_start.txt` dosyasına kaydedildi.

  | Dosya | SHA-256 |
  |---|---|
  | `reports/E15_manuscript_revision.md` | `9cd4ce26…0188` |
  | `reports/E19_manuscript_revision.md` | `e2d84651…99bb` |
  | `reports/E20_manuscript_revision.md` | `c41f755d…114b` |

- **Kapsam içi liste:** `results/E23/pre_hashes.sha256`, **517 dosya** (`results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests`; `results/E23`, `*.npy`, `__pycache__` hariç). E22 sandbox dosyaları dahil.
- **Kapsam dışı liste:** `results/E23/pre_hashes_out_of_scope.sha256`, **152 dosya**: `data/**/*.npy`, `data/raw/`, `external/`, `experiments/`, kök dosyalar, mevcut `__pycache__`.

## Bitiş
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c --quiet results/E23/pre_hashes.sha256` | 517 | **OK** |
| `sha256sum -c --quiet results/E23/pre_hashes_out_of_scope.sha256` | 152 | **OK** |
| `sha256sum -c results/E23/draft_hashes_start.txt` | E15, E19, E20 taslakları | **OK** (üçü de aynı) |
| `sha256sum -c --quiet results/E11…E22/pre_hashes.sha256` | 12 liste | Hepsi **OK** |
| `find . -newer …` (E23 dosyaları hariç) | Tüm proje | Yeni veya değişmiş dosya yok |
| `results/E24_repro` | Önerilen çıktı kökü | **Mevcut değil** (oluşturulmadı) |

Kapsam dışı dosyalar için yalnızca "E23 süresince değişmedi" denebilir.

## E23'ün oluşturduğu dosyalar
**reports:**
- `reports/E23_experiment_candidate_review.md`
- `reports/E23_reproduction_protocol.md`
- `reports/E23_remaining_issues.md`
- `reports/E23_submission_readiness.md`

**results/E23:**
- `candidate_comparison.csv`, `build_candidate_csv.py` (kayıtlardan değer aktarır; model eğitmez)
- `draft_hashes_start.txt`, `pre_hashes.sha256`, `pre_hashes_out_of_scope.sha256`
- `integrity_check.md` (bu dosya)

**Gizlilik taraması:** E23 raporlarında ve CSV'de kullanıcı adı veya IP adresi yok.

## Yapılmayanlar
- Model eğitimi, deney, SHAP, yeni metrik veya tekilleştirme çalıştırılmadı.
- Paket yüklenmedi; internet erişimi kullanılmadı.
- E22 sandbox yamaları özgün kaynaklara aktarılmadı.

## Sınır
Hash kontrolleri yalnızca dosyaların iki an arasında değişmediğini gösterir. Bilimsel doğruluğu veya yeniden üretilebilirliği kanıtlamaz.
