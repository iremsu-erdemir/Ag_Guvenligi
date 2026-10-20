# E28 — Protokol ve Tek Hücre Seçim Tasarımı

Bu belge çalıştırmadan önce yazıldı (19 Ekim 2026).

## 1. Kod
- **Mekanizma:** E27 seçim mekanizması aynen kullanılıyor (`results/E27/sandbox/xai_ids_audit_e27/e5_pipeline_select.py`). Ayrıntılar E27 protokolü §1'de.
  - Seçenek verilmezse davranış özgünle aynı. E8 konfigürasyonuyla varsayılan prova 120 hücre listeliyor.
  - Geçersiz seçim hata veriyor.
  - Eski sonuç dizinine yazım engelleniyor (ön denetim §4, test 06–07).
- **Özgün kod:** E8 kodu ve `src/` değiştirilmedi.

## 2. Seçilen hücre
**Hücre:** `E8 / fold 03-19 / LGBM / ALL26_M5_SRC / seed 0`

**Gerekçe:** Sonuç görülmeden ve performansa göre seçilmedi.
1. **Araştırma sorusu:**
   - Makaledeki kaynak port bulgusu (C20) LightGBM'e özgü. Dosya/dönem dışı değerlendirmede `L4_SRC_PORT`'un M4'ten çıkarılması LightGBM'de macro-F1'i (dört katlama ortalaması 0,498 → 0,908) ve PortScan duyarlılığını (yaklaşık 0,003 → 1,0) belirgin biçimde değiştiriyor (E20 taslağı).
   - RF'de etki küçük. RF hücresi bu iddiayı sınamaz.
2. **Kayıt yeterliliği:**
   - Hücre `results/E8/fold/runs.jsonl` içinde tek ve benzersiz.
   - Katlama, E27 ve SHAP analizleriyle aynı (03-19, test_rows_sha `e01d4be744163237`).
3. **Belirlenim:** LightGBM'in çok iş parçacıklı eğitiminin bu ortamda birebir tekrarlandığı E25'te görüldü (E1 ALL26 s0). Bu, RF'ye göre ek riskin sınırlı olduğunu gösteriyor; ama garanti değil.
4. **Tohum 0:** E24, E25 ve E27 ile tutarlı.

**Bilinen sınır:** Eşli M4 referansı (`results/E5/runs.jsonl`, LGBM/M4/03-19/s0) bu aşamada yeniden üretilmiyor. Bu yüzden tek hücre etkinin büyüklüğünü değil, yalnızca M5_SRC kaydının yeniden üretilebilirliğini sınar.

## 3. Kayıtlardan bağlam (karşılaştırmaya girmiyor)
Kayıtlı E5 LGBM/ALL26_M4/03-19/s0:
- karışıklık matrisi [[13051,36,7],[0,16856,6],[0,4725,3]];
- macro-F1 0.6252447752266467.

## 4. Beklenen değerler (`results/E8/fold/runs.jsonl`, tek kayıt)
| Alan | Değer |
|---|---|
| config_hash | 9acae3aad181c20e |
| test_rows_sha | e01d4be744163237 |
| features | 21 özellik (`ALL26_M5_SRC` = M4 eksi `L4_SRC_PORT`; `L4_DST_PORT` dahil) |
| n_train_fit (aşırı örnekleme sonrası) | 401688 |
| confusion_matrix (DoS, None, PortScan) | [[13094, 0, 0], [0, 16726, 136], [0, 3, 4725]] |
| n_classes_in_test / classes_in_test | 3 / [Denial of Service, None, Port Scanning] |
| macro_f1_present_classes | 0.9937887368104145 |
| balanced_accuracy_present_classes | 0.9971000031910275 |
| mcc | 0.9933901890908149 |
| accuracy | 0.995992388421174 |
| DoS: support / n_predicted / precision / recall / F1 | 13094 / 13094 / 1.0 / 1.0 / 1.0 |
| None | 16862 / 16729 / 0.9998206706916134 / 0.9919345273395801 / 0.9958619868417136 |
| PortScan | 4728 / 4861 / 0.9720222176506892 / 0.9993654822335025 / 0.9855042235895297 |
| folds.json (03-19) | n_train 209059; n_test 34684; test sınıf sayıları 13094 / 16862 / 4728; test_rows_sha aynı |
| folds.json (6 katlama) | `results/E8/fold/folds.json` ile birebir |

## 5. Ölçütler (sabitlendi; E23–E27 ile aynı)
- **Birebir eşleşmesi gerekenler:** karışıklık matrisi, etiketler, sınıf listesi, support, n_predicted, n_train_fit, test_rows_sha, config_hash, özellik listesi, `folds.json`.
- **Mutlak farkı ≤ 1e-12 olması gerekenler:** macro-F1, balanced accuracy, MCC, accuracy, sınıf bazında precision/recall/F1.
- **Karşılaştırılmayan:** `time_s`.
- **Sonuç sınıfları:**
  - **Yeniden üretildi:** tüm ölçütler sağlandı.
  - **Eşleşmedi:** karışıklık matrisi veya bölme farklı, ya da bir metrik farkı > 1e-12.
  - **Çözümlenmedi:** farkın kaynağı belirlenemedi.

Toleranslar, tohum, metrik ve hiperparametreler sonradan değiştirilmeyecek. Eşleşmezse yeniden deneme yapılmayacak; durum raporlanacak.

## 6. Çalıştırma
- **Çıktı dizini:** `results/E28/run/`. Çalıştırmadan hemen önce boş olarak oluşturulacak; `run_guarded` günlük dizinini oluşturmuyor.
- **Komut:** Çalışma dizini proje kökü; `PYTHONPATH=src;results/E27/sandbox`; `PYTHONDONTWRITEBYTECODE=1`.
  ```
  python -B -m xai_ids_audit.run_guarded --min-free-gb 1.0 --max-drop-gb 0.5 --max-pagefile-growth-mb 512 \
    --log results/E28/run/guard.jsonl --tag e28_e8_lgbm_m5src_0319_s0 -- \
    python -B -u -m xai_ids_audit_e27.e5_pipeline_select --config configs/e8.json \
      --single-cell --fold 03-19 --feature-set ALL26_M5_SRC --seed 0 --models LGBM --out results/E28/run/runs.jsonl
  ```
- **Karşılaştırma:** `results/E28/compare_e28.py` → `results/E28/comparison.csv`.
- **Bütünlük:**
  - `results/E28_integrity/post_hashes.sha256` ve `hash_comparison.csv`;
  - önceki listelerin yeniden denetimi (E11–E27).
