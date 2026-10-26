# E18 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## Başlangıç
- **E17 listesinin kontrolü:** İşe başlamadan önce `sha256sum -c results/E17/pre_hashes.sha256` → **OK**.
- **E18 başlangıç listesi:** `results/E18/pre_hashes.sha256` oluşturuldu. **388 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` (`results/E18/*`, `*.npy` ve `__pycache__` hariç).
- **E15 taslağının karması:** `9cd4ce26c657b0e9ca9de07467de5f4d1a839788cf64df7da1db71836c6f0188`.

## Bitiş
| Kontrol | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E18/pre_hashes.sha256` | 388 | **OK** |
| `sha256sum -c results/E17/pre_hashes.sha256` | 381 | **OK** |
| `sha256sum -c results/E16/pre_hashes.sha256` | 364 | **OK** |
| `sha256sum -c results/E15/pre_hashes.sha256` | 354 | **OK** |
| `sha256sum -c results/E14/pre_hashes.sha256` | 302 | **OK** |
| `sha256sum -c results/E13/pre_hashes.sha256` | 295 | **OK** |
| `sha256sum -c results/E12/pre_hashes.sha256` | 260 | **OK** |
| `sha256sum -c results/E11/pre_hashes.sha256` | 235 | **OK** |
| E15 taslağı | tek dosya | Karma aynı: **değişmedi** |

Önceki aşama dosyalarında değişiklik yok; raporlanacak eski/yeni hash farkı bulunmadı.

## E18'in oluşturduğu dosyalar (yalnızca E18 konumlarında)
**reports:**
- `reports/E18_repository_inventory.md`
- `reports/E18_shap_summary_plan.md`
- `reports/E18_reproduction_guide.md`
- `reports/E18_manuscript_conversion_plan.md`
- `reports/E18_pending_decisions.md`
- `reports/E18_remaining_issues.md`

**results/E18:**
- `results/E18/build_shap_summaries.py`
- `results/E18/shap_feature_importance_per_run.csv`
- `results/E18/shap_feature_importance_by_condition.csv`
- `results/E18/shap_group_shares.csv`
- `results/E18/shap_rank_stability_summary.csv`
- `results/E18/pre_hashes.sha256`
- `results/E18/integrity_check.md` (bu dosya)

SHAP özetlerinin durumu: **HOLD FOR REVIEW**.

## Yapılan okumalar (değişiklik değil)
- Metin dosyalarında desen taraması (IP, e-posta, kullanıcı yolu, satır anahtarları). Tarama sonucu proje dışında, oturum geçici klasöründe tutuldu.
- Parquet şeması, `.npz` dizi adları ve türleri, `.npy` türü ve boyutu.
- E6/E9 `.npz` dosyalarından yalnızca `shap` ve `features` dizileri; özetler bunlardan üretildi.

## Yapılmayanlar
- Yeni deney, model eğitimi, yeni SHAP hesaplaması veya veri toplama yapılmadı.
- Hiçbir dosya silinmedi, taşınmadı veya yeniden adlandırılmadı.
- Depo oluşturulmadı. Dışarıya veri veya kod yüklenmedi; hiçbir şey yayımlanmadı.
- Yeniden üretim kılavuzundaki komutlar çalıştırılmadı (yalnızca `build_shap_summaries.py` çalıştırıldı).
