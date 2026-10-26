# E30 — Bütünlük Denetimi

Tarih: 19 Ekim 2026.

| Kayıt | İçerik | Sonuç |
|---|---|---|
| `pre_hashes.sha256` / `post_hashes.sha256` | 814 dosya: proje kapsamı ve kapsam dışı dosyalar; `results/E30*` hariç | 814 değişmedi, 0 değişti, 0 eksik |
| `hash_comparison.csv` | Dosya bazında karşılaştırma | 5 yeni dosya, hepsi `reports/E30_*`: manuscript_revision, change_log, claim_audit, remaining_issues, submission_readiness |
| `draft_hashes_start.txt` | E13, E15, E19 ve E20 taslakları | Hepsi OK |
| `sources_start.sha256` | 74 dosya: `results/E29/*`, `reports/E29_*`, E6 ve E9 sonuçları | 0 başarısız |
| Önceki listeler | E11–E23 `pre_hashes` (kapsam dışı listeler dahil); E24/E25 `post_hashes`; E26 `pre_hashes`; E27, E28 ve E29 `pre`/`post` | Hepsi OK |

**Diğer kontroller:**
- **Karması alınamayan dosya:** yok. İşletim sisteminin geçici dizini denetim dışı.
- **`results/E30/` içeriği:** `make_e30.py`, `change_matrix.csv`, `numeric_check_e30.py`, `numeric_check_E30.csv`.
- **Kişisel yol taraması:** E30 çıktılarında 0 eşleşme.
- **`__pycache__`:** oluşmadı.
- **Üretim notu:** Bu aşamada yeni oluşturulmuş iki dosya (ilk taslak çıktısı ve değişiklik matrisi) satır sonu hatası nedeniyle silinip yeniden üretildi. E30 öncesine ait hiçbir dosya silinmedi veya değiştirilmedi.
