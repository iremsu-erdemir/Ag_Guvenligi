# E24 — Bütünlük Raporu

Tarih: 19 Ekim 2026.

## Kapsam
- **`results/E24_integrity/pre_hashes.sha256`:** Çalıştırmadan önce, **679 dosya**. İki kapsam tek listede:
  - **Proje kapsamı:** `results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests` (`results/E24_*`, `*.npy`, `__pycache__` hariç).
  - **Önceki listelerin dışında kalanlar:** `data/**/*.npy`, `data/raw/`, `external/`, `experiments/`, kök dizindeki `README.md`, `requirements.txt` ve `.docx`, mevcut `src/**/__pycache__/*`.
- **`results/E24_integrity/post_hashes.sha256`:** Çalıştırmadan sonra, aynı kapsam.
- **`results/E24_integrity/hash_comparison.csv`:** Dosya bazında önce/sonra karması ve durum. Kapsam sütununda `in_scope` veya `out_of_prior_lists`.

## Sonuçlar
| Kontrol | Sonuç |
|---|---|
| Önce/sonra karşılaştırması | **679 aynı, 0 değişmiş, 0 kaybolan, 0 yeni** |
| Karşılaştırma dosyaları yazıldıktan sonra yeniden `sha256sum -c results/E24_integrity/pre_hashes.sha256` | **OK** |
| `sha256sum -c results/E23/draft_hashes_start.txt` | E15, E19, E20 taslakları **OK** (`9cd4ce26…`, `e2d84651…`, `c41f755d…`) |
| `sha256sum -c results/E11…E23/pre_hashes.sha256` (13 liste) | Hepsi **OK** |
| `find . -newer pre_hashes.sha256` (E24 klasörleri hariç) | Yeni veya değişmiş dosya yok; yeni `__pycache__` yok |
| Ham veri, `.npy`, `external/` ve kök dosyalar | Bu aşamada değişmedi |
| Önceki deney sonuçları (`results/E1` … `results/E23`) | Değişmedi |

**Üzerine yazma:** Hiçbir mevcut dosyanın üzerine yazılmadı. Yeni dosyalar yalnızca `results/E24_repro/`, `results/E24_integrity/` ve `reports/E24_*.md` içinde.

**Kapsam notu:** Önceki listelerin dışında kalan dosyalar için yalnızca "E24 süresince değişmedi" denebilir; daha eski dönemler için iddia yok.

**Proje dışı yazımlar:** scikit-learn/joblib `n_jobs=-1` ile işletim sisteminin geçici dizinini kullanmış olabilir. Bu proje dışında ve izlenmedi.

## Sınır
Hash kontrolü yalnızca dosyaların iki an arasında değişmediğini gösterir. Bilimsel doğruluk kanıtı değildir.
