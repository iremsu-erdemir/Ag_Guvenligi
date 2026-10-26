# E29 — Bütünlük Raporu

Tarih: 19 Ekim 2026.

## 1. Yöntem
| Kayıt | İçerik |
|---|---|
| `results/E29_integrity/pre_hashes.sha256` | Başlangıç: **792** dosya. Proje kapsamı (`results`, `configs`, `reports`, `docs`, `data/interim`, `src`, `tests`) ve kapsam dışı dosyalar (`data/**/*.npy`, `data/raw`, `external`, `experiments`, `README.md`, `requirements.txt`, `.docx`, mevcut `__pycache__`) |
| `results/E29_integrity/post_hashes.sha256` | Bitiş: aynı kapsam (`results/E29*` hariç) |
| `results/E29_integrity/hash_comparison.csv` | Dosya bazında karşılaştırma |
| `results/E29_integrity/draft_hashes_start.txt` | E15, E19 ve E20 taslakları |
| `results/E29_integrity/shap_sources_start.sha256` | E6 ve E9 sonuç dosyalarının tamamı (57 dosya; `diagnostic_only` dahil) |

## 2. Sonuç
| Denetim | Sonuç |
|---|---|
| Başlangıç ve bitiş karşılaştırması | **792 değişmedi**, 0 değişti, 0 eksik. 1 yeni dosya: `reports/E29_preflight_audit.md` (hesaplamadan önce yazılan E29 raporu; beklenen) |
| E15 / E19 / E20 taslakları | OK (`9cd4ce26…`, `e2d84651…`, `c41f755d…`; beklenen karmalarla aynı) |
| E6 ve E9 sonuçları (57 dosya) | OK, 0 başarısız |
| Önceki listeler | E11–E23 `pre_hashes` (E21–E23 kapsam dışı listeleri dahil); E24/E25 `post_hashes`; E26 `pre_hashes`; E27 ve E28 `pre`/`post`: **hepsi OK, 0 başarısız** |
| Kaynak kod (`src/`) | Değişmedi. E29 betikleri yalnızca `results/E29/` altında |
| `__pycache__` | `python -B` ve `PYTHONDONTWRITEBYTECODE=1` kullanıldı. Yeni önbellek oluşmadı |

**Karması alınamayan dosya: yok.** İşletim sisteminin geçici dizini denetim dışı.

## 3. Yeni dosyalar (yalnızca izin verilen yollar)
- **`results/E29/`:**
  - betikler: `inventory_e29.py`, `seedwise_e29.py`, `claim_values_e29.py`;
  - envanter: `preflight_inventory.csv`, `preflight_row_relations.csv`;
  - analiz: `seedwise_similarity.csv`, `seedwise_share_comparison.csv`, `seedwise_shares_per_run.csv`, `seedmatched_cross_condition.csv`, `excluded_or_incomplete_conditions.csv`, `verification_vs_stored.csv`, `e20_claim_values.csv`;
  - çıktı kaydı: `seedwise_e29_stdout.txt`.
- **`results/E29_integrity/`:** Yukarıdaki kayıtlar.
- **`reports/`:** `E29_preflight_audit.md`, `E29_SHAP_seedwise_similarity_report.md`, `E29_remaining_issues.md`, `E29_integrity_report.md`.

Her betik, çıktı dosyası zaten varsa yazmayı reddeden bir denetimle başlıyor. Hiçbir mevcut dosyaya yazılmadı.

## 4. Paylaşım
- `results/E29/` ve `reports/E29_*` içinde kullanıcı adı veya kişisel yol yok (tarama: 0 eşleşme).
- Satır düzeyinde veri yok: yalnızca özellik düzeyinde özetler ve satır sayıları var.

## 5. Yapılmayanlar
Model eğitimi, SHAP hesabı, önceki deneylerin yeniden çalıştırılması, dış bağlantı, e-posta, veri yükleme: **hiçbiri yapılmadı.**
