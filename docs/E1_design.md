# E1 Deney Tasarımı — Tek Özellikli, Üç Özellikli ve Referans Modeller

Durum: **tasarım + kod hazır, ÇALIŞTIRILMADI** (E3 veri tanısı sonrası onay bekleniyor).
Kod: `src/xai_ids_audit/e1_pipeline.py` · Konfigürasyon: `configs/e1.json` · Sızıntı testleri: `tests/test_protocol_leakage.py`.

## Amaç (RQ1)
Aynı veri, aynı bölme ve aynı model ayarları altında, `TOTAL_FLOWS_EXP`, `FIRST_SWITCHED` ve `LAST_SWITCHED` alanlarının tek tek ve birlikte ne kadar sınıflandırma başarımı sağladığını ölçmek. Bu başarımı referans modeller ve kontrol özellikleriyle karşılaştırmak.

## Veri
- `data/interim/simargl2022_sample_u0.05_seed20261018_dedup_v1`, `SAMPLE_U < 0,01` → **243.743 satır** (DoS 51.347 / None 150.758 / PortScan 41.638).
- Bu küme, E0 örnekleminden kayıt düzeyindeki birebir tekrarların çıkarılmış halidir; aynı `U` değerleri kullanılır, yeni örneklem çekilmez. E0'a göre fark: 57.729 satır eksik, PortScan oranı %13,8 → %17,1 (bkz. `reports/E3_data_diagnostics.md` §3).

## Protokol C-rec
1. Kayıt düzeyinde tekilleştirme bir kez yapılmıştır (veri hazırlığında; etiketten bağımsız).
2. Her tohum için **tek** bir tabakalı %70/30 bölme; bu bölme tüm özellik kümeleri ve modeller için aynıdır.
3. MinMaxScaler yalnızca eğitimde fit edilir.
4. `RandomOverSampler('not majority')` yalnızca eğitime uygulanır; test kümesi doğal dağılımda kalır.
5. Her koşuda otomatik `assert`: eğitim-test kesişimi yok; ölçekleyici min/max = eğitim min/max; test etiket dağılımı değişmemiş.
6. Özellik alt kümesinde tekilleştirme **yapılmaz**. Tanı olarak, test satırlarının özellik vektörünün eğitimde birebir bulunma oranı (`test_feature_vectors_seen_in_train`) raporlanır.

## Koşullar
| Kod | Özellikler | Rol |
|---|---|---|
| TFE | TOTAL_FLOWS_EXP | hedef (tek) |
| FS | FIRST_SWITCHED | hedef (tek) |
| LS | LAST_SWITCHED | hedef (tek) |
| THREE | üç alan birlikte | hedef (ortak) — plandaki E2 ile aynı koşul, burada E1 ile birlikte raporlanır |
| F15 | makalenin top-15'i | referans (makale) |
| ALL26 | tüm sayısal özellikler | referans (tüm özellikler) |
| CTRL_FLOW_ID | FLOW_ID | kontrol: TFE ile birebir aynı değerler → sonuçlar TFE ile aynı olmalı (kod doğrulaması) |
| CTRL_DURATION | FLOW_DURATION_MILLISECONDS | kontrol: K-best'te 1. sıradaki gerçek trafik özelliği |
| CTRL_NOISE | satır başına sabit rastgele sayı | kontrol: bilgi taşımayan özellik → şans düzeyi |
| (DUMMY) | — | sınıf öncelikli tahminci (`DummyClassifier(prior)`), alt sınır |

Modeller: RF (E0 kod ayarları: 50 ağaç, derinlik 10) ve LightGBM (varsayılan). DNN bu aşamada çıkarıldı: tek özellikli girdilerde ağaç modelleri yeterli ve E0'daki DNN varyansı ek açıklama gerektiriyor. İsteğe bağlı olarak F15/ALL26 için eklenebilir.
Tohumlar: 0–4 → 10 koşul × 2 model × 5 tohum = **100 eğitim** (+ DUMMY). Tahmini süre ~15–20 dk; tepe bellek ~1 GB (ölçüldü).

## Metrikler
Doğal test kümesinde: macro-F1, çok sınıflı MCC, balanced accuracy, sınıf bazlı precision/recall/F1, accuracy, OvR macro AUC, karışıklık matrisi. 5 tohum üzerinden ortalama ± t-dağılımlı %95 GA. Eşleştirilmiş karşılaştırmalar (ör. THREE − CTRL_DURATION, F15 − THREE) aynı bölmede tohum bazında farklar ve %95 GA ile raporlanır.

## Yorumlama kuralları (sonuçlardan önce sabitlendi)
- Tek özellikte yüksek başarım = güçlü tahmin sinyali. **Kısayol kanıtı değildir.**
- E3 bulgusu nedeniyle (sabit günlük saldırı pencereleri, sayaç/zaman monotonluğu) yüksek başarım, veri toplama takvimiyle **uyumlu** olarak tartışılabilir. Bu açıklama ancak E5'te dosya/gün dışı testte başarım düşerse desteklenmiş sayılır.
- `TOTAL_FLOWS_EXP` için: CTRL_FLOW_ID ile özdeş sonuç beklenir. Fark çıkarsa uygulama hatası olarak incelenir. Etkisi zararlı varsayılmaz. Kimlik benzeri davranış ancak `test_feature_vectors_seen_in_train` ve E5 sonuçlarıyla birlikte değerlendirilir.
- Düşük tek-özellik başarımı da raporlanır ve aynı ölçüde anlamlıdır.

Çalıştırma (onaydan sonra): `cd src && python -m xai_ids_audit.e1_pipeline --models RF LGBM DUMMY`

## Çıktılar
`results/E1/runs.jsonl` (koşu başına tüm metrikler) → özet tablolar (E0'daki `e0_summarize` yapısında) → `reports/E1_report.md`.
