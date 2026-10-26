# Deney Planı (E0–E6)

Durum: **E0 uygulanıyor.** E1–E6 tasarımları taslaktır; E0 raporu onaylanmadan çalıştırılmayacak.
Konfigürasyonlar `configs/`, kod `src/xai_ids_audit/`, ham çıktılar `results/<deney>/`, raporlar `reports/`.

## Ortak protokol
- **Veri:** Kaggle `h2020simargl/simargl2022`, yazarların betiklerinin okuduğu 19 dosya (malware dosyası hariç; tüm betiklerde yorum satırı).
- **Örnekleme:** Her dosya için `SeedSequence([20261018, dosya_indeksi])` ile PCG64 akışından satır başına bir `U`; `U < 0.05` olan satırlar `data/interim/` altında saklanır. Deneyler `U < f` alt örneklemiyle çalışır (E0'da f = 0,01). İç içe yapı sayesinde aynı satırlar farklı f değerlerinde tutarlıdır.
- **Tohumlar:** 0–4 (bölme, oversampling, model).
- **Metrikler:** accuracy, balanced accuracy, macro P/R/F1, weighted F1, çok sınıflı MCC, OvR macro AUC, sınıf bazlı P/R/F1, karışıklık matrisi + makaleyle karşılaştırma için deponun formülleri (`repo_*`, bkz. `docs/code_audit.md` §3).
- **Belirsizlik:** 5 tohum üzerinden ortalama ± std ve t-dağılımlı %95 GA. Eşleştirilmiş karşılaştırmalarda (E4) tohum bazında fark ve eşleştirilmiş GA.
- **Zaman alanları:** `FIRST_SWITCHED`, `LAST_SWITCHED`, `ANALYSIS_TIMESTAMP` doğrulanmadan takvim zamanı olarak kullanılmaz (E3'te doğrulama adımı var).

## E0 — Temel sonucu yeniden üretme (bu aşama)
Amaç: Makale Tablo 6'daki RF / LightGBM / DNN sonuçlarının yazarların kodu ve verisiyle ne ölçüde yeniden üretilebildiğini ölçmek ve E1–E6 için güvenilir bir taban protokol (C) sabitlemek.

| Varyant | Ön işleme / değerlendirme | Hiperparametre |
|---|---|---|
| R | Kodun sırası: fillna(0) → tüm veride x/|max| → tekilleştirme → tabakasız bölme (kodun oranı) → eğitim **ve test** kümesine `RandomOverSampler('minority')` döngüsü | Kod (RF 50 ağaç/0,80; LGBM varsayılan/0,70; DNN dropout 0,1, gizli n+1, 5 epok/0,60) |
| R_paperHP | R ile aynı, %70/30 | Makale Ek C (RF 100 ağaç; DNN dropout 0,01, gizli 16, 11 epok) |
| C | Ham veride tekilleştirme → tabakalı %70/30 → yalnızca eğitimde MinMax fit → yalnızca eğitimde oversampling → doğal test | Kod |

Özellik kümeleri: `F15` (makalenin top-15'i, üç alanı içerir), `ALL26` (tüm sayısal özellikler), `F12_RF` (yayımlanmış `RF_final.py` listesi; yalnızca betiğin yeniden üretimi olarak raporlanır, ablasyon olarak yorumlanmaz). F12_RF, RF'e ek olarak LightGBM ile de koşuldu, çünkü makale Şekil 5c bu yapıyı gösteriyor ve LightGBM-top-15 uyuşmazlığına dair bir hipotezi sınıyor.

Başarı ölçütü (önceden tanımlı): R varyantında makaleyle aynı metrik tanımlarıyla RF/DNN için ≥ 0,99 ve LightGBM-F15 için makaledeki düşük değer (≈0,55 mikro doğruluk) yeniden üretilebiliyor mu? Üretilemiyorsa fark ve olası nedenleri raporlanır; eşleşme varsayılmaz.

## E1–E6 taslakları (E0 sonrası güncellenecek)
- **E1** Tek özellikli modeller: {TOTAL_FLOWS_EXP}, {FIRST_SWITCHED}, {LAST_SWITCHED}; ayrıca kontrol olarak {FLOW_ID} ve rastgele gürültü özelliği. Protokol C, RF + LGBM (+ DNN), 5 tohum.
- **E2** Üç alan birlikte; E1 ile aynı koşullar; sınıf bazlı metrikler.
- **E3** Veri tanısı: (a) alan semantiği — `TOTAL_FLOWS_EXP` = `FLOW_ID` özdeşliği, `FIRST/LAST_SWITCHED` değer aralığı ile dosya adındaki tarih ve `ANALYSIS_TIMESTAMP` tutarlılığı (takvim zamanı olup olmadığına karar vermek için); (b) sınıf koşullu dağılımlar; (c) dosya (yakalama oturumu) kimliği ile ilişki — **her dosya tek sınıf içerdiğinden**, dosyaya özgü değer aralıkları sınıfı dolaylı olarak kodlayabilir; (d) tam özellikli modelde global/sınıf bazlı SHAP (TreeExplainer).
- **E4** Kontrollü ablasyon: F15 vs F15 − {3 alan}; ALL26 vs ALL26 − {3 alan} ve ALL26 − {3 alan, FLOW_ID}; aynı bölme ve tohumlar; eşleştirilmiş farklar ve GA.
- **E5** Bölme duyarlılığı: (i) stratified random (referans); (ii) **yakalama günü bazlı group hold-out** — her sınıf 15–20 Mart günlerinin her birinde ayrı dosyalara sahip (normal 18 Mart'ta iki dosya), bu yüzden gün bazlı grup bölme tüm sınıfları hem eğitimde hem testte tutar; (iii) ileri-zaman testi yalnızca E3(a) zaman semantiğini doğrularsa. Not: çok küçük dosyalar (ör. `portscanning-03-17`, 198 satır; `-03-18`) grup dengesini bozabilir — grup tasarımı E3 sonrasında kesinleşecek.
- **E6** Açıklama değişimi: tam ve azaltılmış modellerde SHAP sıralamaları; tohumlar/bölmeler arası Kendall τ / top-k kesişimi ile kararlılık; LIME isteğe bağlı (maliyet).
