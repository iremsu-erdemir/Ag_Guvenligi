# E23 — Deney Adaylarının Değerlendirmesi

Tarih: 19 Ekim 2026.

**Ne yapıldı:** Yalnızca kayıtlar, kod, konfigürasyonlar ve raporlar okundu. **Hiçbir model eğitilmedi; deney çalıştırılmadı; yeni metrik hesaplanmadı.**

**Okunan kaynaklar:**
- Kayıtlar: `results/E1/runs.jsonl`, `results/E5/runs.jsonl`, `results/E8/random/runs.jsonl`.
- Kod: `src/xai_ids_audit/e1_pipeline.py` (`main`, `prepare`, `make_model`), `e5_pipeline.py`, `run_guarded.py`.
- E22 raporları ve sandbox; `reports/E21/` raporları.

**Makine okunur tablo:** `results/E23/candidate_comparison.csv` (6 aday).

## Karşılaştırma
| Aday | Deney | Model / özellik / tohum | Kayıtlı referans | Kod uyumu | Maliyet (tahmin) | Başlıca risk | Değerlendirme |
|---|---|---|---|---|---|---|---|
| **C1** | E1, P1 | RF / ALL26 / 0 | CM [[15403,1,0],[0,45190,38],[0,1,12490]]; accuracy 0,99945298; macro-F1 0,99932211; test karması `245e102b7ed57453` | Özgün `e1_pipeline` tek hücreyle sınırlanabiliyor (`--models RF --feature-sets ALL26 --seeds 0 --out …`) | Kayıtlı fit 6,77 s; toplam birkaç dakikanın altında | Düşük: RF `random_state=seed`; sürümler aynı (E21) | **Öneriliyor** |
| C2 | E1, P1 | LGBM / ALL26 / 0 | Kayıtlı | Aynı | Kayıtlı fit 3,18 s | `n_jobs=-1` ile çok iş parçacıklı birikimde küçük kayan nokta farkları olasılığı | İkinci adım |
| C3 | E1, P1 | DUMMY / ALL26 / 0 | macro-F1 0,2548 | Aynı | Saniyeler | Model davranışını sınamaz | Destekleyici |
| C4 | E5, P2 | RF / ALL26_M4 / 0, katlama 03-19 | macro-F1* 0,86808236; CM [[13094,0,0],[1,16797,64],[0,2312,2416]]; test karması `e01d4be744163237` | **Uyumsuz:** `e5_pipeline` hücre seçimi sunmuyor | Tam çalıştırma 330 koşu; kayıtlı toplam süre 2.119,5 s ≈ 35 dk + yükleme | Tek hücre için kod değişikliği veya küçültülmüş config gerekir; küçültülmüş config farklı config karması üretir | Şimdilik uygun değil |
| C5 | E8, P1 | RF / ALL26_M5_SRC / 0 | Kayıtlı | `e1_pipeline` ile mümkün | Birkaç dakika | C1 ile aynı | Üçüncü adım |
| C6 | E0 | RF/LGBM/DNN / F15 | Kayıtlı | `--out` yok; test oversampling; DNN deterministik değil | — | Yüksek | Uygun değil |

Süreler kayıtlı `time_fit_s` / `time_s` alanlarından. Toplam süre tahminleri **tahmindir**; veri yükleme ve diyagnostik adımları ölçülmedi.

## Öneri: C1 (E1, RF, ALL26, tohum 0)
**Gerekçe:**
1. **En küçük kapsam:** tek model, tek özellik kümesi, tek tohum.
2. **Tüm referanslar kayıtlı:** karışıklık matrisi, accuracy, macro-F1, MCC, balanced accuracy, sınıf bazında precision/recall/F1, AUC, `data_info` (eğitim/test sayıları, oversampling sonrası sayılar, görülen özellik vektörü oranı), test karması, config karması.
3. **Kod değişikliği gerekmiyor:** Özgün `e1_pipeline` mevcut seçeneklerle tek hücreyle sınırlanabiliyor ve yalnızca `--out` ile verilen yeni dosyaya yazıyor.
4. **Ön doğrulamalar hazır:** Veri yükleme ve bölme E21'de zaten doğrulandı: 243.743 satır; 5/5 test karması.
5. **Deterministik beklenir:** RF `random_state=seed`; `RandomOverSampler(random_state=seed)`; MinMax ölçekleme deterministik.

## Sınırlar
- C1'in eşleşmesi yalnızca **bu tek koşulun** aynı ortamda yeniden üretilebildiğini gösterir. Diğer modelleri (LightGBM), diğer koşulları, P2 dosya/dönem dışı sonuçlarını veya SHAP analizlerini doğrulamaz.
- Bilimsel yöntemin bütününün doğrulanması anlamına gelmez.
- Etik onay, veri paylaşım izni, yazarlık veya yayın izni sağlamaz.
