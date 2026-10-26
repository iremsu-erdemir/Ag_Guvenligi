# E5 Raporu — Dışa Aktarma Dosyası/Dönemi Dışı Değerlendirme

Tarih: 18 Ekim 2026 · Yazarların betikleri **çalıştırılmadı** · Bu değerlendirme **zamansal genelleme testi değildir**.
Ham sonuçlar (`results/E5/`):
- `runs.jsonl` — 330 koşu; koşu başına karışıklık matrisi, sınıf metrikleri ve NA nedenleri
- `folds.json` — katlama başına eğitim/test sınıf sayıları ve kaynak dosyalar
- `per_run.csv`, `per_fold_summary.csv`, `per_class_by_fold.csv`, `paired_diffs_by_fold.csv`, `summary_tables.md` (tüm tablolar)
- `attack_profile_by_day.json` (betimsel)
- `feasibility.json` (önceki uygulanabilirlik analizi)

Kod: `src/xai_ids_audit/e5_pipeline.py`, `e5_summarize.py`. Konfigürasyon: `configs/e5.json` (karma `cc734bc824f9569a`). E0/E1 dosyalarına dokunulmadı.

---

## 1. Tasarım ve doğrulamalar
| | |
|---|---|
| Veri | Kayıt düzeyinde tekilleştirilmiş %1 örneklem (E1 ile aynı): 243.743 satır |
| Grup | Dosya adındaki gün = dışa aktarma dosyası/dönemi (6 grup). Bazı normal dosyalar önceki günün akışlarını da içerdiği için gruplar takvim günü değildir |
| Katlama | Bir grubu dışarıda bırakma (6 katlama): test = o grubun tüm satırları, eğitim = diğer beş grup |
| Koşullar | ALL26 · ALL26_M3 (− üç alan, **FLOW_ID içerir**) · ALL26_M4 (− üç alan − FLOW_ID) · THREE (yalnız üç alan) · FS (yalnız FIRST_SWITCHED) |
| Modeller | RF (50 ağaç, derinlik 10), LightGBM (varsayılan). Hiperparametreler E0/E1 ile aynı, **hiçbir ayar yapılmadı**, test verisine bakılarak karar verilmedi. Sınıf öncelikli referans model katlama ve tohum başına bir kez (özellik kullanmaz) |
| Tohumlar | 0–4. Katlamalar deterministik; tohum yalnızca model ve oversampling rastgeleliğini değiştirir |
| Ön işleme | MinMax ve `RandomOverSampler('not majority')` yalnızca eğitimde. Test doğal dağılımda |
| Otomatik kontroller | Her katlamada eğitim-test satır kesişimi yok ve kaynak dosyalar ayrık (`assert`). Ölçekleyici min = eğitim min. Test etiket dağılımı değişmemiş. **Doğrulandı:** 330 koşu tek konfigürasyon karması taşıyor; her katlamada tüm koşullar ve modeller aynı test satırlarını kullandı (tek karma); her hücrede 5 tohum; hiçbir katlamada eğitimde eksik sınıf yok |
| NA kuralı | Testte bulunmayan sınıfın recall/precision/F1 değeri **NA** (neden: "class absent from test set"). O sınıfa yapılan yanlış tahmin sayısı ayrıca raporlanır (T4). Hiç tahmin edilmeyen sınıfın precision değeri NA. Macro-F1* ve BAcc* testte bulunan sınıflar üzerinden hesaplanır (k = sınıf sayısı) |

## 2. Katlamalar: sınıf kapsamı ve kaynak dosyalar
| Test katlaması | n_eğitim | n_test | Test DoS / Normal / PortScan | Eğitim DoS / Normal / PortScan | Ana özete uygun (her sınıf ≥ 100) |
|---|---|---|---|---|---|
| 03-15 | 213.358 | 30.385 | 516 / 13.221 / 16.648 | 50.831 / 137.537 / 24.990 | evet |
| 03-16 | 211.675 | 32.068 | 217 / 14.487 / 17.364 | 51.130 / 136.271 / 24.274 | evet |
| 03-17 | 186.086 | 57.657 | 12.672 / 44.983 / **2** | 38.675 / 105.775 / 41.636 | **hayır** (PortScan 2) |
| 03-18 | 179.687 | 64.056 | 13.049 / 51.007 / **0** | 38.298 / 99.751 / 41.638 | **hayır** (PortScan yok) |
| 03-19 | 209.059 | 34.684 | 13.094 / 16.862 / 4.728 | 38.253 / 133.896 / 36.910 | evet |
| 03-20 | 218.850 | 24.893 | 11.799 / 10.198 / 2.896 | 39.548 / 140.560 / 38.742 | evet |

Her katlamanın test dosyaları o günün 3 (03-18'de: 1 DoS + 2 normal) dosyasıdır; liste `summary_tables.md` T1 ve `folds.json` içinde. Dosyalar arası bağımlılıklar E3 ve E1 §5'te raporlandı: kayıt düzeyindeki kopyalar elendi, günler arası FLOW_ID aralıkları örtüşmüyor.

## 3. Ana özet: uygun 4 katlama (03-15, 03-16, 03-19, 03-20)
Macro-F1* (5 tohum ortalaması; köşeli parantez içinde tohum min–max), ardından 4 katlamanın ortalaması.

**RF**
| Koşul | 03-15 | 03-16 | 03-19 | 03-20 | 4 katlama ort. | MCC (katlama başına) |
|---|---|---|---|---|---|---|
| ALL26 | 0,2021 [0,202–0,202] | 0,2075 [0,207–0,207] | 0,6257 [0,626–0,626] | 0,4524 [0,194–0,625] | 0,372 | 0,000 / 0,000 / 0,786 / 0,494 |
| ALL26_M3 | 0,2033 [0,202–0,206] | 0,6621 [0,657–0,663] | 0,8630 [0,844–0,868] | 0,8178 [0,627–0,987] | 0,637 | 0,019 / 0,980 / 0,886 / 0,900 |
| ALL26_M4 | 0,6598 [0,660–0,660] | 0,9934 [0,991–0,994] | 0,8681 [0,868–0,868] | 0,9967 [0,997–0,997] | 0,880 | 0,965 / 0,996 / 0,889 / 0,997 |
| THREE | 0,2021 | 0,2075 | 0,2181 | 0,1937 | 0,205 | 0 / 0 / 0 / 0 |
| FS | 0,2021 | 0,2075 | 0,2181 | 0,1937 | 0,205 | 0 / 0 / 0 / 0 |
| *Referans (prior)* | *0,2021* | *0,2075* | *0,2181* | *0,1937* | *0,205* | *0* |

**LightGBM**
| Koşul | 03-15 | 03-16 | 03-19 | 03-20 | 4 katlama ort. | MCC (katlama başına) |
|---|---|---|---|---|---|---|
| ALL26 | 0,2021 | 0,2075 | 0,6257 | 0,6252 | 0,415 | 0,000 / 0,000 / 0,786 / 0,815 |
| ALL26_M3 | 0,2021 | 0,2075 | 0,6257 | 0,6249 | 0,415 | 0,000 / 0,000 / 0,786 / 0,814 |
| ALL26_M4 | 0,2067 [0,202–0,222] | 0,5317 | 0,6256 | 0,6277 | 0,498 | 0,029 / 0,113 / 0,785 / 0,815 |
| THREE | 0,2021 | 0,2075 | 0,2181 | 0,1937 | 0,205 | 0 / 0 / 0 / 0 |
| FS | 0,2021 | 0,2075 | 0,2181 | 0,1937 | 0,205 | 0 / 0 / 0 / 0 |

Balanced accuracy ve tüm sınıf bazlı precision/recall değerleri: `summary_tables.md` T2/T3.

## 4. Altı katlamanın tümü (öne çıkan sınıf bazlı sonuçlar; tam tablo T3)
| Model / koşul | 03-15 | 03-16 | 03-17 † | 03-18 † (k=2) | 03-19 | 03-20 |
|---|---|---|---|---|---|---|
| RF ALL26: R DoS / R Normal / R PortScan | 0 / 1 / 0 | 0 / 1 / 0 | 0,19 / 1,00 / 0 (n=2) | 1,00 / 1,00 / **NA** | 1 / 1 / 0 | 0,57 / 1 / 0 |
| RF ALL26_M4: R DoS / R Normal / R PortScan | **0** / 1,00 / 1,00 | 1 / 1 / 1 | 1 / 1 / 1 (n=2) | 1 / 1 / **NA** | 1 / 1 / 0,51 | 1 / 1 / 1 |
| LGBM ALL26_M4: R DoS / R Normal / R PortScan | 0 / 1 / 0,01 | 1 / 1 / 0,00 | 1 / 1 / 0,6 (n=2) | 1 / 1 / **NA** | 1 / 1 / 0,00 | 1 / 1 / 0,00 |
| THREE ve FS (her iki model) | tümü Normal | tümü Normal | ~tümü Normal | tümü Normal | tümü Normal | tümü Normal |

† Ana özete dahil değil.
- **03-18:** PortScan testte yok; PortScan metrikleri **NA**. Macro-F1* yalnızca 2 sınıf üzerinden (ör. RF ALL26 0,9994) ve 3 sınıflı katlamalarla **karşılaştırılamaz**. Bu katlamada RF'nin testte olmayan PortScan sınıfına yaptığı yanlış tahminler ortalama 78–150 satır (T4).
- **03-17:** Yalnızca 2 PortScan satırı var; bu sınıfın recall değerleri (0–1 arası) **güvenilir tahmin değildir** (T5). DoS ve Normal sonuçları geçerli: RF ALL26'da DoS recall 0,19, ALL26_M3/M4'te 1,00.

## 5. Katlama içi eşleştirilmiş farklar (aynı satırlar, aynı tohum; macro-F1*)
| Model | A − B | 03-15 | 03-16 | 03-17† | 03-18† | 03-19 | 03-20 |
|---|---|---|---|---|---|---|---|
| RF | ALL26 − ALL26_M3 | −0,001 (0+/4−) | −0,455 (0/5) | −0,313 (0/5) | +0,000 | −0,237 (0/5) | −0,365 (0/5) |
| RF | ALL26_M3 − ALL26_M4 | −0,456 (0/5) | −0,331 (0/5) | −0,004 | −0,000 | −0,005 (0/5) | −0,179 (0/5) |
| RF | ALL26 − ALL26_M4 | −0,458 (0/5) | −0,786 (0/5) | −0,317 (0/5) | +0,000 | −0,243 (0/5) | −0,544 (0/5) |
| LGBM | ALL26 − ALL26_M3 | 0 | 0 | +0,032 | 0 | 0 | +0,000 |
| LGBM | ALL26_M3 − ALL26_M4 | −0,005 (1/4) | −0,324 (0/5) | −0,032 (0/5) | +0,001 | +0,000 | −0,003 (0/5) |

(Parantez içi: 5 tohumda pozitif/negatif fark sayısı; tam tablo T6.)

## 6. Bulgular (gözlem düzeyinde)
1. **Üç alan tek başına bu protokolde aktarılabilir bir sinyal taşımadı.** THREE ve FS, iki modelde ve altı katlamanın hepsinde tüm test satırlarını tek sınıfa (Normal) atadı. Sonuçlar sınıf öncelikli referans modelle **birebir aynı** (macro-F1* 0,19–0,22, MCC 0). Aynı koşullar rastgele bölmede macro-F1 ≈ 0,88–0,91 vermişti (E1). Olası mekanizma: test grubunun sayaç ve zaman değerleri eğitimde görülmemiş bir aralıkta kalıyor (günler arası FLOW_ID örtüşmesi yok, E1 §5), ağaçlar da bu satırları tek bir uç bölgeye yönlendiriyor. Bu bir açıklama önerisidir; doğrudan test edilmedi.
2. **Bu alanların modelde bulunması, RF'de dosya/dönem dışı başarımın belirgin biçimde düşük olmasıyla birlikte görüldü.** RF ALL26 → ALL26_M3 → ALL26_M4 sırasıyla 4 katlama ortalaması 0,372 → 0,637 → 0,880. Uygun katlamaların 4'ünde de M4 > ALL26 (5/5 tohum). 03-15 ve 03-16'da ALL26 tüm satırları Normal'e atıyor.
3. **Bilgi tekrarı: `TOTAL_FLOWS_EXP` = `FLOW_ID`.** ALL26_M3 FLOW_ID'yi içerdiği için sayaç bilgisini hâlâ taşıyor. LightGBM'de ALL26 ile ALL26_M3 neredeyse birebir aynı sonuç veriyor; FLOW_ID'nin de çıkarılması (M4) 03-16'da belirgin bir iyileşme sağlıyor (+0,32). RF'de M3 kısmi iyileşme gösteriyor, ama 03-15'te FLOW_ID çıkarılana kadar iyileşme yok. Bu nedenle "üç alanı çıkarmak" ile "sayaç bilgisini çıkarmak" aynı şey değildir. Karşılaştırmalar M4 ile yapılmalıdır.
4. **Dört alan çıkarıldıktan sonra da sorunlar sürüyor.** RF M4'te 03-15 DoS recall 0. O günün DoS profili diğer günlerden farklı (TCP_FLAGS modu 31 vs 2; 5 vs 3 paket; 551 vs 180 bayt; 9 ms vs ~3 s; betimsel, `attack_profile_by_day.json`). 03-19'da PortScan recall 0,51. LightGBM M4 ise 03-15, 03-16, 03-19 ve 03-20'de PortScan'i neredeyse hiç tanımıyor (recall ≤ 0,01), oysa PortScan profili bu günlerde benzer görünüyor. LightGBM'deki bu davranışın nedeni **bilinmiyor**. Diğer özelliklerde (ör. port alanları) de dosyalar arası farklılıklar olabilir; ek inceleme gerekiyor.
5. **Uyarı.** Özellik çıkarıldıktan sonra başarımın değişmesi tek başına veri sızıntısı kanıtı değildir. Bulgular, bu alanların rastgele bölmede yararlı olan bilgisinin dosya/dönem dışına aktarılmadığını ve modelde bulunmalarının (özellikle RF'de) başarımı aşağı çektiğini gösteriyor. Bu, "veri kümesine özgü kestirme korelasyon" açıklamasıyla **uyumludur**. Ancak dosyalar arası başka dağılım farkları da var (bulgu 4) ve test grupları az sayıda (4 uygun katlama). Bu yüzden kesin hüküm verilmedi.

## 7. E1 (rastgele bölme) ile karşılaştırma — farklı protokoller
| Model | Koşul | E1 macro-F1 (rastgele 70/30) | E5 macro-F1* (4 katlama ort.) | E5 katlama aralığı |
|---|---|---|---|---|
| RF | ALL26 | 0,9991 | 0,372 | 0,202–0,626 |
| RF | ALL26_M3 | 0,9978 | 0,637 | 0,203–0,863 |
| RF | ALL26_M4 | 0,9977 | 0,880 | 0,660–0,997 |
| RF | THREE / FS | 0,910 / 0,909 | 0,205 / 0,205 | 0,194–0,218 |
| LGBM | ALL26 | 0,9997 | 0,415 | 0,202–0,626 |
| LGBM | ALL26_M3 | 0,9997 | 0,415 | 0,202–0,626 |
| LGBM | ALL26_M4 | 0,9995 | 0,498 | 0,207–0,628 |
| LGBM | THREE / FS | 0,893 / 0,884 | 0,205 / 0,205 | 0,194–0,218 |

İki protokol aynı soruyu sormaz: test kümelerinin büyüklüğü ve sınıf oranları farklı, E5 macro-F1* değerleri katlama bazında. Sıralamalar ve yönler karşılaştırılabilir, mutlak değerler değil. Gözlenen örüntü: rastgele bölmede dört alanın varlığı başarımı neredeyse etkilemiyordu (RF farkı +0,0014). Dosya/dönem dışında RF'de aynı alanların varlığı büyük bir düşüşle birlikte görülüyor (−0,24 … −0,79).

## 8. Sınırlılıklar
- **Sınırlı katlama sayısı:** yalnızca 6 grup, ana özette 4 katlama. Katlamalar arası varyans çok büyük; 4 katlama üzerinden GA hesaplamak anlamlı olmadığı için verilmedi.
- **Zamansal genelleme değil:** gruplar dışa aktarma dosyalarıdır, takvim günü değil. Bu test zamansal genelleme olarak yorumlanmamalı.
- **Küçük ve eksik sınıflar:** 03-17 PortScan (n=2) güvenilir değil; 03-18'de PortScan yok.
- **Kapsam dışı kalanlar:** %1 örneklem; tek hiperparametre seti; DNN yok. Model ayarı yapılmadığı için LightGBM'in dağılım kaymasına duyarlılığı varsayılan ayarlara özgü olabilir.
- **Yöntem notu:** Tohumlar arası varyans çoğu hücrede ~0 çünkü katlamalar deterministik. Belirsizliğin asıl kaynağı tohum değil, katlama.

## 9. Araştırma soruları: durum
| RQ | Durum | Gerekenler |
|---|---|---|
| RQ1 | Rastgele bölme için cevaplandı (E1). E5 bunu tamamlıyor: tek alan sinyali dosya/dönem dışına aktarılmadı | — |
| RQ2 (SHAP tutarlılığı) | **Açık** | E3'ün SHAP kısmı. Dört alan ilişkili olduğu için grup bazlı SHAP gerekiyor. Rastgele bölme modeli ile M4 modeli karşılaştırılmalı |
| RQ3 (çıkarma etkisi) | Rastgele bölme (E1) ve dosya/dönem dışı (E5) için ölçüldü | Daha fazla örneklem veya katlama ile sağlamlık kontrolü isteğe bağlı |
| RQ4 (genelleme) | **Dosya/dönem dışı test için kısmen cevaplandı** (4 uygun katlama). **Zamansal genelleme cevaplanmadı**; zaman semantiği doğrulanmadığı için ana analiz yapılmadı | Epoch yorumuyla keşifsel ileri-zaman analizi (ayrı bölüm, açık varsayım). LightGBM'in PortScan başarısızlığı ve 03-15 DoS profil farkı için betimsel inceleme |
| RQ5 (açıklama değişimi) | **Açık** | E6: ALL26 ve ALL26_M4 modellerinde SHAP sıralaması ve tohumlar/katlamalar arası kararlılık |

## 10. Sonraki adım için öneri
1. E3'ün SHAP kısmı ve E6 (RQ2, RQ5): RF ve LightGBM, ALL26 ve ALL26_M4, rastgele bölme ve en az bir uygun dosya/dönem dışı katlama; dört alan için grup bazlı SHAP.
2. Betimsel ek inceleme: LightGBM M4'ün PortScan'i hangi özelliklerle Normal'e atadığı (model içi inceleme); diğer özelliklerde dosyalar arası dağılım farkları.
3. Özgünlük ifadesi, literatür tam metin karşılaştırması tamamlanana kadar kesinleştirilmeyecek.
