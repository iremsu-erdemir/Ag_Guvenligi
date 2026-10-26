# E14 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## 1. Başlangıç
- **E13 kaydının kontrolü:** İşe başlamadan önce E13'ün parmak izi kaydı denetlendi: `sha256sum -c results/E13/pre_hashes.sha256` → **OK** (295 dosya).
- **E14 başlangıç listesi:** `results/E14/pre_hashes.sha256` oluşturuldu. **302 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` altındaki her şey (`results/E14/*`, `*.npy` ve `__pycache__` hariç). Bu kapsamda şunlar var:
  - E0–E13 raporları ve taslakları (E13 taslağı, değişiklik günlüğü ve kalan sorunlar dahil);
  - E1–E9 deney kodları, sonuçları ve tabloları;
  - E10/E11 literatür kayıtları;
  - mevcut tam metinler (`docs/literature/`, `E10/`, `E11/`);
  - önceki parmak izi dosyaları (E11, E12, E13).
- **E13 listesine dokunulmadı:** E13'ün kendi listesi değiştirilmedi.

## 2. Bitiş kontrolü
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E14/pre_hashes.sha256` | E14 öncesinde var olan 302 dosya | **OK**: değişen veya silinen dosya yok |
| `sha256sum -c results/E13/pre_hashes.sha256` | E13 başlangıcındaki 295 dosya | **OK** |
| `sha256sum -c results/E12/pre_hashes.sha256` | 260 dosya | **OK** |
| `sha256sum -c results/E11/pre_hashes.sha256` | 235 dosya | **OK** |

Bütünlük kontrolü başarısız olmadı; hiçbir eski dosya değiştirilmedi veya geri alınmadı.

## 3. Yeni oluşturulan dosyalar (yalnızca E14)
**İstenen çıktılar:**
- `reports/E14_source_verification.md`
- `reports/E14_submission_readiness.md`
- `reports/E14_author_decisions.md`
- `results/E14/bibliographic_verification.csv` (UTF-8 BOM'lu; tüm alanlar tırnaklı; 28 satır × 16 sütun)
- `results/E14/claim_source_matrix.csv` (UTF-8 BOM'lu; tüm alanlar tırnaklı; 35 satır × 10 sütun)
- `results/E14/integrity_check.md`
- `results/E14/pre_hashes.sha256`

**Yardımcı betikler** (yalnızca kaydedilmiş dosyaları okur; model eğitmez):
- `results/E14/build_csvs.py`
- `results/E14/build_claim_matrix.py`

**Kanıt kayıtları:** `results/E14/raw/` altında, 18.10.2026'da alınmış 41 dosya.
- 24 Crossref kaydı (`crossref_*.json`).
- Kaggle API kaydı (`kaggle_simargl2022.json`).
- OpenAlex kayıtları (`openalex_komisarek2022.json`, `openalex_ton2026.json`).
- Unpaywall kaydı (`unpaywall_ton2026.json`).
- arXiv API ve abs sayfası.
- imec deposu kayıtları (`imec_pid.json`, `imec_bundles.json`, `imec_dhooge2022a.html`).
- Springer bölüm sayfası.
- USENIX, NeurIPS ve nProbe sayfaları; NeurIPS BibTeX.
- Erişilemeyen sayfaların yanıtları: ACM (Cloudflare sayfası), IEEE (boş yanıt).

**Yeni tam metin** (yeni klasörde; mevcut tam metinlere dokunulmadı):
- `docs/literature/E14/DHooge2022a_DIMVA_accepted.pdf`: imec deposu, "Accepted version", ambargo bitişi 24.06.2023.
- `docs/literature/E14/DHooge2022a_DIMVA_accepted.txt`: metin çıkarımı (izole Python modu, `-I`).

**Silinen dosya:** Yalnızca E14 sırasında oluşturulan bir dosya silindi: e-posta adresini User-Agent başlığında taşıyan ilk Crossref sorgusunun yanıtı. Aynı kayıt genel bir User-Agent ile yeniden alındı. E14 öncesi dosyaların hiçbiri silinmedi.

## 4. Yapılmayanlar
- Yeni deney, model eğitimi veya veri toplama yapılmadı; veri kümesi yeniden oluşturulmadı. E1–E9 sonuçları yeniden hesaplanmadı.
- E13 taslağı değiştirilmedi.
- Google Scholar, Scopus, Web of Science veya IEEE Xplore'da arama yapılmadı.
