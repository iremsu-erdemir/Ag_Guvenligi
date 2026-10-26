# E22 — Bütünlük Kontrolü

Tarih: 19 Ekim 2026.

## Başlangıç
- **E21 listesinin kontrolü:** `sha256sum -c --quiet results/E21/pre_hashes.sha256` → **OK**.
- **Taslak karmaları:** `results/E22/draft_hashes_start.txt` dosyasına kaydedildi.

  | Dosya | SHA-256 |
  |---|---|
  | `reports/E15_manuscript_revision.md` | `9cd4ce26…0188` |
  | `reports/E19_manuscript_revision.md` | `e2d84651…99bb` |
  | `reports/E20_manuscript_revision.md` | `c41f755d…114b` |

- **Kapsam içi liste:** `results/E22/pre_hashes.sha256`, **452 dosya** (`results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests`; `results/E22`, `*.npy`, `__pycache__` hariç).
- **Kapsam dışı liste:** `results/E22/pre_hashes_out_of_scope.sha256`, **152 dosya**: `data/**/*.npy`, `data/raw/`, `external/`, `experiments/`, kök dizindeki `README.md`, `requirements.txt` ve `.docx`, mevcut `src/**/__pycache__/*`.

## Bitiş
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c --quiet results/E22/pre_hashes.sha256` | 452 | **OK** |
| `sha256sum -c --quiet results/E22/pre_hashes_out_of_scope.sha256` | 152 | **OK** |
| `sha256sum -c results/E22/draft_hashes_start.txt` | E15, E19, E20 taslakları | **OK** (üçü de aynı) |
| `sha256sum -c --quiet results/E21/pre_hashes.sha256` | 421 | **OK** |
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
| `find . -newer …` (E22 dosyaları hariç) | Tüm proje | Yeni veya değişmiş dosya yok; yeni `__pycache__` veya `.pytest_cache` yok |

Fark yok.

**Kapsam notu:** Kapsam dışı 152 dosya için yalnızca "**E22 süresince değişmedi**" denebilir. E11–E20 listeleri bu dosyaları içermediği için önceki aşamalardan beri değişmediklerini iddia etmiyorum. Ham dosyaların SHA-256'ları E21'de ingest kayıtlarıyla eşleşmişti.

## E22'nin oluşturduğu dosyalar
**reports:**
- `reports/E22_safe_sharing_inventory.md`
- `reports/E22_reproduction_safety_plan.md`
- `reports/E22_technical_changes.md`
- `reports/E22_remaining_issues.md`
- `reports/E22_submission_readiness.md`
- `reports/E22_reproduction_guide_revised.md`: E18 kılavuzunun yeni sürümü; özgün korunuyor.

**results/E22:**
- `sharing_inventory.csv`, `build_sharing_inventory.py`
- `make_sandbox.py`
- `sandbox/xai_ids_audit_e22/`: 12 dosya; 10 yamalı betik, `__init__.py`, `_e22_safe.py`
- `sandbox/requirements_E22.txt`
- `sandbox_diffs/*.diff` (11)
- `logs/` (01–05)
- `draft_hashes_start.txt`, `pre_hashes.sha256`, `pre_hashes_out_of_scope.sha256`
- `integrity_check.md` (bu dosya)

**Proje dışında (oturum geçici klasörü):** Özetleyici karşılaştırma çıktıları (`E22_summ`, `E22_summ2`), maskeleme betikleri.

## Aşama içi düzeltmeler (şeffaflık için)
- **Sandbox yeniden üretildi:** İlk sandbox sürümünde `e8_summarize` ad çakışması nedeniyle hata verdi. Sandbox klasörü (yalnızca E22'nin oluşturduğu dosyalar) silinip düzeltilmiş betikle yeniden üretildi.
- **Engellenen komut:** Bir silme komutu güvenlik denetimine takıldı ve **çalışmadı**. Sabit yolla yeniden yapıldı.
- **Maskeleme:** E22 günlük dosyalarındaki kullanıcı yolları maskelendi.
- **Etki:** Bunların hiçbiri önceki aşama dosyalarını etkilemedi (yukarıdaki kontroller).

**Gizlilik taraması:** E22 raporlarında, CSV'de, günlüklerde, fark dosyalarında ve `requirements_E22.txt`'te kullanıcı adı ve IP adresi yok (`grep`: 0 dosya).

## Sınır
Hash kontrolleri yalnızca dosyaların iki an arasında değişmediğini gösterir. Bilimsel doğruluğu veya yeniden üretilebilirliği kanıtlamaz.
