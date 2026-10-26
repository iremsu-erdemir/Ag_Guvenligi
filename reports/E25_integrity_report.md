# E25 — Bütünlük Raporu

Tarih: 19 Ekim 2026.

## Kapsam
- **`results/E25_integrity/pre_hashes.sha256`:** Çalıştırmadan önce, **697 dosya**. `reports/E25_preflight.md` dahil.
  - **Proje kapsamı:** `results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests` (E25 klasörleri, `*.npy` ve `__pycache__` hariç). E24 sonuçları dahil.
  - **Önceki listelerin dışında kalanlar:** `data/**/*.npy`, `data/raw/`, `external/`, `experiments/`, kök dosyalar, mevcut `src/**/__pycache__/*`.
- **`post_hashes.sha256`:** Aynı kapsam, çalıştırmadan sonra.
- **`hash_comparison.csv`:** Dosya bazında karşılaştırma.

## Sonuçlar
| Kontrol | Sonuç |
|---|---|
| Önce/sonra | **697 aynı, 0 değişmiş, 0 kaybolan, 0 yeni** |
| E15, E19, E20 taslakları (`results/E23/draft_hashes_start.txt`) | **OK** |
| E11–E23 parmak izi listeleri (13) | Hepsi **OK** |
| E24 listeleri (`results/E24_integrity/pre_hashes.sha256`, `post_hashes.sha256`) | **OK**; E24 RF sonuçları değişmedi |
| `find . -newer pre_hashes.sha256` (E25 klasörleri hariç) | Yeni veya değişmiş dosya yok; yeni `__pycache__` yok |
| Girdi dosyaları (ara parquet örneklemleri, `configs/e1.json`, ham veri, `.npy`) | Değişmedi |

**Üzerine yazma:** Yok. Yeni dosyalar yalnızca `results/E25_repro/`, `results/E25_integrity/` ve `reports/E25_*.md` içinde.

**Kapsam notu:** Önceki listelerin dışında kalan dosyalar için yalnızca "E25 süresince değişmedi" denebilir. İşletim sisteminin geçici dizini izlenmedi.

## Sınır
Hash kontrolü yalnızca dosyaların iki an arasında değişmediğini gösterir. Bilimsel doğruluk kanıtı değildir.
