# E26 — Bütünlük Kontrolü

Tarih: 19 Ekim 2026.

## Başlangıç
- **Taslak karmaları:** `results/E26/draft_hashes_start.txt`. E15 `9cd4ce26…`, E19 `e2d84651…`, E20 `c41f755d…`.
- **`results/E26/pre_hashes.sha256`:** **714 dosya**, tek listede iki kapsam:
  - proje kapsamı: `results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests`; E24/E25 çıktıları dahil;
  - önceki listelerin dışında kalanlar: `data/**/*.npy`, `data/raw/`, `external/`, `experiments/`, kök dosyalar, mevcut `__pycache__`.

## Bitiş
| Kontrol | Sonuç |
|---|---|
| `sha256sum -c --quiet results/E26/pre_hashes.sha256` (714) | **OK** |
| `sha256sum -c results/E26/draft_hashes_start.txt` | E15, E19, E20 **OK** |
| `results/E11…E23/pre_hashes.sha256` (13 liste) | Hepsi **OK** |
| `results/E24_integrity/post_hashes.sha256`, `results/E25_integrity/post_hashes.sha256` | **OK** |
| `find . -newer pre_hashes.sha256` (E26 dosyaları hariç) | Yeni veya değişmiş dosya yok |

Önceki listelerin dışında kalan dosyalar için yalnızca "E26 süresince değişmedi" denebilir.

## E26'nın oluşturduğu dosyalar
**reports:**
- `reports/E26_claim_evidence_audit.md`
- `reports/E26_scientific_risks.md`
- `reports/E26_publication_blockers.md`
- `reports/E26_remaining_issues.md`
- `reports/E26_submission_readiness.md`

**results/E26:**
- `claim_evidence_matrix.csv` (41 satır)
- `build_claim_matrix.py`
- `draft_hashes_start.txt`, `pre_hashes.sha256`, `integrity_check.md`

**Gizlilik taraması:** Yeni raporlarda kullanıcı adı veya kişisel yol yok.

## Yapılmayanlar
Yeni deney, model eğitimi, SHAP veya metrik hesabı yapılmadı. Taslak veya kod değiştirilmedi.

## Sınır
Hash kontrolü bilimsel doğruluk kanıtı değildir.
