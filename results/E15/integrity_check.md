# E15 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## 1. Başlangıç
- **E14 listesinin kontrolü:** İşe başlamadan önce E14 listesi denetlendi: `sha256sum -c results/E14/pre_hashes.sha256` → **OK**.
- **E15 başlangıç listesi:** `results/E15/pre_hashes.sha256` oluşturuldu. **354 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` altındaki her şey (`results/E15/*`, `*.npy` ve `__pycache__` hariç). Bu kapsamda şunlar var:
  - E0–E14 raporları ve taslakları;
  - E1–E9 kod, sonuç ve tabloları;
  - E10/E11 literatür kayıtları;
  - E14 ham kanıt kayıtları ve tam metinler (`docs/literature/E14/` dahil);
  - önceki tüm parmak izi listeleri.

## 2. Bitiş kontrolü
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E15/pre_hashes.sha256` | E15 öncesindeki 354 dosya | **OK**: değişen veya silinen dosya yok |
| `sha256sum -c results/E14/pre_hashes.sha256` | 302 dosya | **OK** |
| `sha256sum -c results/E13/pre_hashes.sha256` | 295 dosya | **OK** |
| `sha256sum -c results/E12/pre_hashes.sha256` | 260 dosya | **OK** |
| `sha256sum -c results/E11/pre_hashes.sha256` | 235 dosya | **OK** |

Önceki aşama dosyalarında değişiklik yok. Gizlenen veya geri alınan bir değişiklik yok.

## 3. E15 çıktıları (yalnızca E15 konumlarında)
`find … -newer results/E15/pre_hashes.sha256` komutuyla başlangıçtan sonra oluşan dosyalar listelendi. Yalnızca şunlar çıktı:

**reports:**
- `reports/E15_manuscript_revision.md`
- `reports/E15_change_log.md`
- `reports/E15_remaining_issues.md`
- `reports/E15_submission_readiness.md`

**results/E15:**
- `results/E15/change_matrix.csv` (UTF-8 BOM'lu, tüm alanlar tırnaklı; 24 satır × 8 sütun)
- `results/E15/build_change_matrix.py`
- `results/E15/numeric_check_E15.py`: E13 kontrol betiğinin E15 taslağını okuyan kopyası. Model eğitmez; yalnızca kayıtlı sonuçları okur.
- `results/E15/numeric_claim_check_E15.csv`
- `results/E15/integrity_check.md` (bu dosya)
- `results/E15/pre_hashes.sha256`

Taslağı üreten betik proje dışında, oturumun geçici klasöründe tutuldu. Betik E13 taslağını yalnızca okur ve var olan bir E15 dosyasının üzerine yazmayı reddeder.

## 4. İçerik koruma kontrolleri
- **Sayısal kontrol:** 151 iddiadan 147'si doğrulandı (E13 ile aynı). Kalan 4 kayıt E13'te kaldırılmış eski ifadelere ait.
- **Tablolar:** Tablo 2, 3 ve 4 metin olarak E13 ile birebir aynı.
- **Sayılar:** E13 gövdesindeki her sayısal değer E15'te de var. Azalan tek "11" ve "12" geçişleri, başlık notundaki dosya adlarıydı (E11/E12 → E13/E14).
- **Yapılmayanlar:** Yeni deney, model eğitimi, veri toplama veya hiperparametre araması yapılmadı. Hiçbir veri bir depoya yüklenmedi.
