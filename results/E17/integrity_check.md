# E17 — Bütünlük Kontrolü

Tarih: 18 Ekim 2026.

## Başlangıç
- **E16 listesinin kontrolü:** İşe başlamadan önce `sha256sum -c results/E16/pre_hashes.sha256` → **OK**.
- **E17 başlangıç listesi:** `results/E17/pre_hashes.sha256` oluşturuldu. **381 dosya** içeriyor: `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` (`results/E17/*`, `*.npy` ve `__pycache__` hariç). E16 çıktılarının tamamı bu kapsamda.
- **E15 taslağının başlangıç karması:** `reports/E15_manuscript_revision.md` SHA-256 = `9cd4ce26c657b0e9ca9de07467de5f4d1a839788cf64df7da1db71836c6f0188`.

## Bitiş
| Kontrol | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E17/pre_hashes.sha256` | 381 dosya | **OK** |
| `sha256sum -c results/E16/pre_hashes.sha256` | 364 | **OK** |
| `sha256sum -c results/E15/pre_hashes.sha256` | 354 | **OK** |
| `sha256sum -c results/E14/pre_hashes.sha256` | 302 | **OK** |
| `sha256sum -c results/E13/pre_hashes.sha256` | 295 | **OK** |
| `sha256sum -c results/E12/pre_hashes.sha256` | 260 | **OK** |
| `sha256sum -c results/E11/pre_hashes.sha256` | 235 | **OK** |
| E15 taslağı | tek dosya | Karma başlangıçla aynı (`9cd4ce26…0188`): **değişmedi** |

Önceki aşama dosyalarında değişiklik yok.

## E17'nin oluşturduğu dosyalar
`find … -newer results/E17/pre_hashes.sha256` ile listelendi.

**reports:**
- `reports/E17_advisor_decision_brief.md`
- `reports/E17_reproducibility_plan.md`
- `reports/E17_journal_selection_requirements.md`
- `reports/E17_remaining_blockers.md`
- `reports/E17_next_actions.md`

**results/E17:**
- `results/E17/pre_hashes.sha256`
- `results/E17/integrity_check.md` (bu dosya)

**Oluşturulmayan dosya:** `reports/E17_publisher_inquiry_draft.md`. Gerekli görülmedi: E16 taslağı istenen beş soruyu tarafsız biçimde içeriyor, "gönderilmedi" ve "onay gerekli" uyarılarını taşıyor. E17'de yeni bilgi ortaya çıkmadı.

## Yapılmayanlar
- Yeni deney, model eğitimi veya veri toplama yapılmadı. Sayısal sonuçlara dokunulmadı.
- Hiçbir dosya dışarıya yüklenmedi; e-posta gönderilmedi.
- Yazarlık, etik, lisans veya veri paylaşımı konusunda hiçbir karar verilmedi; öneriler öneri olarak işaretli.
- E17'deki tek dosya okuması: `data/interim` parquet dosyasının şeması (sütun adları) ve bir tekilleştirme maskesinin türü/boyutu, paylaşım planı için. Veri değiştirilmedi.
