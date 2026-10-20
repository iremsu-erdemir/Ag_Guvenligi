# E29 — Ön Denetim: Tohum Bazında SHAP Sıra Benzerliği

Tarih: 19 Ekim 2026.
- Bu belge benzerlik hesabından **önce** yazıldı.
- Model eğitilmedi, SHAP hesaplanmadı, önceki deneyler yeniden çalıştırılmadı.
- Okunan tek veri, mevcut `.npz` dosyalarındaki `shap`, `rows` ve `features` anahtarları (`allow_pickle=False`). `y` ve `pred` nesne dizileri hiç açılmadı.

## 1. İncelenen kayıtlar (varlığı doğrulandı)
| Kaynak | İçerik |
|---|---|
| `results/E6/shap_runs.jsonl` | 24 kayıt: {random, fold 03-19} × {RF, LGBM} × {ALL26, ALL26_M4} × tohum {0, 1, 2}. Hepsinde `model_verified_against_stored_confusion_matrix = true` |
| `results/E6/shap_*.npz` | 24 dosya. `shap` boyutu (n, f, 3), float32 |
| `results/E9/shap_runs.jsonl` | 11 kayıt: {random, fold 03-19} × {RF, LGBM} × ALL26_M5_SRC × tohum {0, 1, 2}, **fold/LGBM/tohum 1 hariç**. Hepsinde `model_verified_against_stored_E8_confusion_matrix = true` |
| `results/E9/shap_*.npz` | 11 dosya |
| `results/E9/run_status.csv` | 12 planlı koşudan fold/LGBM/s1 "failed in main run (shap ExplainerError: additivity check) … excluded by protocol" |
| `results/E9/diagnostic_only/` | fold/LGBM/s1 tanı amaçlı yeniden hesap. **Protokol gereği dışlanmış; E29'da kullanılmayacak** |
| `results/E9/shap_runs_9of12_before_recovery.jsonl`, `per_run_importance_partial9_incomplete.csv`, `row_identity_check_partial9_incomplete.json` | Kurtarma öncesi ara kayıtlar; yerlerini nihai dosyalar aldı. **Kullanılmayacak** |
| `results/E6/shap_timing_test.jsonl` | Süre testi; analiz kaydı değil. **Kullanılmayacak** |
| Mevcut özetler | `results/E6/stability.csv`, `rank_similarity.csv`; `results/E9/stability.csv`, `rank_similarity.csv`; `results/E18/shap_*.csv`; `results/E19/shap_seed_scope_check.csv` |
| Kod | `src/xai_ids_audit/shap_e3e6_summarize.py` (`importances`, `sim`); `src/xai_ids_audit/e9_summarize.py` |
| Taslak | `reports/E20_manuscript_revision.md`; ilgili raporlar `reports/E20_shap_scope_audit.md`, `reports/E19_shap_claim_evidence_matrix.md`, `reports/E26_*` |

Envanter tabloları: `results/E29/preflight_inventory.csv` ve `results/E29/preflight_row_relations.csv`. Üreten betik `results/E29/inventory_e29.py`, salt okunur.

**Kayıtların ortak özellikleri:**
- **Açıklayıcı:** TreeExplainer (interventional); arka plan 200 satır.
- **Çıktı birimleri:** RF olasılık; LGBM ham log-odds. Büyüklükler modeller arasında karşılaştırılmayacak.
- **Açıklanan satırlar:**
  - **fold 03-19:** Her tohumda aynı 900 satır (koşul içindeki tüm çiftlerde satır kümesi birebir aynı).
  - **random, tohum 0:** 900 satır.
  - **random, tohum 1 ve 2:** 267 ve 272 satır; ikisi de tohum 0'ın satırlarının alt kümesi.
  - **random, tohum 1 ile 2:** Yalnızca 72 ortak satır.
  - **Sonuç:** Random protokolde tohum farkı; bölme, eğitim kümesi ve açıklanan satır farkıyla iç içe.
- **Özellik listeleri:** Koşul içindeki her çiftte aynı. M4 ile M5_SRC arasında 21 ortak özellik, ALL26 ile M4 arasında 22.
- **Eşit değerler (bağlar):** Bütün 35 kayıtta `MIN_IP_PKT_LEN`, `MAX_IP_PKT_LEN`, `TOTAL_PKTS_EXP` ve `TOTAL_BYTES_EXP` önemi tam olarak 0.
  - Bazı LGBM kayıtlarında `FLOW_ID` da 0 (4 kayıt); 2 kayıtta ek olarak `DST_TOS` 0.
  - Sıfır dışında eşit önem değeri yok.

## 2. Önceki yöntem (kodla doğrulandı)
- **Önem:** `global[f] = mean_{satır, sınıf} |phi|`.
- **Pay:** `share[f] = global[f] / Σ_f global[f]`.
- **Benzerlik** (`sim`):
  - Ortak özellikler üzerinde Spearman ρ (`scipy.stats.spearmanr`, bağlara ortalama sıra).
  - Kendall τ_b (`scipy.stats.kendalltau`, varsayılan `variant='b'`; bağlar τ_b formülüyle düzeltilir).
  - Top-5 örtüşmesi (`nlargest(5)`; 5. sırada bağ olursa ilk görülen alınır).
- **Tohum kararlılığı:** Koşul içinde her tohum çifti ayrı hesaplanıp ortalama ve en düşük değer verilmiş (`stability.csv`). Koşullar arası karşılaştırmalar tohum ortalamalı önemlerle yapılmış.

## 3. Sabitlenen kurallar (hesaplamadan önce)

### 3.1 Birincil analiz: koşul içi tohum çiftleri
- **Koşul tanımı:** Aynı aşama (E6/E9), protokol (random / fold 03-19), model ve özellik kümesi.
- **Çiftler:** Mevcut tohumların her çifti.
- **Birincil metrik:** Kendall τ_b. E6/E9 ile **aynı**: `scipy.stats.kendalltau` varsayılanı, bütün ortak özellikler (sıfır önemliler dahil), bağlar τ_b ile.
- **Eşlik eden metrikler:** Spearman ρ ve top-5 örtüşmesi (aynı tanımlar). 5. ile 6. değer eşitse top-5 için bağ bayrağı.
- **Doğrulama:** Çift bazındaki değerlerden yeniden elde edilen ortalama, en düşük değer ve top-5 en düşük değeri, `results/E6/stability.csv` ve `results/E9/stability.csv` ile karşılaştırılacak (mutlak fark ≤ 1e-12; top-5 birebir). Eşleşmezse durum raporlanacak, tolerans değiştirilmeyecek.

### 3.2 Duyarlılık analizleri (önceden kaydedildi; birincil sonucun yerine geçmez)
- **S1 — sıfır olmayan özellikler:** Her iki tohumda da önemi 0 olan özellikler çıkarılarak τ_b.
  - **Gerekçe:** Her kayıtta sıfır olan dört özellik her sıfır olmayan özellikle uyumlu çift oluşturur; bu, τ_b'yi yapay olarak yükseltebilir.
  - Eksik özellik sıfır varsayılmaz. Burada sıfır, kayıtlı ölçülmüş değerdir.
- **S2 — ortak satırlar (yalnızca random):** Çiftin iki tohumunda da açıklanan ortak satırlarla (267 / 272 / 72 satır) önemler yeniden toplanıp τ_b hesaplanır.
  - Mevcut SHAP değerlerinin yeniden toplanmasıdır, yeni SHAP hesabı değil.
  - **Gerekçe:** Random protokolde satır kümesi farkını tohum farkından ayırmak.
- **S3 — aynı tohum, farklı koşul:** Tohum ortalamalı E6/E9 karşılaştırmalarının tohum bazında karşılığı (E26 P1-3, E20 S-a). Her tohum için ayrı hesaplanır, birincil yöntemle aynı τ_b ile:
  - P1 ile P2 (random ile fold 03-19);
  - RF ile LGBM;
  - ALL26 ile M4 (22 ortak özellik);
  - M4 (E6) ile M5_SRC (E9) (21 ortak özellik).
  - Satır kümeleri: Random ile fold karşılaştırmasında satırlar farklı (E6/E9'da da öyle). M4 ile M5_SRC'de aynı tohumda satırlar aynı (`results/E9/row_identity_check.json`).
  - Çıktı: ayrı dosya `results/E29/seedmatched_cross_condition.csv`.

### 3.3 Katkı payı ve büyüklük (sıra benzerliğinden ayrı)
- **Tohum başına pay vektörü:** `share_s`.
- **Çift bazında ölçüler:**
  - toplam varyasyon uzaklığı `TVD = ½ Σ_f |share_a − share_b|` (0 = aynı, 1 = tamamen ayrık);
  - en büyük mutlak pay farkı ve ait olduğu özellik;
  - en yüksek paylı özelliklerin aynı olup olmadığı.
- **Mutlak büyüklük:** `Σ_f global[f]` tohum başına ve çiftteki büyük/küçük oranı. Yalnızca aynı model içinde yorumlanır.
- τ_b ölçek değişmez; paylar üzerinde hesaplanan τ_b, önemler üzerindekiyle aynıdır. Bu yüzden pay kararlılığı ayrı ölçülerle raporlanır.
- **Eşik:** Pay ve sıra benzerliği için "kararlı" eşiği tanımlanmayacak. Değerler raporlanacak; sınıflandırma §3.5'teki iddia kurallarına göre yapılacak.

### 3.4 Dahil etme ve dışlama
| Koşul | Karar | Gerekçe |
|---|---|---|
| E9 fold/LGBM/M5_SRC/tohum 1 | **Dışlandı** | Ana koşu başarısız (additivity); tanı değerleri protokol gereği dışlanmış. Etkilenen çiftler: (0,1), (1,2). Yalnızca (0,2) hesaplanır |
| E9 `diagnostic_only` | Dışlandı | Aynı |
| E9 kurtarma öncesi ara dosyalar | Dışlandı | Yerini nihai kayıtlar aldı |
| Tohum 3 ve 4 | Kayıt yok | SHAP yalnızca tohum 0–2 için planlanmış |
| E9 M5_DST, diğer katlamalar, M3/M6 | Kayıt yok | SHAP hesaplanmamış |
| Tek tohumlu koşul | Yok | Tohum kararlılığı sonucu çıkarılmayacak |

Her dışlama `results/E29/excluded_or_incomplete_conditions.csv` dosyasında gerekçesiyle listelenecek.

### 3.5 E20 iddialarının sınıflandırma kuralları
- **Destekleniyor:** Yeniden hesaplanan değerler iddiadaki değer veya aralıkla, iddianın yazdığı yuvarlama ve kapsamda örtüşüyor; tohum bazındaki analiz iddiayı daraltan bir bulgu getirmiyor.
- **Kısmen destekleniyor:** Sayılar örtüşüyor, ama tohum bazındaki veya duyarlılık analizi, cümlede yazmayan önemli bir kapsam kısıtı gösteriyor. Ya da iddianın bir kısmı destekleniyor, bir kısmı sınanamıyor.
- **Doğrulanamıyor:** Gerekli kayıt yok veya iddia mevcut kayıtlarla sınanamıyor.
- **Mevcut kanıtla çelişiyor:** Yeniden hesaplanan değer, iddiadaki aralığın dışında kalıyor veya iddianın yönü ters.

**İncelenecek E20 iddiaları:**
- Özet l.28 ve Türkçe özet l.465;
- §5.2 l.208 (yöntem);
- §8 l.330, l.332, l.336–339, l.344;
- §9 RQ4 l.366;
- §10 l.376.

Grup payları (G4 0,132–0,154; port 0,16–0,27) sıra/tohum kararlılığı iddiası değil; kapsam dışı.

## 4. Engel
Yok. Hedef yollar (`results/E29/` içinde envanter dışında dosya yok, `reports/E29_*`) boş.

## 5. Bütünlük (başlangıç)
- `results/E29_integrity/pre_hashes.sha256`: **792** dosya (proje + kapsam dışı).
- `results/E29_integrity/draft_hashes_start.txt`: E15, E19 ve E20 karmaları beklenenlerle aynı.
- `results/E29_integrity/shap_sources_start.sha256`: 57 E6/E9 dosyası.
- Envanter betiği ve iki CSV, başlangıç listesinden sonra oluşturuldu. Yalnızca `results/E29/` altında.
