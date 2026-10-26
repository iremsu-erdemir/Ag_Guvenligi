# E0 Raporu — XAI-IDS RoEduNet-SIMARGL2021 Temel Sonuçlarının Yeniden Üretimi

Tarih: 18 Ekim 2026 · Kapsam: RF, LightGBM, DNN · Durum: **tamamlandı; E1–E6 başlatılmadı**

Ham çıktılar: `results/E0/runs.jsonl` (100 model eğitimi, koşu başına tüm metrikler, karışıklık matrisleri, veri boyutları, süreler), `results/E0/summary_table.md` ve `summary_long.csv` (otomatik özet). Konfigürasyon: `configs/e0.json`. Kod: `src/xai_ids_audit/e0_pipeline.py`.

---

## 1. Özet
1. **Makaledeki RF ve DNN sonuçları (0,99) yeniden üretildi.** Bu sonuç makalenin metrik tanımları ve kodun değerlendirme düzeni (test kümesine oversampling) kullanıldığında geçerli. Standart metriklerle ve doğal test dağılımında RF yine ≥ 0,996, DNN ise 0,973–0,984 doğruluk veriyor.
2. **Makaledeki LightGBM-top-15 sonucu (Acc 0,69 / F1 0,55 / MCC 0,32 / AUC 0,51) yeniden üretilemedi.** Depodaki `light_final.py` yapısıyla (F15) LightGBM 0,999 micro-doğruluk veriyor. Şekil 5c'deki özellik yapısına (F12_RF) geçildiğinde R varyantında sonuç 0,85 ± 0,11'e düşüyor ve kararsızlaşıyor, ancak 0,55'e inmiyor. Neden belirlenemedi.
3. Yeniden üretimi doğrudan etkileyen **veri ve kod bulguları** var: kullanılan veri Simargl2022 sürümü; makaledeki kayıt sayısı bir dosyanın çift sayımıyla birebir tutarlı; 17 Mart dosyalarının tamamı 18 Mart dosyalarında tekrar ediyor; `TOTAL_FLOWS_EXP` tüm satırlarda `FLOW_ID` ile özdeş; `*_all_final.py` betiklerinde 27 sütunun 17'si yanlış adlandırılıyor; DNN-F15 betiği yayımlandığı haliyle çalışmıyor.
4. E1–E6 için taban olarak **C protokolü** öneriliyor (sızıntısız ön işleme sırası, doğal test, standart metrikler). C'de F15 ile RF 0,9962, LightGBM 0,9990, DNN 0,9729 doğruluk veriyor.

## 2. Kullanılan veri
| | Değer |
|---|---|
| Kaynak | Kaggle `h2020simargl/simargl2022` (CC BY 4.0). Yazarların README bağlantısı bu sayfaya çözülüyor |
| Dosyalar | Yazarların betiklerinin okuduğu 19 CSV (malware dosyası tüm betiklerde yorum satırı). Zip SHA-256'ları `results/data_audit/file_stats_seed20261018.json` içinde |
| Tam veri | 30.147.687 satır: None (normal) 19.552.134 · DoS 6.425.161 · PortScan 4.170.392 (tamamı akışla sayıldı) |
| Örneklem | Dosya bazında satır başına Bernoulli, `U ~ PCG64(SeedSequence([20261018, dosya_idx]))`, **U < 0,01** |
| E0 verisi | **301.472 satır**: None 195.731 · DoS 64.102 · PortScan 41.639 |
| Etiket ayrıştırma | Ham metindeki `None` etiketi pandas 2.2.3'te NaN okunuyor → yükleyicide `"None"` olarak geri yüklendi (NaN yalnızca `ALERT`'te ve yalnızca normal dosyalarda; doğrulandı) |

Örneklemenin gerekçesi: makinede ~1 GB boş RAM ve ~1 GB boş disk vardı. 30 M satırla eğitim (yalnızca F15 için ≈3,6 GB, oversampling ile daha fazla) yapılamaz. Yazarların kendi defteri (`RF_example.ipynb`) %0,1 örneklem kullanıyor; makale ise HPC üzerinde tam veri bildiriyor.

**Örneklemin bilinen bir yanlılığı:** 17 Mart akışları 18 Mart dosyalarında da bulunduğundan, dosya bazlı örneklemede bu akışlar ~2 kat ağırlıkla temsil ediliyor (bkz. `docs/data_requirements.md` §3). Aynı akışın iki kopyasının birden örneklemde olma olasılığı ≈10⁻⁴ ve her iki varyant tekilleştirme yaptığı için eğitim-test arası birebir kopya etkisi ihmal edilebilir.

## 3. Ön işleme varyantları
| Adım | R (depo-sadık) | R_paperHP | C (temiz) |
|---|---|---|---|
| Eksik değer | fillna(0) | = R | yok (sayısal NaN yok) |
| Ölçekleme | x / \|max\|, **tüm veride, bölmeden önce** | = R | MinMax, **yalnızca eğitimde fit** |
| Tekilleştirme | ölçeklenmiş özellikler + etiket, bölmeden önce | = R | ham özellikler + etiket, bölmeden önce |
| Bölme | tabakasız; RF 0,80 / LGBM 0,70 / DNN 0,60 (kod) | tabakasız 0,70 | **tabakalı** 0,70 |
| Oversampling | `RandomOverSampler('minority')` döngüsü, eğitim **ve test** | = R | `RandomOverSampler('not majority')`, yalnızca eğitim |
| Değerlendirme | oversample edilmiş test (makale) + doğal test (ek) | = R | doğal test |
| Tohum | 0–4 (bölme, karıştırma, oversampling, model) | = | = |

## 4. Model ayarları
| Model | Kod (R, C) | Makale Ek C (R_paperHP) |
|---|---|---|
| RF | `n_estimators=50, max_depth=10, min_samples_split=2` | `n_estimators=100`, diğerleri aynı |
| LightGBM | `LGBMClassifier()` varsayılan (lightgbm 4.6.0) | aynı (R ile özdeş olduğu için ayrıca koşulmadı) |
| DNN (Keras 3 / TF 2.20) | Input → Dropout(0,1) → Dense(n+1, ReLU) → Dense(3, softmax); Adam; sparse CE; 5 epok; batch 1024 | Dropout 0,01; gizli 16; 11 epok |

Özellik kümeleri: **F15** = makalenin top-15'i (`light_final.py`/`DNN_final.py`; Sensors 2021 SelectKBest sıralamasıyla aynı; üç hedef alanı içerir) · **ALL26** = `light_all_final.py`'nin 26 sayısal sütunu · **F12_RF** = yayımlanmış `RF_final.py` listesi (11 sayısal + doğru kodlanmış `PROTOCOL_MAP` one-hot).

## 5. Metrikler
Makale ile karşılaştırma için deponun formülleri (`repo_*`) yeniden yazıldı (`src/xai_ids_audit/metrics.py`, doğrulama: `tests/test_metrics.py`). Bu formüllerle **Prec = Rec = F1 = standart doğruluk** ve **"Acc" = 1 − 2(1 − doğruluk)/3** olur. Makale Tablo 6'daki Acc/F1 değerleri bu nedenle standart accuracy veya macro-F1 değildir. Ek olarak standart çok sınıflı metrikler raporlandı: accuracy, balanced accuracy, macro-F1, MCC, OvR macro AUC ve sınıf bazlı recall. Belirsizlik: 5 tohum üzerinden ortalama ± t-dağılımlı %95 GA.

## 6. Sonuçlar

### 6.1 Makaleyle karşılaştırma (repo formülleri, makalenin değerlendirme düzeni = R, oversample edilmiş test)
| Model | Özellik | repo_Acc | repo_F1 | repo_Mcc | AUC | **Makale** Acc / F1 / Mcc / AUC | Sonuç |
|---|---|---|---|---|---|---|---|
| RF | F15 | 0,9987 ± 0,0002 | 0,9980 ± 0,0002 | 0,9971 ± 0,0003 | 0,9999 | 0,99 / 0,99 / 0,99 / 0,99 | üretildi |
| RF | ALL26 | 0,9998 ± 0,0001 | 0,9997 ± 0,0001 | 0,9995 ± 0,0002 | 1,0000 | 0,99 / 0,99 / 0,99 / 0,99 | üretildi |
| DNN | F15 | 0,9904 ± 0,0004 | 0,9855 ± 0,0007 | 0,9783 ± 0,0010 | 0,9947 | 0,99 / 0,99 / 0,99 / 0,99 | Acc/F1 üretildi; MCC 0,978 |
| DNN | ALL26 | 0,9918 ± 0,0007 | 0,9877 ± 0,0010 | 0,9815 ± 0,0015 | 0,9984 | 0,99 / 0,99 / 0,99 / 0,99 | Acc/F1 üretildi; MCC 0,982 |
| LightGBM | F15 | 0,9994 ± 0,0005 | 0,9990 ± 0,0008 | 0,9986 ± 0,0012 | 0,9995 | **0,69 / 0,55 / 0,32 / 0,51** | **üretilemedi** |
| LightGBM | ALL26 | 0,9999 ± 0,0000 | 0,9998 ± 0,0000 | 0,9997 ± 0,0001 | 1,0000 | 0,99 / 0,99 / 0,99 / 0,99 | üretildi |
| RF (paperHP) | F15 | 0,9987 ± 0,0001 | 0,9980 ± 0,0001 | 0,9970 ± 0,0002 | 1,0000 | 0,99 / … | üretildi |
| DNN (paperHP) | F15 | 0,9925 ± 0,0004 | 0,9888 ± 0,0007 | 0,9832 ± 0,0010 | 0,9981 | 0,99 / … | üretildi (MCC 0,983) |
| DNN (paperHP) | ALL26 | 0,9935 ± 0,0001 | 0,9902 ± 0,0002 | 0,9853 ± 0,0003 | 0,9989 | 0,99 / … | üretildi (MCC 0,985) |

Makale değerleri iki ondalıkla verildiği için "üretildi" ifadesi, değerimizin iki ondalığa yuvarlandığında (veya kesildiğinde) makaledeki değere eşit olması anlamına geliyor. Makalenin Ek C hiperparametreleri (R_paperHP) DNN'i küçük ama tutarlı biçimde iyileştiriyor (F15 repo_F1: 0,9855 → 0,9888; GA'lar örtüşmüyor). RF'de fark yok.

### 6.2 Standart metrikler, doğal test dağılımı
| Varyant | Model | Özellik | Accuracy | Balanced acc. | Macro-F1 | MCC | Recall None |
|---|---|---|---|---|---|---|---|
| R | RF | F15 | 0,9963 ± 0,0004 | 0,9980 | 0,9958 | 0,9929 | 0,9944 |
| R | LGBM | F15 | 0,9988 ± 0,0005 | 0,9990 | 0,9986 | 0,9977 | 0,9986 |
| R | DNN | F15 | 0,9755 ± 0,0010 | 0,9855 | 0,9730 | 0,9541 | 0,9649 |
| **C** | RF | F15 | 0,9962 ± 0,0001 | 0,9979 | 0,9956 | 0,9926 | 0,9942 |
| **C** | LGBM | F15 | 0,9990 ± 0,0002 | 0,9994 | 0,9989 | 0,9981 | 0,9986 |
| **C** | DNN | F15 | 0,9729 ± 0,0012 | 0,9842 | 0,9683 | 0,9493 | 0,9609 |
| **C** | RF | ALL26 | 0,9995 ± 0,0001 | 0,9996 | 0,9992 | 0,9989 | 0,9992 |
| **C** | LGBM | ALL26 | 0,9999 ± 0,0000 | 0,9998 | 0,9998 | 0,9997 | 0,9999 |
| **C** | DNN | ALL26 | 0,9798 ± 0,0005 | 0,9880 | 0,9761 | 0,9619 | 0,9711 |

Tüm satırlar ve GA'lar: `results/E0/summary_table.md` Tablo B. DoS ve PortScan recall değerleri tüm F15/ALL26 konfigürasyonlarında ≥ 0,992. Hataların büyük kısmı normal trafiğin saldırı olarak sınıflanmasından (None recall) geliyor. R ile C arasındaki fark F15/ALL26 için RF ve LightGBM'de GA içinde. DNN'de C, R'den biraz düşük (F15: 0,9729 vs 0,9755).

### 6.3 F12_RF (yayımlanmış `RF_final.py` listesi) — yalnızca yeniden üretim
| Varyant / test | Model | Accuracy | Macro-F1 | Not |
|---|---|---|---|---|
| R / oversampled | RF | 0,9356 ± 0,0703 | 0,9341 | tohumlar arası 0,885–0,997 |
| R / oversampled | LGBM | 0,8511 ± 0,1072 | 0,8386 | tohumlar arası 0,777–0,998 |
| C / doğal | RF | 0,9979 ± 0,0009 | 0,7683 ± 0,0487 | PortScan recall 0,75 |
| C / doğal | LGBM | 0,9990 ± 0,0004 | 0,8377 ± 0,0627 | PortScan recall 0,55 ± 0,21 |

Gözlenen mekanizma (veri boyutlarından, `summary_table.md` Tablo C): Bu 11 sayısal alan + protokol ile tekilleştirme sonrası **DoS 63.976 → 609, PortScan 41.639 → 27** benzersiz satır kalıyor (None 195.240 → 61.000). Test kümesinde 4–8 PortScan satırı var. Bu az sayıdaki satır, R'de test oversampling ile binlerce kez kopyalandığı için varyans çok yüksek. F15/ALL26'da tekilleştirme yalnızca 617 satırı eliyor (301.472 → 300.855). **Bu bir ablasyon sonucu değildir.** F12_RF ile F15 arasında üç hedef alan dışında PROTOCOL kodlaması da farklı, ve tekilleştirmenin etkisi özellik setine bağlı. Bu gözlemin üç alanla ilişkisi E3/E4'te kontrollü olarak incelenecek.

## 7. Temel makaleyle farklar ve olası nedenler
| Fark | Açıklama | Durum |
|---|---|---|
| LightGBM-F15: makale 0,55 micro-doğruluk, biz 0,999 | (a) Makale Şekil 5c'deki LightGBM grafiği protokol one-hot sütunlarını içeriyor, üç alanı içermiyor; yani makaledeki koşu depodaki `light_final.py` (F15) ile değil, F12_RF benzeri bir listeyle yapılmış olabilir. F12_RF ile sonuç 0,85 ± 0,11'e düşüyor ama 0,55'e inmiyor. (b) Yazarların kodundaki one-hot hizalama hatası protokol sütunlarını fiilen karıştırıyor (bizde doğru kodlandı). (c) Örneklem boyutu (%1 vs tam veri), kütüphane sürümleri, tohum. | **Çözülmedi**; (a) kısmen destekleniyor, (b)–(c) test edilmedi |
| Bölme oranı | Makale %70/30; kod RF 0,80, DNN 0,60 | R'de kod, R_paperHP'de makale; RF'de fark yok, DNN'de küçük |
| Hiperparametreler | Makale Ek C ≠ kod (RF 100 vs 50 ağaç; DNN 0,01 vs 0,1 dropout, 11 vs 5 epok) | §6.1: fark RF'de yok, DNN'de ≤ 0,004 |
| Veri boyutu | Makale 31.433.875 kayıt (tam veri); biz %1 örneklem | Makale sayısı, `dos-03-17` çift sayılınca birebir tutuyor (sınıf yüzdeleri dahil) |
| Veri sürümü adı | Makale "RoEduNet-SIMARGL2021", kod Simargl2022 | Belgelendi; SIMARGL2021 (44 özellik, 4 sınıf) ile E0 yapılmadı |
| DNN etiket eşleme, DNN-F15 `KeyError`, `*_all` sütun adı kayması | Bizim uygulamada düzeltildi/kullanılmadı | `docs/code_audit.md` |
| Test kümesine oversampling | Makaledeki metrikler oversample edilmiş testte | R'de aynen uygulandı + doğal test ayrıca raporlandı |

## 8. Başarısız, atlanan veya tekrarlanamayan adımlar
- **Yazarların betikleri çalıştırılmadı.** Gerekçe: talimat gereği kod incelenip yeniden yazıldı. Ayrıca betikler depoda olmayan `utils` modülüne bağımlı, `DNN_final.py` `KeyError` verir ve tam veri bu makinenin belleğine sığmaz. E0, betiklerin işlem sırasının bağımsız ve belgelenmiş bir yeniden uygulamasıdır.
- **Tam veriyle eğitim yapılmadı** (bellek). Tüm sonuçlar %1 örneklemle elde edildi; %5 örneklem diskte hazır ama E0'da kullanılmadı.
- **LightGBM'in 10×8 tekrarlı CV'si atlandı**; bu adım test metriklerini etkilemiyor.
- **PROTOCOL_MAP one-hot** F15/ALL26'da kullanılmadı (makale PROTOCOL ile özdeş olduğunu söylüyor); F12_RF'de doğru kodlandı. Yazarların hatalı one-hot'u bilerek yeniden üretilmedi.
- **LightGBM-F15 makale sonucu tekrarlanamadı** (§7).
- **SHAP/LIME E0'da çalıştırılmadı** (E3/E6 kapsamı).
- Bir DNN koşusunun (C, F15, tohum 3) kayıtlı eğitim süresi 4.227 s. Diğer koşular 3–8 s sürdüğü için bu büyük olasılıkla bilgisayarın uykuya geçmesinden kaynaklanan duvar saati süresi; metrikler diğer tohumlarla tutarlı.
- Ortam: Python 3.12.7, Windows 11, numpy 2.2.2, pandas 2.2.3, scikit-learn 1.8.0, imbalanced-learn 0.14.1, lightgbm 4.6.0, tensorflow 2.20.0. Yazarların ortamı Python 3.6 (defter çıktısından). TF'de `enable_op_determinism` kullanılmadı; DNN sonuçları aynı makinede bile bit düzeyinde tekrarlanmayabilir.

## 9. E1–E6'ya geçmeden önce karar gerektiren noktalar
1. **Taban protokol:** C (önerilen). R yalnızca makaleyle karşılaştırma için.
2. **Dosyalar arası kopyalar:** 17 Mart dosyalarının tamamı 18 Mart dosyalarında tekrar ediyor. Öneri: E1–E6'da 17 Mart dosyalarını çıkarmak veya satır karmasıyla dosyalar arası tekilleştirme yapmak.
3. **Örneklem oranı:** %1 (E0 ile aynı) veya %5 (bellek testi gerekir).
4. **E3'te öncelikli tanılar:** (i) `TOTAL_FLOWS_EXP` = `FLOW_ID` özdeşliğinin anlamı (dışa aktarma sayacı / satır kimliği); (ii) `FIRST/LAST_SWITCHED` değerlerinin Unix zamanı olup olmadığının doğrulanması (dosya adı tarihleri, `ANALYSIS_TIMESTAMP`, nProbe belgeleri); (iii) her dosyanın tek sınıf içermesinin, dosyaya özgü değer aralıkları üzerinden sınıfı dolaylı kodlayıp kodlamadığı; (iv) `ANOMALY` alanı ile `ALERT` arasındaki uyumsuzluk.
5. **E5 grup tasarımı:** Yakalama günü bazlı group hold-out uygulanabilir görünüyor. Kopyalar nedeniyle 17/18 Mart aynı grupta tutulmalı.

Bu rapordaki hiçbir sonuç üç alanın "kısayol", "sızıntı" veya "anlamsız" olduğunu göstermez. Bu soru E1–E6'nın konusudur.
