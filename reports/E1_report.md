# E1 Raporu — Tek/Ortak Hedef Özellik Modelleri ve Kontrollü Çıkarma Koşulları
## (+ E5 dosya/gün dışı test uygulanabilirliği, + disk işlemi)

Tarih: 18 Ekim 2026 · Yazarların betikleri **çalıştırılmadı**; tüm sonuçlar bağımsız yeniden uygulamadan (`src/xai_ids_audit/`) gelir.
Ham sonuçlar: `results/E1/runs.jsonl` (180 koşu; koşu başına tüm metrikler ve karışıklık matrisi), `per_seed.csv`, `summary.csv`, `paired_diffs.csv`, `summary_tables.md`, `integrity.json`, `error_analysis_FS_seed0.json`; E5: `results/E5/feasibility.json`.

---

## 0. Disk işlemi (karar B)
- Silinen: yalnızca `C:\Users\erdem\Desktop\Ag_Guvenligi\data\interim\row_index_v1\` — 38 dosya (19 `*.hash.npy` + 19 `*.fid.npy`, 346 MB). Klasörde başka dosya yoktu.
- Silmeden önce doğrulananlar: (i) dosyaların tamamı `e3_row_index.py` çıktısı; (ii) en küçük dosyalardan biri (`dos-03-16`, 24.422 satır) yeniden hesaplandığında karma ve FLOW_ID dizileri **birebir aynı** çıktı; (iii) bu indeksten türetilen sonuçlar ayrıca kayıtlı (`data/interim/dedup_v1/`, `results/data_audit/e3_duplicates.json`, `e3_diagnostics.json`).
- Boş disk: **274 MB → 619 MB**. Ham veri (613 MB), E0 örneklemi, tekilleştirilmiş örneklem ve tüm sonuçlar korundu. İndeks gerekirse `python -m xai_ids_audit.e3_row_index` ile ~6 dakikada yeniden üretilebilir.

## 1. Yorum öncesi doğrulamalar (karar D)
| Kontrol | Sonuç |
|---|---|
| Veri | Kayıt düzeyinde tekilleştirilmiş %1 örneklem (`dedup_v1`, `SAMPLE_U < 0,01`): 243.743 satır — DoS 51.347 / Normal 150.758 / PortScan 41.638 |
| Konfigürasyon | `configs/e1.json`, karma `1f23d5bd5579b962`. 180 koşunun tamamı aynı karmayı taşıyor. Sonuç dosyası yalnızca ekleme ile yazıldı; farklı karmayla yazma girişimi kodda engelleniyor |
| Aynı satırlar ve aynı bölme | Her tohum için tüm koşullar ve modellerde **tek** test bölmesi (test satır kimliği karması eşit) ve aynı test boyutu (73.123) |
| Sınıf kapsamı (test) | Her tohumda DoS 15.404 / Normal 45.228 / PortScan 12.491. Üç sınıf da hem eğitimde hem testte mevcut |
| Sızıntı kontrolleri | Her koşuda `assert`: eğitim-test kesişimi yok; ölçekleyici min/max = eğitim min/max; test etiket dağılımı değişmemiş. Oversampling yalnızca eğitimde. Sentetik testler `tests/test_protocol_leakage.py` 3/3 geçti |
| Kod doğrulaması | `TFE` ve `CTRL_FLOW_ID` (birebir aynı değerler) her iki modelde, 5 tohumun hepsinde **birebir aynı** metrikleri verdi |
| Referans model | `DummyClassifier(prior)` doğal eğitim dağılımında fit edildi → çoğunluk sınıfı (Normal) → accuracy 0,6185, macro-F1 0,2548, MCC 0. İlk duman testinde oversample edilmiş veride fit edildiği için sabit "DoS" tahmin ediyordu; düzeltildi. Duman testi dosyaları (`smoke_*.jsonl`) ana sonuçlara dahil değil |

## 2. Deney koşulları
Protokol C-rec: tabakalı 70/30 bölme (tohum 0–4); MinMax ve `RandomOverSampler('not majority')` yalnızca eğitimde; test doğal dağılımda. Modeller: RF (50 ağaç, derinlik 10), LightGBM (varsayılan), sınıf öncelikli referans.

| Koşul | Özellikler | # |
|---|---|---|
| ALL26 | tüm sayısal özellikler (referans) | 26 |
| ALL26_M3 | ALL26 − {TOTAL_FLOWS_EXP, FIRST_SWITCHED, LAST_SWITCHED} (**FLOW_ID içerir**) | 23 |
| ALL26_M4 | ALL26 − {üç alan, FLOW_ID} | 22 |
| FOUR | yalnızca üç alan + FLOW_ID | 4 |
| THREE | yalnızca üç alan | 3 |
| TFE / FS / LS | tek alan | 1 |
| F15 | makalenin top-15'i | 15 |
| CTRL_FLOW_ID / CTRL_DURATION / CTRL_NOISE | kontroller: FLOW_ID; FLOW_DURATION_MILLISECONDS; satır başına sabit rastgele sayı | 1 |

## 3. Sonuçlar (doğal test; 5 tohum; ortalama ± %95 GA; tüm tohum değerleri `per_seed.csv`)

### 3.1 Genel metrikler
| Koşul | RF macro-F1 [min–max] | RF MCC | RF BAcc | LGBM macro-F1 [min–max] | LGBM MCC | LGBM BAcc |
|---|---|---|---|---|---|---|
| ALL26 | 0,9991 ± 0,0002 [0,9990–0,9993] | 0,9987 | 0,9995 | 0,9997 ± 0,0001 [0,9997–0,9998] | 0,9996 | 0,9998 |
| ALL26_M3 | 0,9978 ± 0,0001 [0,9977–0,9978] | 0,9967 | 0,9989 | 0,9997 ± 0,0001 [0,9997–0,9998] | 0,9996 | 0,9998 |
| ALL26_M4 | 0,9977 ± 0,0001 [0,9976–0,9978] | 0,9966 | 0,9989 | 0,9995 ± 0,0001 [0,9995–0,9996] | 0,9993 | 0,9996 |
| F15 | 0,9954 ± 0,0003 | 0,9925 | 0,9977 | 0,9989 ± 0,0001 | 0,9981 | 0,9993 |
| FOUR | 0,9099 ± 0,0006 [0,9094–0,9105] | 0,8557 | 0,9502 | 0,8932 ± 0,0018 [0,8915–0,8946] | 0,8302 | 0,9344 |
| THREE | 0,9100 ± 0,0004 [0,9095–0,9103] | 0,8559 | 0,9503 | 0,8932 ± 0,0018 [0,8915–0,8946] | 0,8302 | 0,9344 |
| TFE | 0,9093 ± 0,0004 | 0,8546 | 0,9495 | 0,8849 ± 0,0049 [0,8808–0,8908] | 0,8184 | 0,9255 |
| FS | 0,9091 ± 0,0003 | 0,8543 | 0,9495 | 0,8844 ± 0,0022 | 0,8182 | 0,9279 |
| LS | 0,9088 ± 0,0003 | 0,8540 | 0,9495 | 0,8842 ± 0,0042 [0,8788–0,8876] | 0,8181 | 0,9282 |
| CTRL_DURATION | 0,7492 ± 0,0011 | 0,6532 | 0,8324 | 0,7468 ± 0,0014 | 0,6486 | 0,8292 |
| CTRL_NOISE | 0,2988 ± 0,0124 | 0,0027 | 0,3348 | 0,2995 ± 0,0039 | 0,0004 | 0,3338 |
| Referans (prior) | 0,2548 | 0,0000 | 0,3333 | — | — | — |

Accuracy ve tüm GA'lar: `results/E1/summary_tables.md`.

### 3.2 Sınıf bazlı precision / recall (RF, tohum ortalaması; LGBM aynı örüntüyü veriyor)
| Koşul | P DoS | R DoS | P Normal | R Normal | P PortScan | R PortScan |
|---|---|---|---|---|---|---|
| ALL26 | 0,9999 | 1,0000 | 0,9999 | 0,9990 | 0,9965 | 0,9996 |
| ALL26_M4 | 0,9995 | 0,9999 | 0,9999 | 0,9971 | 0,9902 | 0,9997 |
| THREE | 0,7253 | 0,9960 | 0,9997 | 0,8552 | 0,9401 | 0,9996 |
| FS | 0,7233 | 0,9949 | 0,9994 | 0,8539 | 0,9395 | 0,9997 |
| CTRL_DURATION | 0,9842 | 0,9175 | 0,9929 | 0,5909 | 0,3878 | 0,9887 |

### 3.3 Eşleştirilmiş farklar (aynı tohum, aynı bölme; tohum bazında farklar `paired_diffs.csv`)
| Model | Karşılaştırma | Δ macro-F1 (ort. ± GA) | Δ MCC | İşaret (+/−/0, 5 tohum) | Tohum bazında Δ macro-F1 aralığı |
|---|---|---|---|---|---|
| RF | ALL26 − ALL26_M3 | +0,0014 ± 0,0002 | +0,0020 ± 0,0003 | 5/0/0 | +0,0012 … +0,0015 |
| RF | ALL26_M3 − ALL26_M4 (FLOW_ID'nin katkısı) | +0,0000 ± 0,0001 | +0,0001 ± 0,0002 | 4/1/0 | −0,0001 … +0,0002 |
| RF | ALL26 − ALL26_M4 | +0,0014 ± 0,0003 | +0,0021 ± 0,0004 | 5/0/0 | +0,0012 … +0,0017 |
| LGBM | ALL26 − ALL26_M3 | +0,0000 ± 0,0000 | +0,0000 ± 0,0000 | 4/1/0 | −0,00002 … +0,00005 |
| LGBM | ALL26_M3 − ALL26_M4 | +0,0002 ± 0,0001 | +0,0003 ± 0,0002 | 5/0/0 | +0,0001 … +0,0003 |
| LGBM | ALL26 − ALL26_M4 | +0,0002 ± 0,0001 | +0,0003 ± 0,0002 | 5/0/0 | +0,0001 … +0,0003 |
| RF | FOUR − THREE | −0,0001 ± 0,0006 | −0,0002 ± 0,0009 | 3/2/0 | −0,0009 … +0,0002 |
| LGBM | FOUR − THREE | 0 (birebir) | 0 | 0/0/5 | — |
| RF | THREE − TFE | +0,0008 ± 0,0001 | +0,0012 ± 0,0001 | 5/0/0 | |
| LGBM | THREE − TFE | +0,0083 ± 0,0047 | +0,0118 ± 0,0053 | 5/0/0 | +0,0037 … +0,0124 |
| RF | FOUR − ALL26_M4 | −0,0878 ± 0,0006 | −0,1409 ± 0,0008 | 0/5/0 | |
| RF | FOUR − CTRL_DURATION | +0,1607 ± 0,0013 | +0,2025 ± 0,0014 | 5/0/0 | |

### 3.4 Ek tanılar
- **Testteki özellik vektörünün eğitimde birebir bulunma oranı:**

  | Koşul | Oran |
  |---|---|
  | TFE, FOUR, THREE, ALL26, ALL26_M3, F15 | %0,02–0,03 |
  | ALL26_M4 | %7,1 |
  | FS | %65 |
  | LS | %67 |
  | CTRL_DURATION | %94,5 |

  Sayaç alanını (TFE veya FLOW_ID) içeren her küme satırları fiilen benzersiz kılıyor.
- **Keşifsel hata analizi** (RF, yalnız FS, tohum 0; `error_analysis_FS_seed0.json`; takvim dönüşümü yok, ham değer aralıkları kullanıldı):
  - Normal → DoS hatalarının (5.890 satır) %100'ü, eğitimdeki DoS satırlarının dosya-günü bazında ham `FIRST_SWITCHED` aralıkları içinde.
  - Normal test satırlarının %20,3'ü bu aralıklarda. Normal recall aralık içinde **0,319**, aralık dışında **0,990**.

## 4. Yorum (sınırlı; önceden belirlenen kurallarla)
1. **RQ1, tek/ortak başarım.** Üç alanın her biri, rastgele bölmede tek başına macro-F1 ≈ 0,88–0,91 sağlıyor. Bu değer referans modelin (0,25), gürültünün (0,30) ve en güçlü K-best trafik özelliğinin (süre: 0,75) belirgin biçimde üzerinde. Tüm tohumlarda tutarlı, GA'lar dar. Yani alanlar bu bölme düzeninde **güçlü bir tahmin sinyali taşıyor**. Kurala göre bu tek başına kısayol kanıtı değildir.
2. **Alanlar büyük ölçüde aynı bilgiyi taşıyor.** TFE, FS ve LS'nin başarımları birbirine çok yakın (RF'de 0,0005 içinde). THREE, tek alana göre küçük ama tutarlı bir artış sağlıyor (RF +0,0008, LGBM +0,0083; 5/5 tohum). FOUR ≈ THREE: FLOW_ID, TFE ile aynı olduğu için bilgi eklemiyor (LGBM'de birebir aynı). Bu, E3'teki monotonluk bulgusuyla (ρ ≈ 0,999997) tutarlı.
3. **Hata örüntüsü.** Tek alanlı modellerde hata neredeyse tamamen "normal → DoS" yönünde ve keşifsel analizde bu hataların tamamı DoS kayıtlarının bulunduğu ham değer aralıklarında. Bu, modelin büyük ölçüde **kayıt/dışa aktarma aralığı** bilgisini kullandığıyla uyumlu. Bu bilgi aynı aralıktaki eşzamanlı normal trafiği DoS'tan ayıramıyor. Bu bir mekanizma betimlemesidir; zararlı olduğu ya da sızıntı olduğu sonucuna varılmadı.
4. **Çıkarma koşulları (rastgele bölme, RQ3'e ön veri).**
   - Üç alanı çıkarmak RF'de küçük ama 5/5 tohumda tutarlı bir düşüş veriyor (Δ macro-F1 = +0,0014 ± 0,0002, Δ MCC = +0,0020). LGBM'de fark yok (≈0).
   - FLOW_ID'nin ek çıkarılması RF'de etkisiz; LGBM'de çok küçük ama tutarlı (+0,0002).
   - Dört alan olmadan da modeller macro-F1 ≥ 0,9977'ye ulaşıyor. Yani bu bölme düzeninde diğer trafik özellikleri sınıfları zaten neredeyse tamamen ayırıyor; dört alan ek başarım için gerekli değil.
   - Farklar ortalamalarla değil, tohum bazında işaret ve aralıklarla raporlandı. Pratik büyüklükleri ≤ 0,0021 MCC düzeyinde.
5. **Bu sonuçlar genellemeye dair bir şey söylemez.** Tüm ölçümler aynı dosya-günlerinden gelen rastgele bir bölmede. Alanların başka bir dosya/günde de aynı sinyali taşıyıp taşımadığı E5'in konusudur.

## 5. E5 — dosya/gün dışı test uygulanabilirliği (karar A; yalnızca veri analizi, model yok)
**Grup tanımı:** dosya adındaki gün (incelenen alanlardan bağımsız meta veri). Normal dosyalardan bazıları önceki güne ait akışlar da içerdiği için (epoch tarihi–dosya adı uyumu %66–97, keşifsel), gruplar katı takvim günleri değil **dışa aktarma dosyası/dönemi** olarak adlandırılacak. Bu test **zamansal genelleme olarak adlandırılmayacak**.

**Tekilleştirilmiş veride gün × sınıf (tam veri / %1 örneklem):**
| Gün | DoS | Normal | PortScan |
|---|---|---|---|
| 03-15 | 51.054 / 516 | 1.316.826 / 13.221 | 1.658.370 / 16.648 |
| 03-16 | 24.422 / 217 | 1.448.637 / 14.487 | 1.754.219 / 17.364 |
| 03-17 | 1.286.188 / 12.672 | 4.502.798 / 44.983 | **198 / 2** |
| 03-18 | 1.287.786 / 13.049 | 5.085.424 / 51.007 | **198 / 0** |
| 03-19 | 1.297.004 / 13.094 | 1.661.764 / 16.862 | 465.907 / 4.728 |
| 03-20 | 1.192.519 / 11.799 | 1.033.881 / 10.198 | 291.302 / 2.896 |

**Bir günü dışarıda bırakma (LODO) kapsamı (%1):**
- Altı katlamanın hepsinde eğitim kümesi üç sınıfı da içeriyor; **eğitimde olmayan bir sınıfın testte bulunduğu durum yok**.
- Testte sorunlu katlamalar: **03-18 katlamasında PortScan testte hiç yok**; 03-17'de yalnızca 2 PortScan satırı var. Bu katlamalarda PortScan metrikleri tanımsız veya anlamsız. Macro ortalamalar diğer katlamalarla karşılaştırılamaz.
- 2 günlük blok katlamalarda (15–16 / 17–18 / 19–20) 17–18 bloğunda yine yalnızca 2 PortScan satırı var.
- Sınıf oranları günden güne çok değişiyor (ör. 15–16 Mart'ta DoS çok az, PortScan çok fazla). Bu nedenle gün dışı sonuçlar rastgele bölme sonuçlarıyla yalnızca **sınıf bazlı recall/precision** üzerinden karşılaştırılmalı.

**Dosyalar arası bağımlılıklar:**
- Tekilleştirmeden sonra günler arası FLOW_ID aralığı örtüşmesi **yok**. Dosyalar sayacın ardışık parçaları; test gününün sayaç ve zaman değerleri eğitimde görülmemiş bir aralıkta kalır. Bu durum, ağaç modellerinde değer aralığının dışına uzanma (extrapolation) ya da araya düşme davranışını test eder.
- Aynı günün farklı sınıf dosyaları ham `FIRST_SWITCHED` aralıklarında örtüşüyor (ör. 03-19 DoS–Normal örtüşmesi 10.800 ham birim). Yani sınıflar aynı dönemde kaydedilmiş.

**E5 için öneri (onay gerekir):**
- Birincil analiz: LODO, 6 katlama. Her katlamada mevcut sınıflar için sınıf bazlı precision/recall; PortScan için 03-17/03-18 katlamaları "değerlendirilemez" olarak işaretlenir.
- Özet metrik yalnızca üç sınıfın da testte en az N satırla bulunduğu katlamalarda (03-15, 03-16, 03-19, 03-20) hesaplanır. N ≥ 100 öneriliyor.
- Karşılaştırma: aynı katlamalar için ALL26 / ALL26_M3 / ALL26_M4 / THREE / FS.
- **Keşifsel ek (ana sonuç değil):** epoch yorumu altındaki saat pencereleri ayrı bir bölümde, açık varsayım etiketiyle raporlanır.

## 6. Araştırma soruları: durum
| RQ | Durum | Not |
|---|---|---|
| RQ1 | **Rastgele bölme için cevaplandı** | Üç alan tek başına güçlü sinyal taşıyor (macro-F1 ≈ 0,88–0,91); alanlar büyük ölçüde aynı bilgiyi taşıyor; FLOW_ID ile TFE özdeş |
| RQ2 | Açık | SHAP yapılmadı. Not: ρ ≈ 1 nedeniyle SHAP önemi bu dört alan arasında paylaşılacak/bölünecek; tek tek yorumlanmamalı |
| RQ3 | **Kısmen (yalnız rastgele bölme)** | Çıkarma etkisi RF'de küçük ve tutarlı (+0,0014 macro-F1), LGBM'de ≈0. Tüm modellerde ve gün dışı testte henüz ölçülmedi |
| RQ4 | Açık | E5 için veri koşulları büyük ölçüde sağlanıyor (§5); PortScan kapsam sınırlılığı var |
| RQ5 | Açık | E6 |

## 7. Sınırlılıklar
- %1 örneklem; tek makine ortamı; tek hiperparametre seti (E0 kod ayarları); DNN dahil edilmedi.
- Kayıt düzeyinde tekilleştirme 17 Mart kopyalarını eledi. E1 verisinin sınıf oranları E0'dan farklı (PortScan %17,1 vs %13,8), bu yüzden E1 ve E0 sayıları doğrudan karşılaştırılmamalı.
- Hata analizi keşifseldir (tek tohum, tek model, tek özellik).
- Sonuçlardan yeni bir özgünlük iddiası çıkarılmadı; literatür karşılaştırması (`docs/literature/sources.md`) hâlâ tamamlanmadı.

## 8. Sonraki adım (önerilen)
1. Kararınız: §5'teki E5 tasarımı (LODO, kapsam kuralı N ≥ 100, karşılaştırılacak koşullar).
2. E5'i aynı tekilleştirilmiş %1 veride çalıştırmak (~15–20 dk tahmin; bellek E1 ile aynı düzeyde).
3. Ardından E3'ün SHAP kısmı ve E6. Bunlarda ilişkili özellikler için grup bazlı SHAP (dört alanın toplam katkısı) kullanılmasını öneriyorum.
