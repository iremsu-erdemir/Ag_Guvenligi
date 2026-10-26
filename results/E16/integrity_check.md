# E16 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## 1. Başlangıç
- **E15 listesinin kontrolü:** İşe başlamadan önce E15 listesi denetlendi: `sha256sum -c results/E15/pre_hashes.sha256` → **OK**.
- **E16 başlangıç listesi:** `results/E16/pre_hashes.sha256` oluşturuldu. **364 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` altındaki her şey (`results/E16/*`, `*.npy` ve `__pycache__` hariç). Bu kapsamda şunlar var:
  - E15 taslağı ve tüm E0–E15 çıktıları;
  - E14 ham kanıt kayıtları;
  - tam metinler;
  - önceki tüm parmak izi listeleri.
- **Temel taslak:** `reports/E15_manuscript_revision.md` korundu; E16'da yeni taslak üretilmedi.

## 2. Bitiş kontrolü (iki kez çalıştırıldı; ikisinde de aynı sonuç)
| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E16/pre_hashes.sha256` | E16 öncesindeki 364 dosya | **OK**: değişen veya silinen dosya yok |
| `sha256sum -c results/E15/pre_hashes.sha256` | 354 dosya | **OK** |
| `sha256sum -c results/E14/pre_hashes.sha256` | 302 dosya | **OK** |
| `sha256sum -c results/E13/pre_hashes.sha256` | 295 dosya | **OK** |
| `sha256sum -c results/E12/pre_hashes.sha256` | 260 dosya | **OK** |
| `sha256sum -c results/E11/pre_hashes.sha256` | 235 dosya | **OK** |

Önceki aşama dosyalarında değişiklik yok; raporlanacak önceki/yeni hash farkı bulunmadı.

**"Changed on disk" bildirimleri:** Oturumda E13–E15 dosyaları için bu tür bildirimler görüldü. Bunlar, ilgili aşamada dosyalar oluşturulurken yapılan düzenlemelerdi ve o aşamaların başlangıç listelerinden önceydi. Güncel parmak izleri E15 ve E16 başlangıç kayıtlarıyla birebir aynı.

## 3. E16'nın oluşturduğu dosyalar
`find … -newer results/E16/pre_hashes.sha256` ile listelendi; yalnızca E16 konumlarında.

**reports:**
- `reports/E16_decision_register.md`
- `reports/E16_source_access_report.md`
- `reports/E16_data_sharing_ethics_options.md`
- `reports/E16_publisher_inquiry_draft.md`: **taslak, gönderilmedi**
- `reports/E16_submission_checklist.md`
- `reports/E16_submission_readiness.md`

**results/E16:**
- `results/E16/pre_hashes.sha256`
- `results/E16/integrity_check.md` (bu dosya)

**results/E16/raw:** 9 ham yanıt.
- Semantic Scholar ve Unpaywall kayıtları (Komisarek 2022, TON 2026).
- IEEE ve DBLP yanıtları: ikisi de erişim engeli döndürdü.
- GitHub depo kaydı (XAI_NIDS, `license: null`).

## 4. Yapılmayanlar
- Yeni deney, model eğitimi, veri toplama veya hiperparametre araması yapılmadı. Deney sonuçları ve E15 taslağı değiştirilmedi.
- Ham veri hiçbir dış hizmete veya depoya yüklenmedi.
- E-posta gönderilmedi.
- Google Scholar, Scopus, Web of Science ve IEEE Xplore'da arama yapılmadı.
- Yazar, kurum, fon, etik, dergi veya DOI bilgisi eklenmedi.
