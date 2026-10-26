# E27 — Protokol ve Tek Hücre Seçim Tasarımı

Bu belge çalıştırmadan önce yazıldı (19 Ekim 2026).

## 1. Seçim mekanizması
- **Konum:** `results/E27/sandbox/xai_ids_audit_e27/e5_pipeline_select.py`.
  - Özgün `src/xai_ids_audit/e5_pipeline.py` yalnızca okunarak üretildi (`results/E27/make_e27_selector.py`; her değişikliğin tam bir kez bulunması zorunlu).
  - Özgün dosya değiştirilmedi.
- **Fark:** `results/E27/e5_pipeline_select.diff` (+47 / −3 satır).
  - Çıkarılan üç satır: iki göreli içe aktarma (özgün pakete yönlendirildi) ve koşulsuz dizin oluşturma (prova modunda atlanıyor).
  - Eğitim, ölçekleme, aşırı örnekleme, metrik ve kayıt kodu **aynen** korunuyor.

**Yeni seçenekler.** Hiçbiri verilmezse davranış özgünle aynı.
- `--single-cell --fold F --feature-set FS --seed S`: Tek hücre modu.
  - Tam olarak bir `--models` değeri gerekir.
  - Özellik kümesi ve tohum konfigürasyonda olmalı; DUMMY yalnızca ALL26 ile.
  - Katlama veri yüklendikten sonra eğitimden önce doğrulanır.
  - `--out` dosyası mevcut olmamalı ve dizini yeni ya da boş olmalı.
  - Tam olarak **bir** hücre çalışmazsa betik hata verir.
- `--fold`, `--feature-set` veya `--seed`, `--single-cell` olmadan verilirse hata.
- `--dry-run`: Çalışacak hücreleri listeler; model eğitmez, dosya veya dizin oluşturmaz.

**Sonuçları etkileyebilecek alanlar:**
- Yok. Hücre içindeki tüm adımlar aynı ve rastgele durum hücreye özgü (`random_state=seed`).
- `folds.json` yine tüm katlamalar için yazılıyor (içerik aynı), ama yalnızca yeni çıktı dizinine.

## 2. Seçim testleri (model eğitimi yok)
Ayrıntı: `results/E27/selector_tests/` (yollar maskelendi).

| # | Test | Beklenen | Sonuç |
|---|---|---|---|
| 00 | `--help` | kullanım metni | çıkış 0 |
| 01 | `--fold` var, `--single-cell` yok | hata | hata (çıkış 1) |
| 02 | tohum eksik | hata | hata |
| 03 | iki model | hata | hata |
| 04 | konfigürasyonda olmayan özellik kümesi | hata | hata |
| 05 | konfigürasyonda olmayan tohum | hata | hata |
| 06 | DUMMY + M4 | hata | hata |
| 07 | `--out` mevcut (`results/E5/runs.jsonl`) | hata | hata |
| 08 | dolu dizin (`results/E5/`) | hata | hata |
| 09 | prova, varsayılan (tüm hücreler), yeni çıktı yolu | 330 hücre | **330** (E5 kayıt sayısıyla aynı; varsayılan davranış korunuyor) |
| 10 | prova, tek hücre | 1 hücre | **1**: `('03-19', 'RF', 'ALL26_M4', 0)` |
| 11 | prova, olmayan katlama | hata | hata (veri yüklendikten sonra, eğitimden önce) |
| 12 | prova, varsayılan `--out` (`results/E5/runs.jsonl`) | 0 hücre (hepsi kayıtlı) | **0**; dosya yazılmadı |

Hiçbir test dizin oluşturmadı. E27 başlangıç karmaları (724 dosya) testlerden sonra da OK.

## 3. Seçilen hücre ve gerekçe
**Hücre:** `E5 / fold 03-19 / RF / ALL26_M4 / seed 0`

**Gerekçe** (sonuç görülmeden; performansa göre değil):
1. **Merkezî bulgu:** E26'nın P1-1 maddesi, makalenin merkezî P2 bulgusunun (dört alanın çıkarılması, C18) yeniden üretilmesi. M4 bu bulgunun koşulu.
2. **RF:** E24'te deterministik olarak birebir yeniden üretilmişti. LightGBM'in çok iş parçacıklı riskine ek bir belirsizlik katmamak için RF seçildi.
3. **Katlama 03-19:** Uygun dört katlamadan biri ve SHAP analizlerinin katlaması (E6/E9). Sınıf sayıları en dengeli katlama (en küçük sınıf 4.728).
4. **Tohum 0:** E24/E25 ile tutarlı.

## 4. Beklenen değerler (`results/E5/runs.jsonl`, tek kayıt)
| Alan | Değer |
|---|---|
| config_hash | cc734bc824f9569a |
| test_rows_sha | e01d4be744163237 |
| features | 22 özellik (`ALL26_M4`) |
| n_train_fit (oversampling sonrası) | 401688 |
| confusion_matrix (DoS, None, PortScan) | [[13094, 0, 0], [1, 16797, 64], [0, 2312, 2416]] |
| n_classes_in_test / classes_in_test | 3 / [DoS, None, PortScan] |
| macro_f1_present_classes | 0.8680823553462673 |
| balanced_accuracy_present_classes | 0.8357144954868367 |
| mcc | 0.8892143566782257 |
| accuracy | 0.9314669588282781 |
| DoS: support / n_predicted / precision / recall / F1 | 13094 / 13095 / 0.9999236349751813 / 1.0 / 0.9999618160296307 |
| None | 16862 / 19109 / 0.879009890627453 / 0.9961451785078875 / 0.9339189902977398 |
| PortScan | 4728 / 2480 / 0.9741935483870968 / 0.5109983079526227 / 0.6703662597114317 |
| folds.json (03-19) | n_train 209059; n_test 34684; sınıf sayıları §3 (ön denetim); test_rows_sha aynı |

## 5. Ölçütler (sabitlendi; E23–E25 ile aynı)
- **Birebir eşleşmesi gerekenler:** Karışıklık matrisi, etiketler, sınıf listesi, support, n_predicted, n_train_fit, test_rows_sha, config_hash, özellik listesi, `folds.json` içindeki 03-19 kaydı.
- **Mutlak farkı ≤ 1e-12 olması gerekenler:** macro-F1, balanced accuracy, MCC, accuracy, sınıf bazında precision/recall/F1.
- **Karşılaştırılmayan:** `time_s`.
- **Sonuç sınıfları:**
  - **Yeniden üretildi:** hepsi sağlandı.
  - **Eşleşmedi:** karışıklık matrisi veya bölme farklı, ya da fark > 1e-12.
  - **Çözümlenmedi:** farkın kaynağı bilinmiyor.

Toleranslar değiştirilmeyecek; tohum veya hiperparametre değiştirilmeyecek.

## 6. Çalıştırma
- **Çıktı dizini:** `results/E27/run/` (yok; çalıştırmadan hemen önce boş oluşturulacak). Beklenen çıktılar:
  - `results/E27/run/runs.jsonl`
  - `results/E27/run/folds.json`
  - `results/E27/run/guard.jsonl`
  - stdout/stderr ve zaman damgaları
- **Komut:** Çalışma dizini proje kökü; `PYTHONPATH=src;results/E27/sandbox`.
  ```
  python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 \
    --log results/E27/run/guard.jsonl --tag e27_e5_rf_m4_0319_s0 -- \
    python -B -u -m xai_ids_audit_e27.e5_pipeline_select --config configs/e5.json \
      --single-cell --fold 03-19 --feature-set ALL26_M4 --seed 0 --models RF --out results/E27/run/runs.jsonl
  ```
- **Dizin notu:** `run_guarded` günlük dizinini oluşturmuyor. `results/E27/run/` boş olarak önceden oluşturulur. Tek hücre modu "dizin boş olmalı" koşulunu çalıştırma başında denetler; bu sırada dizinde henüz yalnızca koruyucu günlüğü olabilir mi? **Hayır:** `run_guarded` günlüğe ilk kaydı yalnızca başlangıçta yetersiz disk durumunda yazar, son kaydı ise alt süreç bittikten sonra yazar. Bu yüzden dizin alt süreç başladığında boştur.
