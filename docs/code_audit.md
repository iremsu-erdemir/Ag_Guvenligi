# XAI_NIDS Kod Denetimi (RoEduNet-SIMARGL2021 klasörü)

- Depo: https://github.com/ogarreche/XAI_NIDS, commit `2ba38d36663a7b35e46b08930323e65620bf66b3` (2024-11-29), yerel kopya `external/XAI_NIDS/` (yalnızca okundu; **çalıştırılmadı**).
- Lisans: depoda lisans dosyası yok (GitHub API `license: null`). Kod bu projeye kopyalanmadı; yöntem yeniden yazıldı.
- Makale: Arreche vd. 2024, `docs/literature/Arreche2024_XAI-IDS.txt`.
- Otomatik kanıtlar: `results/code_audit/repo_column_audit.json` (`python -m xai_ids_audit.audit_repo_columns`), `results/code_audit/onehot_join_simulation.txt`.

## 1. Betik envanteri (E0 kapsamı: RF, LightGBM, DNN)

| Betik | Özellik listesi | Bölme | Model | Not |
|---|---|---|---|---|
| `RF_final.py` | 12 sütun (`PROTOCOL_MAP` one-hot + 11 TCP/süre alanı); **üç hedef alanı ve PROTOCOL'ü içermez** | `train_size=0.80` (s. 249) | `RandomForestClassifier(max_depth=10, n_estimators=50, min_samples_split=2)` (s. 291) | Makale Şekil 3 ve Şekil 5b bu özellik yapısıyla uyumlu (one-hot sütunlar görünüyor) |
| `RF_all_final.py` | 27 sütun + `PROTOCOL_MAP` one-hot | 0.80 | aynı | 17/27 sütun yanlış adlandırılıyor (§2.1) |
| `light_final.py` | F15 (Sensors 2021 top-15; üç alanı içerir) | 0.70 (s. 223) | `LGBMClassifier()` varsayılan | Eğitim kümesinde 10×8 `RepeatedStratifiedKFold` doğruluk CV'si (s. 279–280); sonucu test metriklerinde kullanılmıyor |
| `light_all_final.py` | 26 sayısal sütun | 0.70 | aynı | Yeniden adlandırma yok |
| `DNN_final.py` | F15 | 0.60 (s. 283) | Dropout(0.1) → Dense(16, relu) → Dense(3, softmax), Adam, 5 epok, batch 1024 | `PROTOCOL_MAP` okunmadan kullanılıyor → `KeyError` (§2.3) |
| `DNN_all_final.py` | 27 + one-hot | 0.60 | aynı | 17/27 yanlış ad (§2.1), etiket eşleme hatası (§2.4) |

Makale metni ile farklar: makale %70/30 bölme (s. 7) ve Ek C'de RF `n_estimators=100`, DNN `dropout=0.01`, `11 epok`, LightGBM için `n_repeats=3` bildiriyor. Kod sırasıyla 50, 0.1, 5 ve 8 kullanıyor. Hangi değerlerin Tablo 6'yı ürettiği belirlenemiyor.

## 2. Hatalar ve tekrarlanabilirlik riskleri

### 2.1 Konumsal sütun yeniden adlandırma (`RF_*`, `DNN_*`)
`pd.read_csv(usecols=req_cols)` sütunları **dosyadaki sırayla** döndürür (pandas 2.2.3'te Simargl2022 dosyasıyla ampirik olarak doğrulandı). Betikler ardından `df.columns = req_cols` (ör. `RF_all_final.py:191`) ile *liste sırasına göre* yeniden adlandırma yapıyor. Dosya sırası ile liste sırası farklı olduğunda adlar kayıyor:
- `RF_final.py`: liste sırası dosya sırasıyla aynı → sayısal sütunlarda kayma **yok**.
- `RF_all_final.py`, `DNN_all_final.py`: **17/27 sütun yanlış adlandırılıyor.** Örnekler: "FIRST_SWITCHED" adı altında `L4_SRC_PORT`, "TOTAL_FLOWS_EXP" altında `L4_DST_PORT`, "TCP_WIN_MSS_IN" altında `FIRST_SWITCHED`, "L4_DST_PORT" altında `TOTAL_FLOWS_EXP` bulunuyor (tam liste JSON'da).
- Sonuç: Bu betiklerden üretilen SHAP grafikleri/özellik sıralamaları yanlış adlar taşıyabilir. Makaledeki hangi şeklin hangi betikten üretildiği belgelenmediği için etkinin hangi şekilleri kapsadığı belirlenemiyor. Şekil 5'teki (d) SVM, (e) KNN, (f) ADA betikleri yeniden adlandırma yapmıyor; bu grafiklerdeki adlar doğru olmalı.

### 2.2 One-hot `join` hizalama hatası (`RF_*`, `DNN_*`)
`df = df.sample(frac=…)` indeksi karıştırır; `encoder_df` ise 0..n-1 indeksiyle oluşturulur ve `df.join(encoder_df)` (ör. `RF_final.py:178`) **indeks etiketine** göre birleştirir. Sentetik simülasyon (`onehot_join_simulation.txt`):
- `frac=1`: one-hot sütunları satırın kendi protokolüyle yalnızca %28 örtüşüyor (≈ şans düzeyi). Fiilen karıştırılmış (permute edilmiş) bir özellik.
- `frac=0.001` (yazarların `RF_example.ipynb` defteri) gibi küçük oranlarda satırların neredeyse tamamında one-hot NaN → `fillna(0)` → sıfır.
- Ek olarak sütun adları `pd.factorize` (görünme sırası) ile, sütun içerikleri ise `OneHotEncoder` (alfabetik sıra) ile belirleniyor; adlar da kategorilerle eşleşmiyor.

### 2.3 `DNN_final.py` yayımlandığı haliyle çalışmaz
`req_cols` `PROTOCOL_MAP` içermiyor, ancak betik `df['PROTOCOL_MAP']` (s. 210) kullanıyor → `KeyError`. Yayımlanmış DNN-F15 sonucunun hangi kod sürümüyle üretildiği bilinmiyor.

### 2.4 DNN etiket eşleme
Model `pd.factorize(labels_train)` sırasıyla eğitiliyor (s. 319), tahminler ise `labels_testL[ynew]` (s. 364) ile **test kümesinin** factorize sırasına göre etikete çevriliyor. Test kümesi oversampling sonrası karıştırıldığı için iki sıra farklı olabilir; bu durumda tahmin etiketleri permüte olur. E0'da tek ve sabit bir etiket kodlaması kullanıldı.

### 2.5 Test kümesine oversampling
Tüm betikler `RandomOverSampler`'ı test kümesine de uyguluyor (ör. `RF_final.py:314`). Rapor edilen metrikler, azınlık sınıfı örneklerinin kopyalandığı dengelenmiş bir test kümesinde hesaplanıyor. Bu durum bağımsız test örneği sayısını değiştirmez, ancak metriklerin ağırlığını değiştirir. E0-R bunu aynen uygular ve ayrıca doğal test dağılımında da ölçer.

### 2.6 Bölmeden önce ölçekleme ve tekilleştirme
`x/|max|` ölçekleme (s. 211) ve `drop_duplicates` (s. 235) bölmeden önce **tüm veride** yapılıyor. Ölçekleme parametreleri test verisini de görüyor (küçük bir bilgi sızıntısı). Makale "min–max" diyor; kod `x/max` kullanıyor (min ≠ 0 olan sütunlarda farklıdır).

### 2.7 Eksik modül ve ortam
`from utils import DataLoader` (ör. `RF_final.py:21`) depoda bulunmayan bir modülü içe aktarıyor ve hiç kullanılmıyor. `RF_example.ipynb` Python 3.6 ortamında çalıştırılmış. Güncel pandas (≥2) `"None"` etiketini NaN olarak okuyor ve betikteki `df.fillna(0)` normal sınıfı `0`'a çevirir (E0'da bu durum yükleyicide açıkça düzeltildi).

### 2.8 Tohumlar
`np.random.seed(0)` dışında bölme, karıştırma, oversampling ve model için açık `random_state` yok. Sonuçlar global NumPy durumuna ve kütüphane sürümlerine bağlı.

## 3. Metrik tanımları (makaleyle karşılaştırma için kritik)
Betikler sınıf bazlı one-vs-rest TP/FP/FN/TN değerlerini **toplayıp** ikili formülleri uyguluyor. Toplamda FP = FN olduğundan:
- Prec = Rec = F1 = **mikro ortalama = standart doğruluk**;
- "Acc" = (TP+TN)/(TP+TN+FP+FN) = 1 − 2(1 − doğruluk)/K (K = 3 sınıf).
Makale Tablo 6'daki LightGBM-F15 satırı (Acc 0.69; Prec = Rec = F1 = 0.55) bu ilişkiyle tutarlı: 1 − 2·0.45/3 = 0.70. Kanıt: `tests/test_metrics.py`. Bu nedenle makaledeki "Acc" ve "F1" değerleri standart accuracy veya macro-F1 ile doğrudan karşılaştırılmamalıdır.

## 4. Veri kümesi sürümü
README'deki Kaggle bağlantısı ve betiklerdeki dosya adları **Simargl2022** sürümüne (Mart 2022 yakalamaları) ait. Makale ise veriyi RoEduNet-SIMARGL2021 olarak adlandırıyor ve Mihailescu vd. 2021'e atıf yapıyor. Ayrıntı ve sayısal kanıt: `docs/data_requirements.md`.
