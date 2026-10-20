# Veri Gereksinimleri ve Veri Denetimi

Kanıt dosyaları: `results/data_audit/file_stats_seed20261018.json` (19 dosyanın tamamı üzerinde akışla hesaplanan istatistikler), `results/data_audit/cross_file_overlap.json`, `results/logs/ingest_seed20261018.log`.

## 1. Hangi veri? (doğrulandı)
| Özellik | Sensors 2021 (Mihailescu vd.) "RoEduNet-SIMARGL2021" | Kaggle "Simargl2022" | XAI-IDS makalesi (Tablo 5) |
|---|---|---|---|
| Özellik sayısı | 44 | 29 (+ `ALERT`, `ANALYSIS_TIMESTAMP`; 6 dosyada ek `ANOMALY`) | 29 |
| Sınıflar | Normal, SYN Scan, DoS-RUDY, DoS-Slowloris | None (normal), Denial of Service, Port Scanning | Normal, DoS, PortScan |
| Kayıt sayısı | 6.570.058 normal + 5.637.815 saldırı ≈ 12,2 M | 19 dosyada **30.147.687** (malware dosyası hariç) | **31.433.875** |
| Kaynak | makale | Kaggle API (`h2020simargl/simargl2022`) | makale |

**Bulgu 1 — veri sürümü:** Yazarların kodu ve README bağlantısı (`kaggle.com/datasets/7f91274f…` → sayfa başlığı "Simargl2022") Simargl2022 dosyalarını kullanıyor. Makale ise veriyi "RoEduNet-SIMARGL2021" olarak adlandırıyor ve Sensors 2021'e atıf yapıyor.

**Bulgu 2 — makaledeki sayılar:** 31.433.875 − 30.147.687 = **1.286.188** = `dos-03-17-2022-16-22-53.csv` dosyasının satır sayısı. Bu dosya iki kez sayıldığında sınıf oranları Normal **62,2008 %**, DoS **24,5320 %**, PortScan **13,2672 %** olur. Bu değerler makaledeki 62,20 / 24,53 / 13,27 ile birebir aynı. Yorum: Tablo 5, 19 dosyaya ek olarak `dos-03-17` satırlarını ikinci kez içeren bir sayımla tutarlı. Bunun nedeni (ör. sayım betiğindeki bir tekrar) bilinemez. Eğitim kodunda bu dosya bir kez okunuyor.

**Bulgu 3 — etiket ayrıştırma:** Normal trafiğin etiketi ham dosyada `None` metnidir (doğrudan zip içinden doğrulandı). pandas 2.2.3 bunu varsayılan olarak NaN okur. Tüm dosyalarda NaN yalnızca `ALERT` sütununda ve yalnızca `normal-*` dosyalarında, satır sayısına eşit miktarda görülüyor. Yükleyici bunu `"None"` olarak geri yükler.

**Bulgu 4 — dosya = tek sınıf:** Her dosya tek bir sınıf içerir (dosya adındaki sınıf). Etiket fiilen dosya düzeyinde atanmış görünüyor. 19–20 Mart dosyalarındaki `ANOMALY` alanı `ALERT` ile tam örtüşmüyor (örneklemde port tarama dosyalarında satırların %19–38'i `ANOMALY=0`). Bunun anlamı E3'te incelenecek; şimdilik yorum yapılmadı.

## 2. Üç hedef alan hakkında doğrulanmış olgular (yorum E3'e bırakıldı)
| Olgu | Değer | Kapsam |
|---|---|---|
| `TOTAL_FLOWS_EXP == FLOW_ID` | **%100** | 30.147.687 satırın tamamı |
| `FLOW_DURATION_MILLISECONDS` ≈ (`LAST_SWITCHED` − `FIRST_SWITCHED`)·1000 (±1000 ms) | **%100** | tüm satırlar → iki alan da saniye biriminde |
| `FIRST_SWITCHED` değer aralığı | ≈ 1,647·10⁹. Unix epoch olarak okunduğunda değerler dosya adındaki tarihe düşüyor | dosya bazında min/max |
| `FLOW_ID` dosya sırasında azalmayan | çoğu dosyada > %99, 20 Mart dosyalarında ≈ %68–72 | dosya bazında |

`FIRST_SWITCHED`/`LAST_SWITCHED` makalede "SysUptime" olarak tanımlanıyor (nProbe/NetFlow v9 tanımı). Değerlerin büyüklüğü ve dosya tarihleriyle uyumu, bu veri kümesinde Unix zaman damgası olarak dışa aktarılmış olabileceklerini **düşündürüyor**, ancak bu henüz **doğrulanmadı**. E0'da bu alanlar yalnızca makaledeki gibi sayısal özellik olarak kullanıldı; hiçbir bölme veya sıralama bunlara dayanmıyor.

## 3. Dosyalar arası tekrar (doğrulandı, ham satır metni karması + FLOW_ID)
| A | B | A'nın B'de birebir bulunan satırları |
|---|---|---|
| dos-03-17 (1.286.188) | dos-03-18 (2.573.974) | **1.286.188 (%100)** |
| normal-03-17 (4.502.798) | normal-03-18-19-17-31 | 2.137.809 (%47,5) |
| normal-03-17 | normal-03-18-19-25-48 | 2.364.989 (%52,5) → ikisi birlikte **%100** |
| normal-03-18-19-17-31 | normal-03-18-19-25-48 | 0 |
| normal-03-15 | normal-03-16 | 0 |
| portscanning-03-17 (198) | portscanning-03-18 (396) | **198 (%100)** |

**Bulgu 5:** 17 Mart dosyalarının tamamı 18 Mart dosyalarında tekrar ediyor. 19 dosyanın birleşimindeki **5.789.184 satır birebir kopya**. Yalnızca bu çiftler kontrol edildiği için benzersiz satır sayısı ≤ 24.358.503'tür. Ayrıca bazı normal dosyalarda dosya içi FLOW_ID tekrarları var (ör. normal-03-16: 1.448.637 satır, 1.031.476 benzersiz FLOW_ID). Yazarların betikleri tüm dosyaları birleştirir. Bu kopyalar, betiklerin bölme öncesi `drop_duplicates` adımında yalnızca seçilen özellik sütunlarında da aynı olduklarında elenir. Tekilleştirme yapılmasaydı rastgele bölme aynı akışı hem eğitime hem teste koyardı.

**E0'a etkisi:** Örneklem dosya bazında bağımsız çekildiği için 17 Mart akışları örneklemde yaklaşık iki kat ağırlıkla temsil ediliyor. Aynı akışın her iki kopyasının birden örnekleme girme olasılığı ≈ 0,01² olduğundan, E0'da eğitim-test arası birebir kopya ihmal edilebilir düzeyde ve her iki varyanttaki tekilleştirme bunları zaten eler. **E1–E6 için karar önerisi:** 17 Mart dosyalarını çıkarmak veya satır karmasıyla dosyalar arası tekilleştirme yapmak (E0 onayından sonra kararlaştırılacak).

## 4. Kaynak gereksinimleri ve alınan kararlar
| Kaynak | Mevcut | Tam veri gereksinimi (tahmin) | Karar |
|---|---|---|---|
| Disk | ~1,8 GB boş (başlangıç) | 4,79 GB açık CSV | CSV hiç açılmadı; 19 zip = **642 MB** `data/raw/`, örneklem 50 MB |
| RAM | 8 GB, ~1 GB boş | 30 M × 15 float64 ≈ 3,6 GB (+ oversampling ×~1,5) | Tam veriyle eğitim **yapılamaz**; örnekleme |
| CPU | 4 çekirdek / 8 iş parçacığı | — | E0 ≈ 25 dk (ağaçlar) + DNN |

**Örnekleme (sabit ve yazılı):** dosya bazında satır başına Bernoulli. `U ~ PCG64(SeedSequence([20261018, dosya_indeksi]))`, dosya sırasıyla üretilir; `U < 0,05` saklanır (1.506.014 satır). E0 `U < 0,01` alt kümesini kullanır (**301.472 satır**: DoS 64.102 / None 195.731 / PortScan 41.639). Yazarların defteri `df.sample(frac=0.001)` kullanıyor (≈30 bin satır); makale HPC üzerinde tam veri bildiriyor.
