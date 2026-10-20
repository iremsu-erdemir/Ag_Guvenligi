# E21 — Tekilleştirme İncelemesi

Tarih: 19 Ekim 2026 · Kod: `src/xai_ids_audit/e3_row_index.py` (1. adım), `src/xai_ids_audit/e3_diagnostics.py` (2. adım). **Tam veri tekilleştirmesi çalıştırılmadı.**

## 1. Algoritma (koddan doğrulandı)
1. **Okuma:** Her ham dosya (ZIP veya CSV) 500.000 satırlık parçalarla okunur. Okunan sütunlar `COMMON_COLS` olarak tanımlı **31 ortak sütundur**:
   - 29 özellik, `ALERT` ve `ANALYSIS_TIMESTAMP`;
   - 19–20 Mart dosyalarındaki ek `ANOMALY` sütunu hariç.

   Okuma `dtype=str, keep_default_na=False` ile yapılır; değerler ham metin olarak kalır ve "None" etiketi NaN'a dönmez (l.31–39, l.60–61).
2. **Satır karması:** `pd.util.hash_pandas_object(ch, index=False)`; sabit sütun sırasıyla satır başına 64-bit karma (l.63). Ek olarak `FLOW_ID` uint32 olarak saklanır.
3. **Tam satır eşitliği:** Doğrudan karşılaştırılmaz; **64-bit karma eşitliği** ile belirlenir.
   - Çakışma güvencesi olarak, kopyalarda `FLOW_ID` eşitliği kova başına ilk 200.000 kopya için kontrol edilir (l.109–113). Sonuç: 0 uyuşmazlık.
   - Çakışma olasılığı üst sınırı n²/2⁶⁵ ≈ 2,46·10⁻⁵ (`results/data_audit/e3_duplicates.json`).
   - **Sınır:** FLOW_ID kontrolü tüm kopyaları kapsamıyor; karma eşitliği tam metin eşitliğinin olasılıksal bir göstergesidir.
4. **Kopya kararı ("ilk görülen kalır"):**
   - Satırlar (dosyanın `AUTHOR_FILES` içindeki sırası, dosyadaki satır konumu) sırasına konur.
   - Aynı karma daha önce görüldüyse satır kopya sayılır.
   - Bellek için 16 karma kovası kullanılır; her kovada `np.lexsort((R, F, H))` uygulanır (l.101–106).

## 2. Satır sırası sonucu etkiliyor mu?
- **Benzersiz satır kümesi:** Sıradan **bağımsız**. Toplam kopya sayısı (5.789.190) ve kalan satır sayısı (24.358.497) sıraya bağlı değil.
- **Hangi kopyanın silindiği:** Sıraya **bağlı**.
  - `AUTHOR_FILES` sırasında 17 Mart dosyaları 18 Mart dosyalarından önce geldiği için 18 Mart'taki kopyalar işaretleniyor.
  - Bu, dosya başına kalan satır sayılarını ve dolayısıyla **örneklemin içeriğini** belirler. Örneklem satırları dosya ve satır konumuna bağlı U ile seçildiği için, farklı bir sıra farklı örneklem satırlarının kalmasına yol açar.
  - Yeniden üretim için `AUTHOR_FILES` sırası ve dosya içi satır sırası korunmalıdır. Bunlar `paths.py` içinde sabit.
- **Kütüphane sürümü:** `hash_pandas_object` varsayılan karma anahtarını kullanır. Farklı bir pandas sürümünde karma değerleri değişirse, kopya kümesi aynı kalır ama karma dosyaları birebir aynı olmaz. Bu, E21'de test edilmedi; mevcut ortam pandas 2.2.3, kayıtla aynı.

## 3. Girdiler ve çıktılar
| Adım | Girdi | Çıktı | Üzerine yazma riski |
|---|---|---|---|
| `e3_row_index` | `data/raw/simargl2022/` (yalnızca okunur) | `data/interim/row_index_v1/<dosya>.hash.npy`, `.fid.npy` (~375 MB); `data/interim/dedup_v1/<dosya>.dup.npy`; `results/data_audit/e3_duplicates.json` | **Var:** `dedup_v1` maskeleri ve `e3_duplicates.json` doğrudan üzerine yazılır. Çıktı dizini seçeneği yok (yollar `paths.py`'de sabit). `row_index_v1` varsa yeniden hesaplanmaz (l.56–57) |
| `e3_diagnostics` | `row_index_v1` (**yok**), `dedup_v1`, %5 örneklem, `e3_duplicates.json` | `…_seed20261018_dedup_v1/*.parquet`, `results/data_audit/e3_diagnostics.json` | **Var:** tekilleştirilmiş örneklem ve tanı JSON'u üzerine yazılır |
| Ham veri | — | — | **Yok:** ham dosyalar yalnızca okunur. `ingest_simargl2022` ham dosya varsa indirmeyi atlar |

## 4. E21'de yapılan salt okuma doğrulamaları
Model eğitimi, karma hesabı veya dosya yazımı yapılmadı. Ayrıntılar `results/E21/logs/` altında.

| Kontrol | Sonuç | Günlük |
|---|---|---|
| Ham dosya SHA-256'ları ile kayıt | 19/19 aynı | `06_inputs.txt` |
| `dup.npy` uzunluğu = kayıtlı satır sayısı | 19/19 | `07_dedup_consistency.txt` |
| `dup.npy` içindeki işaretli satır sayısı = kayıtlı kopya sayısı | 19/19; toplam 5.789.190 | Aynı |
| Tekilleştirilmiş örneklem = %5 örneklem − işaretli satırlar (aynı ROW_IDX dizisi) | 19/19 | Aynı |
| %1 örneklem satır sayısı | 301.472 → 243.743 (E0 ve E1 kayıtlarıyla aynı) | Aynı |
| Örnekleme RNG'sinin belgelenen tohumdan yeniden üretilmesi | 19/19 dosyada seçim ve U birebir | `08_sampling_rng.txt` |

**Değerlendirme:**
- Mevcut tekilleştirme **çıktıları** birbirleriyle ve kayıtlarla tutarlı.
- Karmaların ve kopya kararlarının ham veriden **yeniden hesaplanması doğrulanmadı.** Tekilleştirme **kısmen doğrulandı**: girdiler, çıktı tutarlılığı ve örnekleme doğrulandı; hesaplama adımının kendisi doğrulanmadı.

## 5. Güvenli yeniden çalıştırma önerisi (uygulanmadı)
1. **Kodda değişiklik (yeni bir sürümde):** `e3_row_index` ve `e3_diagnostics` için `--idx-dir`, `--dup-dir`, `--sample-out`, `--audit-out` seçenekleri. Varsayılanlar mevcut yollar olmamalı; ya zorunlu tutulmalı ya da yeni bir dizine yönlendirmeli.
2. **Önerilen çıktı konumu:** `data/interim/E21_repro/row_index_v1/`, `data/interim/E21_repro/dedup_v1/` ve `results/E21_repro/data_audit/`. Ham veri ve mevcut ara veri salt okunur kalır.
3. **Doğrulama:** Yeni `dup.npy` maskelerinin mevcut `data/interim/dedup_v1` maskeleriyle bayt düzeyinde karşılaştırılması; `e3_duplicates.json` sayılarının karşılaştırılması.
4. **Kaynak gereksinimi:** ≈6 dakika, ≈375 MB disk (README). Kaynak koruyucu (`run_guarded.py`) ile çalıştırılmalı.
5. **Onay:** Bu adım tam veri üzerinde hesaplama içerir ve yeni dosya üretir; ayrı onay gerektirir. Model eğitimi içermez.
