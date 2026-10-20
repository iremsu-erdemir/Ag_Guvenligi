"""E23: write results/E23/candidate_comparison.csv from recorded values (read-only; values copied from
results/E1/runs.jsonl, results/E5/runs.jsonl, results/E8/random/runs.jsonl and the pipeline code)."""
import csv

rows = [
("C1", "E1 / P1 rastgele bölme", "RF", "ALL26 (26 özellik)", "0", "Tabakalı 70/30; row_ids_test_sha 245e102b7ed57453; n_test 73.123",
 "accuracy 0.9994529764916648; macro_f1 0.9993221148466817; mcc 0.9989951620451271; CM [[15403,1,0],[0,45190,38],[0,1,12490]]",
 "configs/e1.json (config_hash 1f23d5bd5579b962); data/interim/…_dedup_v1 (19 parquet)",
 "e1_pipeline --out ile verilen tek dosya (ekleme modu). Başka yazım yok",
 "Gerekmez: özgün e1_pipeline --models/--feature-sets/--seeds/--out ile tek hücreyle sınırlanabiliyor",
 "Kayıtlı fit 6,77 s; veri yükleme ve diyagnostik dahil toplam birkaç dakikanın altında (TAHMİN)",
 "RF n_jobs=-1 (random_state sabit; deterministik beklenir); kütüphane sürümleri aynı (E21)",
 "CM birebir; metrikler |Δ| ≤ 1e-12; test karması, config karması, data_info birebir",
 "ÖNERİLİYOR: en küçük kapsam, tüm referanslar kayıtlı, kod değişikliği gerekmiyor"),
("C2", "E1 / P1", "LGBM", "ALL26", "0", "Aynı bölme (245e102b7ed57453)",
 "Kayıtlı (results/E1/runs.jsonl)", "Aynı", "Aynı", "Gerekmez", "Kayıtlı fit 3,18 s (TAHMİN: toplam birkaç dakika)",
 "LightGBM n_jobs=-1: çok iş parçacıklı birikimde kayan nokta farkı olasılığı (deterministic=False)",
 "Aynı ölçütler", "İKİNCİ ADIM: C1'den sonra; olası farkların yorumu daha zor"),
("C3", "E1 / P1", "DUMMY", "ALL26", "0", "Aynı bölme",
 "macro_f1 0.2548 (kayıtlı)", "Aynı", "Aynı", "Gerekmez", "Saniyeler (TAHMİN)", "Model davranışını sınamaz (sınıf önseli)",
 "Aynı ölçütler", "Destekleyici kontrol; tek başına yetersiz"),
("C4", "E5 / P2 dosya/dönem dışı (fold 03-19)", "RF", "ALL26_M4", "0", "fold 03-19; test_rows_sha e01d4be744163237; n_train_fit 401.688",
 "macro_f1_present_classes 0.8680823553462673; CM [[13094,0,0],[1,16797,64],[0,2312,2416]]",
 "configs/e5.json (config_hash cc734bc824f9569a); aynı veri",
 "e5_pipeline --out (ekleme modu)", "Uyumsuz: e5_pipeline hücre seçimi (katlama, özellik kümesi, tohum) sunmuyor",
 "Tam çalıştırma 330 koşu; kayıtlı toplam time_s 2.119,5 s ≈ 35 dk + yükleme (TAHMİN)",
 "Tek hücre için kod değişikliği veya küçültülmüş konfigürasyon gerekir; küçültülmüş config farklı config_hash üretir",
 "Aynı ölçütler (P2 metrikleriyle)", "ŞİMDİLİK UYGUN DEĞİL: önce e5_pipeline'a hücre seçimi eklenmeli (yeni sürüm)"),
("C5", "E8 / P1 (port ablasyonu)", "RF", "ALL26_M5_SRC", "0", "E1 ile aynı bölme mantığı; configs/e8.json",
 "Kayıtlı (results/E8/random/runs.jsonl)", "configs/e8.json (config_hash 39362918ea9d6122)", "e1_pipeline --out", "Gerekmez",
 "Birkaç dakika (TAHMİN)", "C1 ile aynı riskler", "Aynı ölçütler", "ÜÇÜNCÜ ADIM: C1 başarılı olursa"),
("C6", "E0 yeniden üretim protokolü", "RF/LGBM/DNN", "F15", "0", "Tabakasız bölme; test oversampling",
 "Kayıtlı (results/E0/runs.jsonl)", "configs/e0.json", "results/E0/runs.jsonl (--out yok)", "Uyumsuz: çıktı yolu seçeneği yok",
 "—", "Test kümesine oversampling; DNN (TensorFlow) deterministik değil", "—", "UYGUN DEĞİL"),
]
cols = ["candidate_id", "experiment", "model", "feature_set", "seed", "split_and_test_identity", "recorded_reference",
        "required_inputs", "current_output_paths", "e22_sandbox_compatibility", "expected_cost", "main_risks",
        "success_criteria", "assessment"]
with open("results/E23/candidate_comparison.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL); w.writerow(cols); w.writerows(rows)
print(len(rows))
