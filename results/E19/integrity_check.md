# E19 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## Başlangıç (aşama başında)
- **Girdi dosyaları:** İstenen 11 rapor ve `results/E6`, `results/E9`, `results/E18` klasörleri mevcut; eksik dosya yok.
- **E18 listesinin kontrolü:** `sha256sum -c results/E18/pre_hashes.sha256` → **OK**.
- **E15 taslağının karması:** `9cd4ce26c657b0e9ca9de07467de5f4d1a839788cf64df7da1db71836c6f0188`.
- **E19 başlangıç listesi:** `results/E19/pre_hashes.sha256` oluşturuldu. **401 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` (`results/E19/*`, `*.npy` ve `__pycache__` hariç). Oluşturma komutu: `find … -type f ! -path "results/E19/*" ! -name "*.npy" ! -path "*/__pycache__/*" | sort | xargs sha256sum`.

## Bitiş
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c --quiet results/E19/pre_hashes.sha256` | E19 öncesindeki 401 dosya | **OK**: çıktı yok, değişen veya silinen dosya yok |
| `sha256sum -c --quiet results/E18/pre_hashes.sha256` | 388 | **OK** |
| `sha256sum -c --quiet results/E17/pre_hashes.sha256` | 381 | **OK** |
| `sha256sum -c --quiet results/E16/pre_hashes.sha256` | 364 | **OK** |
| `sha256sum -c --quiet results/E15/pre_hashes.sha256` | 354 | **OK** |
| `sha256sum -c --quiet results/E14/pre_hashes.sha256` | 302 | **OK** |
| `sha256sum -c --quiet results/E13/pre_hashes.sha256` | 295 | **OK** |
| `sha256sum -c --quiet results/E12/pre_hashes.sha256` | 260 | **OK** |
| `sha256sum -c --quiet results/E11/pre_hashes.sha256` | 235 | **OK** |
| `sha256sum reports/E15_manuscript_revision.md` | E15 taslağı | `9cd4ce26…0188`: başlangıçla **aynı** |

## Yeni E19 dosyaları
`find … -newer results/E19/pre_hashes.sha256` ile listelendi.

**reports:**
- `reports/E19_manuscript_revision.md`
- `reports/E19_change_log.md`
- `reports/E19_shap_claim_evidence_matrix.md`
- `reports/E19_remaining_issues.md`
- `reports/E19_submission_readiness.md`

**results/E19:**
- `results/E19/shap_seed_scope_check.py`, `results/E19/shap_seed_scope_check.csv`
- `results/E19/numeric_check_E19.py`, `results/E19/numeric_claim_check_E19.csv`
- `results/E19/pre_hashes.sha256`, `results/E19/integrity_check.md` (bu dosya)

**Gizlilik taraması:** E19 çıktılarında IP adresi, `ROW_IDX` veya kullanıcı yolu yok (`grep` ile 0 eşleşme). `shap_seed_scope_check.csv` yalnızca toplulaştırılmış değerler ve açıklanan satır sayısı (900) içeriyor.

## Kapsam dışı kalanlar
- `*.npy` dosyaları (`data/interim/dedup_v1/*.dup.npy`) listelere dahil edilmedi. E19'da okunmadılar veya değiştirilmediler; ama karma ile doğrulanmadılar.
- `data/raw/`, `external/`, `experiments/`, proje kökündeki dosyalar (`README.md`, `requirements.txt`, `.docx`) ve `__pycache__` listelerin kapsamı dışında. E19'da bunlara yazılmadı; karma ile doğrulanmadılar.
- Taslağı üreten betik proje dışında, oturumun geçici klasöründe.

## Sınır
Hash kontrolleri yalnızca dosyaların kontrol edilen iki anda aynı içeriğe sahip olduğunu gösterir. Bilimsel doğruluğu veya sonuçların yeniden üretilebilirliğini kanıtlamaz.

## Yapılmayanlar
- Yeni deney, model eğitimi, yeni SHAP hesaplaması veya veri indirme yapılmadı.
- Hiçbir dosya silinmedi, taşınmadı veya dışarıya yüklenmedi.
- E-posta veya dış iletişim başlatılmadı.
- XAI_NIDS kodu kopyalanmadı.
- E18 yeniden üretim kılavuzundaki komutlar çalıştırılmadı.
