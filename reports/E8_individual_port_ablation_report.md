# E8 Raporu — Kaynak ve Hedef Port Alanlarının Ayrı Ablasyonu

Tarih: 18 Ekim 2026 · Yazarların betikleri **çalıştırılmadı** · Test verisi eğitim, ayar, model seçimi veya erken durdurma için **kullanılmadı** · Dosya/dönem dışı değerlendirme takvim-zamanı genellemesi **değildir**.
Tablolar: `results/E8/summary_tables.md` (tam sürüm), `results/E8/random_phase_summary.md` (rastgele bölme ara özeti).
Ham sonuçlar: `results/E8/random/runs.jsonl` (20 koşu), `results/E8/fold/runs.jsonl` + `folds.json` (120 koşu), `paired_diffs.csv`, `per_run_random.csv`, `per_run_fold.csv`, `pairing_check.json`, `guard.jsonl`.
Önceki başarısız deneme: `results/E8/incident_2026-10-18.md` (korundu).

## 1. Tasarım
| Koşul | Özellikler | Kaynak |
|---|---|---|
| **M4** (referans) | ALL26 − {FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID} = 22 | E7 sonuçları (yeniden koşulmadı) |
| **M4−SRC** (yeni) | M4 − `L4_SRC_PORT` = 21 | E8 |
| **M4−DST** (yeni) | M4 − `L4_DST_PORT` = 21 | E8 |
| **M4−both** (referans) | M4 − iki port = 20 (E7'deki ALL26_M6) | E7 sonuçları (yeniden koşulmadı) |

- **Alan adları:** veri şemasından doğrulandı (`L4_SRC_PORT`, `L4_DST_PORT`).
- **Konfigürasyon:** `configs/e8.json`, `configs/e7.json`'daki M4 listesinden programatik olarak türetildi. Veri, tohumlar ve uygunluk eşiği E7 ile aynı.
- **Protokol:** E1 (rastgele 70/30, tabakalı, tohum 0–4) ve E5 (6 dosya/dönem dışı katlama; ana özet için her sınıf testte ≥ 100) kod yolları **değiştirilmeden** kullanıldı. Aynı veri (`dedup_v1`, %1, 243.743 satır). RF (50 ağaç, derinlik 10) ve LightGBM (varsayılan). MinMax ve `RandomOverSampler('not majority')` yalnızca eğitimde; test doğal dağılımında.
- **Eşleştirme kontrolü** (`pairing_check.json`): 20 yeni rastgele bölme koşusunun test bölmeleri E7 ile aynı; katlamaların test satırları ve uygunluk kuralları E7 ile aynı. Dolayısıyla E7 referanslarıyla tohum bazında eşleştirilmiş karşılaştırma geçerli.
- **Normal yanlış alarm oranı (FA Normal):** gerçek Normal test satırlarından saldırı olarak tahmin edilenlerin oranı = 1 − recall(Normal).

## 2. Çalıştırma, kaynaklar ve bütünlük
| Aşama | Durum | Süre | Boş disk başlangıç / en düşük / son | Sayfa dosyası başlangıç / en büyük / son | Kullanılabilir RAM başlangıç / en düşük |
|---|---|---|---|---|---|
| 1. deneme (rastgele) | **Durduruldu** (`stopped_low_disk`, eşik 0,5 GB); sonuç yok | 35 s | 1,196 / 0,268 / 0,270 GB | 12.972 → 13.857 MB | ≈ 1,0 GB |
| Rastgele (2. deneme) | ok, 20/20 koşu | 156 s | 9,894 / 9,893 / 9,892 GB | 7.197 / 7.197 / 7.197 MB | 1,50 / 0,78 GB |
| Dosya/dönem dışı | ok, 120/120 koşu | 672 s | 9,917 / 9,917 / 9,918 GB | 7.197 / 7.197 / 7.197 MB | 1,78 / 0,93 GB |

- **2. deneme koruma koşulları:** boş disk < 1 GB; diskte başlangıca göre > 0,5 GB azalma; sayfa dosyasında > 512 MB büyüme; kullanılabilir RAM 3 ardışık ölçümde < 0,25 GB.
- **Yürütme:** Hiçbir koruma devreye girmedi; hata kaydı yok (`Traceback` = 0). Dosya/dönem dışı aşama Chrome süreçleri kapatıldıktan sonra başlatıldı (0 süreç).
- **Bütünlük:** E1/E5/E7 sonuçları, konfigürasyonları ve raporlarından oluşan 37 dosyanın SHA-256 parmak izleri dört kez doğrulandı: deney öncesi, yeniden başlatma sonrası, rastgele aşama sonrası ve dosya/dönem dışı aşama sonrası. Her seferinde **37/37 aynı**.
- **Yeni ve değişen dosyalar:** Yalnızca `results/E8/*`, `configs/e8.json`, `src/xai_ids_audit/{run_guarded.py, e8_summarize.py}`, günlükler ve bu rapor oluşturuldu.

## 3. Rastgele bölme (E1 protokolü) — ayrı değerlendirme
Değerler 5 tohum ortalaması [min–max].

| Model | Koşul | Macro-F1 | R PortScan | R DoS | FA Normal | P DoS | P PortScan |
|---|---|---|---|---|---|---|---|
| RF | M4 | 0,9977 [0,9976–0,9978] | 0,9997 | 0,9999 | 0,0029 | 0,9995 | 0,9902 |
| RF | M4−SRC | 0,9958 [0,9956–0,9962] | 0,9998 | 0,9999 | 0,0054 | 0,9998 | **0,9810** |
| RF | M4−DST | 0,9936 [0,9934–0,9937] | 0,9996 | 0,9999 | 0,0093 | **0,9812** | 0,9902 |
| RF | M4−both | 0,9916 [0,9913–0,9919] | 0,9997 | 0,9999 | 0,0119 | 0,9812 | 0,9810 |
| LGBM | M4 | 0,9995 [0,9995–0,9996] | 0,9995 | 0,9999 | 0,0004 | 0,9998 | 0,9986 |
| LGBM | M4−SRC | 0,9958 [0,9956–0,9962] | 0,9997 | 0,9999 | 0,0054 | 0,9998 | **0,9810** |
| LGBM | M4−DST | 0,9953 [0,9951–0,9956] | 0,9994 | 0,9995 | 0,0068 | **0,9811** | 0,9992 |
| LGBM | M4−both | 0,9916 [0,9913–0,9919] | 0,9998 | 1,0000 | 0,0119 | 0,9811 | 0,9810 |

**Eşleştirilmiş farklar (M4'e göre, 5 tohum):**
| Model | Çıkarılan | Δ macro-F1 tohum bazında | Ortalama | İşaret | Δ FA Normal |
|---|---|---|---|---|---|
| RF | SRC | −0,0019, −0,0016, −0,0020, −0,0020, −0,0020 | −0,0019 | 0+/5− | +0,0025 |
| RF | DST | −0,0042, −0,0044, −0,0040, −0,0040, −0,0043 | −0,0042 | 0+/5− | +0,0064 |
| RF | ikisi | −0,0063, −0,0060, −0,0061, −0,0060, −0,0063 | −0,0061 | 0+/5− | +0,0090 |
| LGBM | SRC | −0,0039, −0,0034, −0,0038, −0,0038, −0,0038 | −0,0037 | 0+/5− | +0,0050 |
| LGBM | DST | −0,0044, −0,0043, −0,0039, −0,0043, −0,0043 | −0,0042 | 0+/5− | +0,0064 |
| LGBM | ikisi | −0,0082, −0,0077, −0,0079, −0,0078, −0,0081 | −0,0080 | 0+/5− | +0,0115 |

**Karışıklık matrisleri** (5 tohum toplamı; satır = gerçek DoS/Normal/PortScan):

| Model | Koşul | Normal → DoS | Normal → PortScan |
|---|---|---|---|
| RF | M4 | 38 | 618 |
| RF | M4−SRC | 15 | **1.208** |
| RF | M4−DST | **1.478** | 615 |
| RF | M4−both | 1.477 | 1.208 |
| LGBM | M4 | 16 | 85 |
| LGBM | M4−SRC | 15 | **1.208** |
| LGBM | M4−DST | **1.487** | 52 |
| LGBM | M4−both | 1.480 | 1.211 |

**Rastgele bölme yorumu:**
- Her iki port alanını çıkarmak da küçük ama tutarlı bir düşüş veriyor. Saldırı recall'u etkilenmiyor (≥ 0,999); değişen yalnızca Normal yanlış alarm oranı.
- **Kaynak portun** çıkarılması Normal → PortScan hatalarını artırıyor; **hedef portun** çıkarılması Normal → DoS hatalarını artırıyor.
- İkisinin birlikte çıkarılması bu iki hata türünü yaklaşık olarak topluyor.
- Bu protokolde iki alan, normal trafiği farklı saldırı sınıflarından ayırmaya katkı sağlıyor.

## 4. Dosya/dönem dışı (E5 protokolü) — ayrı değerlendirme
Uygun 4 katlama; değerler 5 tohum ortalaması [min–max].

**Macro-F1\***
| Model | Koşul | 03-15 | 03-16 | 03-19 | 03-20 | 4 katlama ort. |
|---|---|---|---|---|---|---|
| RF | M4 | 0,6598 | 0,9934 [0,991–0,994] | 0,8681 | 0,9967 | 0,880 |
| RF | **M4−SRC** | 0,6592 | 0,9934 [0,993–0,993] | **0,9938** | 0,9925 | **0,910** |
| RF | M4−DST | 0,6591 | **0,8692 [0,736–0,942]** | 0,8645 | 0,9927 | 0,846 |
| RF | M4−both | 0,6585 | 0,9410 | 0,9901 | 0,9885 | 0,895 |
| LGBM | M4 | 0,2067 [0,202–0,222] | 0,5317 | 0,6256 | 0,6277 | 0,498 |
| LGBM | **M4−SRC** | **0,6591** | **0,9882** | **0,9938** | **0,9925** | **0,908** |
| LGBM | M4−DST | 0,2017 | 0,4832 | 0,6222 | 0,6211 | 0,482 |
| LGBM | M4−both | 0,6585 | 0,9410 | 0,9901 | 0,9885 | 0,895 |

**PortScan recall / DoS recall / FA Normal** (katlama başına ortalamalar):
| Model | Koşul | PortScan recall: 15 / 16 / 19 / 20 | DoS recall: 15 / 16 / 19 / 20 | FA Normal: 15 / 16 / 19 / 20 (ort.) |
|---|---|---|---|---|
| RF | M4 | 1,000 / 0,998 / **0,511** / 1,000 | 0 / 1 / 1 / 1 | 0,002 / 0,003 / 0,004 / 0,005 (0,0032) |
| RF | M4−SRC | 1,000 / 1,000 / **0,999** / 1,000 | 0 / 1 / 1 / 1 | 0,004 / 0,004 / 0,008 / 0,010 (0,0066) |
| RF | M4−DST | 1,000 / **0,806 [0,46–1,00]** / **0,511** / 1,000 | 0 / 1 / 1 / 1 | 0,006 / 0,008 / 0,013 / 0,017 (0,0111) |
| RF | M4−both | 1,000 / 1,000 / 0,999 / 1,000 | 0 / 1 / 1 / 1 | 0,008 / 0,010 / 0,018 / 0,023 (0,0145) |
| LGBM | M4 | **0,006 / 0,001 / 0,001 / 0,004** | 0 / 1 / 0,998 / 0,999 | 0,001 / 0,001 / 0,000 / 0,000 (0,0005) |
| LGBM | M4−SRC | **1,000 / 1,000 / 0,999 / 1,000** | 0 / 1 / 1 / 1 | 0,004 / 0,005 / 0,008 / 0,010 (0,0067) |
| LGBM | M4−DST | **0,000 / 0,000 / 0,001 / 0,000** | 0 / 1 / 0,9995 / 0,9995 | 0,004 / 0,006 / 0,010 / 0,013 (0,0085) |
| LGBM | M4−both | 1,000 / 1,000 / 0,999 / 1,000 | 0 / 1 / 1 / 1 | 0,008 / 0,010 / 0,018 / 0,023 (0,0146) |

**Eşleştirilmiş farklar (M4'e göre), macro-F1\*, katlama başına (5 tohum ortalaması):**
| Model | Çıkarılan | 03-15 | 03-16 | 03-19 | 03-20 | 4 katlama ort. |
|---|---|---|---|---|---|---|
| RF | SRC | −0,001 | +0,000 | **+0,126** | −0,004 | +0,030 |
| RF | DST | −0,001 | **−0,124** | −0,004 | −0,004 | −0,033 |
| RF | ikisi | −0,001 | −0,052 | +0,122 | −0,008 | +0,015 |
| LGBM | SRC | **+0,452** | **+0,456** | **+0,368** | **+0,365** | **+0,411** |
| LGBM | DST | −0,005 | −0,048 | −0,003 | −0,007 | −0,016 |
| LGBM | ikisi | +0,452 | +0,409 | +0,365 | +0,361 | +0,397 |

Tohum bazında değerler ve işaret sayıları: `summary_tables.md` P ve `paired_diffs.csv`.

**Seçili karışıklık matrisleri** (5 tohum toplamı): RF M4−DST 03-16: PortScan → Normal 16.886 (M4−SRC: 5). LGBM M4−DST 03-19: PortScan → Normal 23.623 / 23.640 (M4−SRC: 15).

**Uygun olmayan katlamalar** (ayrı raporlanır, ana özete dahil değil):
- **03-18:** PortScan testte yok; PortScan metrikleri NA. M4−SRC ve M4−DST'de macro-F1\* 2 sınıf üzerinden (0,991–0,999).
- **03-17:** PortScan n = 2; recall değerleri güvenilir değil.
- Tam değerler: `summary_tables.md` F-all.

**Dosya/dönem dışı yorumu (gözlem düzeyinde):**
1. **Dosya/dönem dışındaki iyileşmenin neredeyse tamamı kaynak portun çıkarılmasından geliyor.** LightGBM'de yalnızca `L4_SRC_PORT` çıkarıldığında PortScan recall dört uygun katlamada ~0,003'ten 0,999–1,000'e çıkıyor ve macro-F1\* her katlamada +0,37 … +0,46 artıyor. RF'de aynı değişiklik 03-19'daki PortScan hatasını gideriyor (0,511 → 0,999).
2. **Hedef portun tek başına çıkarılması dosya/dönem dışında iyileşme sağlamıyor.** LightGBM PortScan'i yine tanımıyor (recall ≤ 0,001). RF'de 03-16'da PortScan recall'u düşürüyor ve tohumlar arasında büyük bir değişkenlik yaratıyor (0,46–1,00).
3. **M4−SRC, iki portun birlikte çıkarıldığı koşuldan daha iyi sonuç veriyor.** Ortalamalar 0,910 / 0,908'e karşı 0,895. Fark esas olarak daha düşük Normal yanlış alarm oranından geliyor (0,0066 vs 0,0145). Hedef port, dosya/dönem dışında da Normal–DoS ayrımına katkı sağlıyor görünüyor.
4. **Bedel:** Port alanlarından herhangi birinin çıkarılması Normal yanlış alarm oranını artırıyor; en çok hedef port. 03-15 DoS recall'u tüm koşullarda 0. Bu hata port alanlarıyla ilişkili görünmüyor (hata analizindeki profil farkıyla uyumlu).

## 5. İki protokolün karşılaştırılması
| Çıkarılan | Rastgele bölme Δ macro-F1 (RF / LGBM) | Dosya/dönem dışı Δ macro-F1, 4 katlama ort. (RF / LGBM) |
|---|---|---|
| Kaynak port | −0,0019 / −0,0037 | **+0,030 / +0,411** |
| Hedef port | −0,0042 / −0,0042 | −0,033 / −0,016 |
| İkisi | −0,0061 / −0,0080 | +0,015 / +0,397 |

- **Kaynak port:** Rastgele bölmede küçük ama tutarlı bir katkı sağlıyor. Dosya/dönem dışında ise bulunması özellikle LightGBM'de çok düşük PortScan recall'u ile birlikte görülüyor. Bu, hata analizindeki gözlemlerle **tutarlıdır**: PortScan'de L4_SRC_PORT dönemler arası KS 0,50–0,58; LightGBM kazancının bu alanda yoğunlaşması.
- **Hedef port:** İki protokolde de bulunması daha iyi sonuçla birlikte görülüyor (Normal yanlış alarm oranı daha düşük). Etkisi protokoller arasında yön değiştirmiyor.
- **Yorum sınırı:** Bu sonuçlar, kaynak port değerlerinin veri toplama oturumuna özgü bir dağılım taşıyabileceği ve bunun dönemler arası aktarımı zayıflatabileceği açıklamasıyla **uyumludur**. Bu sonuçlar port alanlarının **veri sızıntısı** olduğunu göstermez. Nedensel bir mekanizmayı da kanıtlamaz: yalnızca iki model, varsayılan ayarlar ve 4 uygun katlama kullanıldı.

## 6. Sınırlılıklar
- **Dosya/dönem dışı protokolün sınırları:** gruplar dosya adındaki güne göre tanımlı dışa aktarma dosyalarıdır; takvim günleri değildir. Bu protokol takvim-zamanı genellemesini test etmez. Yalnızca 4 katlama üç sınıf için uygun; 03-17'de PortScan n = 2, 03-18'de PortScan yok. Katlamalar deterministik olduğundan tohum varyansı küçük, asıl belirsizlik katlamalar arası.
- **Kapsam:** %1 örneklem; tek hiperparametre seti (varsayılan LightGBM, E0 RF ayarları); DNN yok. LightGBM'deki büyük etki varsayılan ayarlara özgü olabilir.
- **Model içi kanıt yok:** Port alanlarının model içi kullanımı bu deneyde ölçülmedi (SHAP yok). Sonuçlar yalnızca performans farklarına dayanıyor.
- **Önceki deneme:** İlk deneme diskteki alan nedeniyle sonuç üretmeden durdu; ikinci deneme yeniden başlatma sonrası temiz başladı. Kısmi bir sonuç kullanılmadı.

## 7. Araştırma soruları ve SHAP kararı için özet
- **RQ3 (çıkarma etkisi):** Port alanlarının ayrı ve birlikte etkileri iki protokolde ölçüldü.
- **RQ4 (dosya/dönem dışı):** Dört temel alan ve `L4_SRC_PORT` çıkarıldığında iki modelde de dosya/dönem dışı ortalama 0,91; kalan ana hata 03-15 DoS profili. Zamansal genelleme cevaplanmadı.
- **SHAP gerekli mi?** Performans sonuçları kaynak ve hedef portun etkilerini ayırmak için yeterli. SHAP ancak "kaynak port çıkarıldığında model hangi özelliklere kayıyor?" ve "M4−SRC modelinin açıklamaları dönemler arasında kararlı mı?" sorularını yanıtlamak için ek bilgi sağlar.
  - Hesaplanırsa önerilen kapsam: yalnızca M4−SRC için RF ve LightGBM, rastgele bölme ve 03-19 katlaması, 3 tohum. Bu, 12 koşu, ~6 dk ve < 1 MB çıktı demek.
  - Kaynak gereksinimi düşük ve şu anki boş disk ~9,9 GB.
  - Bu karar size bırakıldı.
