# E20 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## Başlangıç
- **E19 listesinin kontrolü:** `sha256sum -c --quiet results/E19/pre_hashes.sha256` → **OK**.
- **Başlangıç karmaları:**

  | Dosya | SHA-256 |
  |---|---|
  | `reports/E15_manuscript_revision.md` | `9cd4ce26c657b0e9ca9de07467de5f4d1a839788cf64df7da1db71836c6f0188` |
  | `reports/E19_manuscript_revision.md` | `e2d846515cd1be06593d26a258042a2a7cbe0bfe715b929e8f211acfbfed99bb` |

- **E20 başlangıç listesi:** `results/E20/pre_hashes.sha256` oluşturuldu. **412 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` (`results/E20/*`, `*.npy` ve `__pycache__` hariç).

## Bitiş
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c --quiet results/E20/pre_hashes.sha256` | 412 | **OK** (çıktı yok) |
| `sha256sum -c --quiet results/E19/pre_hashes.sha256` | 401 | **OK** |
| `sha256sum -c --quiet results/E18/pre_hashes.sha256` | 388 | **OK** |
| `sha256sum -c --quiet results/E17/pre_hashes.sha256` | 381 | **OK** |
| `sha256sum -c --quiet results/E16/pre_hashes.sha256` | 364 | **OK** |
| `sha256sum -c --quiet results/E15/pre_hashes.sha256` | 354 | **OK** |
| `sha256sum -c --quiet results/E14/pre_hashes.sha256` | 302 | **OK** |
| `sha256sum -c --quiet results/E13/pre_hashes.sha256` | 295 | **OK** |
| `sha256sum -c --quiet results/E12/pre_hashes.sha256` | 260 | **OK** |
| `sha256sum -c --quiet results/E11/pre_hashes.sha256` | 235 | **OK** |
| E15 taslağı | tek dosya | Karma başlangıçla **aynı** |
| E19 taslağı | tek dosya | Karma başlangıçla **aynı** |

## Yeni E20 dosyaları
`find … -newer results/E20/pre_hashes.sha256` ile listelendi.

**reports:**
- `reports/E20_manuscript_revision.md`
- `reports/E20_change_log.md`
- `reports/E20_shap_scope_audit.md`
- `reports/E20_remaining_issues.md`
- `reports/E20_submission_readiness.md`

**results/E20:**
- `results/E20/numeric_check_E20.py`, `results/E20/numeric_claim_check_E20.csv`
- `results/E20/pre_hashes.sha256`, `results/E20/integrity_check.md` (bu dosya)

**Gizlilik taraması:** E20 raporlarında IP adresi, `ROW_IDX` veya kullanıcı yolu yok (0 eşleşme).

## Kapsam dışı
Şunlar parmak izi listelerinde yok; E20'de bunlara yazılmadı, ama karma ile doğrulanmadılar:
- `*.npy` (`data/interim/dedup_v1`);
- `data/raw/`, `external/`, `experiments/`;
- kök dizindeki `README.md`, `requirements.txt`, `.docx`;
- `__pycache__`.

Taslağı üreten betik proje dışında, oturumun geçici klasöründe.

## Sınır
Hash kontrolü yalnızca dosyaların iki kontrol anı arasında değişmediğini gösterir. Bilimsel doğruluğu veya yeniden üretilebilirliği kanıtlamaz.

## Yapılmayanlar
- Yeni deney, model eğitimi, SHAP veya sıra katsayısı hesabı yapılmadı.
- Hiçbir dosya silinmedi, taşınmadı veya dışarıya yüklenmedi.
- Dış iletişim başlatılmadı.
