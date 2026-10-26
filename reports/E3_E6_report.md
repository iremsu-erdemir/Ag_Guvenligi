# E3 (SHAP) ve E6 (Açıklama Değişimi ve Kararlılığı) Raporu

Tarih: 18 Ekim 2026 · Yazarların betikleri **çalıştırılmadı** · Model ayarı ve test verisiyle seçim **yok** · E1/E5 sonuç ve konfigürasyonları değiştirilmedi.
Kod: `src/xai_ids_audit/shap_e3e6.py` (hesaplama), `shap_e3e6_summarize.py` (özet).
Çıktılar (`results/E6/`): `shap_runs.jsonl` (24 koşu meta verisi), `shap_*.npz` (24 ham SHAP dizisi), `summary_tables.md`, `stability.csv`, `rank_similarity.csv`, `verification.json`; günlük `results/logs/e6_shap*.log`.
Önceki adım: hata analizi → `reports/error_analysis_report.md`.

---

## 1. Yöntem
| Öğe | Seçim ve gerekçe |
|---|---|
| Modeller | RF (50 ağaç, derinlik 10) ve LightGBM (varsayılan). Kayıtlı E1/E5 kod yoluyla, aynı satırlar, ön işleme, hiperparametre ve tohumla yeniden fit edildi. **24/24 model, kayıtlı karışıklık matrisleriyle birebir doğrulandı** (`verification.json`) |
| Özellik kümeleri | ALL26 ve ALL26_M4 (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID çıkarılmış) |
| Protokoller | (a) E1 rastgele 70/30 bölme; (b) E5 dosya/dönem dışı katlama **03-19** |
| Katlama seçim gerekçesi | Dört uygun katlama içinde testteki en küçük sınıf sayısı en büyük olan katlama (03-19: min 4.728; 03-20: 2.896; 03-15: 516; 03-16: 217). Yalnızca test **bileşimine** bakıldı, performansa bakılmadı |
| Tohumlar | 0, 1, 2 (kararlılık için) |
| Açıklanan satırlar | Protokolün (tohum-0) test kümesinden sınıf başına 300 satır, toplam 900 (sabit RNG). Her protokolde aynı satırlar iki modelde ve iki özellik kümesinde kullanıldı. **Rastgele bölmede tohum 1 ve 2** için yalnızca o tohumun da test kümesinde olan satırlar açıklandı (267 / 272 satır), böylece hiçbir model kendi eğitim satırını açıklamadı. Katlamada 3 tohum aynı 900 satırı açıkladı |
| Arka plan | Protokolün doğal (oversampling yapılmamış) eğitim satırlarından 200 satır (tohum başına sabit RNG) |
| Açıklayıcı | `shap.TreeExplainer(model, data=arka plan, feature_perturbation="interventional")`, SHAP 0.51.0; toplamsallık kontrolü açık (varsayılan) ve hata vermedi. RF çıktısı sınıf olasılığı, LightGBM çıktısı ham margin (log-odds). Bu yüzden **büyüklükler modeller arasında karşılaştırılamaz**, sıralamalar karşılaştırılabilir |
| Önem tanımları | Genel önem: satırlar ve sınıflar üzerinden ortalama \|φ\|. Sınıf bazlı önem: o sınıfın çıktısı için ortalama \|φ\|. **Grup önemi** (G4 = dört alan; PORTS = L4_SRC_PORT + L4_DST_PORT): satır ve sınıf başına grup üyelerinin φ toplamının ortalama mutlak değeri. Grup payı = grup önemi / ortalama Σ_f\|φ\|. Toplanmış SHAP bir yaklaşımdır; Owen veya grup-Shapley değeri değildir |
| Sıralama benzerliği | Önem vektörleri arasında Spearman ρ ve Kendall τ_b (ortak özellikler üzerinde) ve top-5 kesişimi. Kararlılık: tohum çiftleri arasında. Koşullar arası karşılaştırma: tohum ortalaması alınmış önem vektörleri |
| Kaynak | Koşu başına 17–35 s, tepe RSS ≤ 750 MB; toplam ≈ 12 dk. SHAP dizileri float32 ve sıkıştırılmış olarak saklandı |

## 2. Sonuçlar

### 2.1 Genel önem: ilk 10 (tohum ortalaması) ve performans
| Protokol / model / küme | macro-F1 (tohum 0–2; kayıtlı) | G4 payı (tohumlar) | PORTS payı | İlk 6 özellik |
|---|---|---|---|---|
| random / RF / ALL26 | 0,9993 / 0,9990 / 0,9991 | **0,145** (0,151; 0,142; 0,141) | 0,102 | TCP_WIN_MSS_IN, TCP_WIN_MIN_IN, TCP_WIN_MAX_IN, L4_DST_PORT, TCP_WIN_SCALE_IN, OUT_PKTS |
| random / RF / M4 | 0,9976 / 0,9978 / 0,9976 | — | 0,112 | TCP_WIN_MSS_IN, TCP_WIN_MIN_IN, TCP_WIN_MAX_IN, L4_DST_PORT, TCP_WIN_SCALE_IN, OUT_PKTS |
| random / LGBM / ALL26 | 0,9998 / 0,9997 / 0,9998 | **0,153** (0,148; 0,153; 0,156) | 0,161 | TCP_WIN_MSS_IN, L4_DST_PORT, TCP_WIN_SCALE_IN, IN_BYTES, FIRST_SWITCHED, OUT_BYTES |
| random / LGBM / M4 | 0,9995 / 0,9996 / 0,9995 | — | 0,213 | L4_DST_PORT, TCP_WIN_SCALE_IN, TCP_WIN_MSS_IN, IN_BYTES, L4_SRC_PORT, OUT_BYTES |
| fold 03-19 / RF / ALL26 | 0,6257 (×3) | **0,154** (0,154; 0,134; 0,175) | 0,170 | L4_DST_PORT, TCP_WIN_MSS_IN, TCP_WIN_SCALE_IN, TCP_WIN_MIN_IN, TCP_WIN_MAX_IN, OUT_PKTS |
| fold 03-19 / RF / M4 | 0,8681 / 0,8682 / 0,8681 | — | 0,186 | TCP_WIN_MSS_IN, TCP_WIN_MAX_IN, TCP_WIN_MIN_IN, L4_DST_PORT, L4_SRC_PORT, TCP_WIN_SCALE_IN |
| fold 03-19 / LGBM / ALL26 | 0,6257 (×3) | **0,132** (0,136; 0,116; 0,144) | 0,270 | L4_DST_PORT, TCP_WIN_SCALE_IN, TCP_WIN_MSS_IN, FIRST_SWITCHED, OUT_BYTES, TCP_FLAGS |
| fold 03-19 / LGBM / M4 | 0,6252 / 0,6261 / 0,6254 | — | 0,221 | **FLOW_DURATION_MS (461,7)**, **L4_SRC_PORT (105,3)**, L4_DST_PORT (2,82), TCP_WIN_SCALE_IN, TCP_WIN_MSS_IN, IN_BYTES |

**Dört alanın tek tek sıraları (ALL26):**
- RF rastgele: FLOW_ID 8., TOTAL_FLOWS_EXP 9., LAST_SWITCHED 10.
- RF katlama: LAST_SWITCHED 8., TOTAL_FLOWS_EXP 10.
- LightGBM: FIRST_SWITCHED her iki protokolde 4.–5., TOTAL_FLOWS_EXP 9.–10.

Grubun toplam payı (%13–15), herhangi bir tekil üyenin payından belirgin biçimde büyük. Bu, ilişkili alanlar arasında atfın bölündüğünü gösteriyor; tek tek sıralar grubun etkisini olduğundan küçük gösterir. Tam ilk-10 listeleri: `summary_tables.md` §1.

### 2.2 Sınıf bazlı açıklamalar (tohum 0)
- **ALL26'da dört alanın en çok katkı yaptığı çıktı PortScan ve Normal, en az katkı yaptığı DoS** (G4 grup önemi, DoS / Normal / PortScan):

  | Model | Rastgele bölme | Katlama |
  |---|---|---|
  | RF (olasılık) | 0,040 / 0,090 / 0,086 | 0,023 / 0,072 / 0,071 |
  | LightGBM (log-odds) | 0,52 / 1,03 / 1,55 | 0,38 / 0,83 / 1,00 |

  LightGBM'de FIRST_SWITCHED ve TOTAL_FLOWS_EXP PortScan çıktısının ilk 5 özelliği arasında. RF rastgele bölmede FIRST_SWITCHED PortScan ilk 5'inde, katlamada LAST_SWITCHED PortScan ilk 5'inde.
- **DoS çıktısı** her koşulda ağırlıklı olarak TCP_WIN_SCALE_IN, L4_DST_PORT, TCP_WIN_MIN/MAX_IN ve TCP_FLAGS ile açıklanıyor.
- **Port grubu** DoS ve Normal çıktılarında görece büyük; PortScan çıktısında daha küçük. İstisna: LightGBM katlama M4 modelinde L4_SRC_PORT üç sınıfın da ilk 2'sinde.
- Tam tablo: `summary_tables.md` §2–3.

### 2.3 Tohumlar arası kararlılık (E6)
| Protokol | Model | Küme | Kendall τ_b ort. (min) | Spearman ort. | En düşük top-5 kesişimi |
|---|---|---|---|---|---|
| random | RF | ALL26 | 0,799 (0,743) | 0,907 | 5/5 |
| random | RF | M4 | 0,876 (0,831) | 0,947 | 5/5 |
| random | LGBM | ALL26 | 0,901 (0,864) | 0,974 | 5/5 |
| random | LGBM | M4 | 0,953 (0,947) | 0,992 | 4/5 |
| fold | RF | ALL26 | 0,912 (0,887) | 0,981 | 5/5 |
| fold | RF | M4 | 0,881 (0,858) | 0,973 | 4/5 |
| fold | LGBM | ALL26 | 0,941 (0,937) | 0,986 | 5/5 |
| fold | LGBM | M4 | 0,899 (0,858) | 0,961 | 4/5 |

Not: Rastgele bölmede tohumlar hem modeli hem bölmeyi hem de açıklanan satır alt kümesini değiştiriyor (267–900 satır). Katlamada yalnızca model ve oversampling rastgeleliği değişiyor.

### 2.4 Koşullar arası sıralama benzerliği (E6)
| Karşılaştırma | Protokol | Model | Küme | Spearman | Kendall τ_b | Top-5 |
|---|---|---|---|---|---|---|
| ALL26 ↔ M4 (ortak 22 özellik) | random | RF | | 0,989 | 0,947 | 5/5 |
| ALL26 ↔ M4 | random | LGBM | | 0,970 | 0,902 | 4/5 |
| ALL26 ↔ M4 | fold | RF | | 0,967 | 0,876 | 4/5 |
| ALL26 ↔ M4 | fold | LGBM | | 0,885 | 0,724 | 3/5 |
| random ↔ fold | | RF | ALL26 | 0,957 | 0,837 | 5/5 |
| random ↔ fold | | RF | M4 | 0,957 | 0,849 | 4/5 |
| random ↔ fold | | LGBM | ALL26 | 0,970 | 0,886 | 4/5 |
| random ↔ fold | | LGBM | M4 | 0,924 | 0,858 | 4/5 |
| RF ↔ LGBM | random | | ALL26 / M4 | 0,670 / 0,765 | 0,533 / 0,618 | 3/5 |
| RF ↔ LGBM | fold | | ALL26 / M4 | 0,673 / 0,723 | 0,533 / 0,556 | 3/5 |

## 3. Açıklama değişimi ile performans değişimi birlikte
| Model | Geçiş | Δ macro-F1 (kayıtlı) | Sıralama benzerliği (τ_b) | G4 payı |
|---|---|---|---|---|
| RF | random → fold, ALL26 | 0,999 → 0,626 | 0,837 | 0,145 → 0,154 |
| RF | random → fold, M4 | 0,998 → 0,868 | 0,849 | — |
| LGBM | random → fold, ALL26 | 1,000 → 0,626 | 0,886 | 0,153 → 0,132 |
| LGBM | random → fold, M4 | 1,000 → 0,625 | 0,858 | — |
| RF | ALL26 → M4, fold | 0,626 → 0,868 | 0,876 (ortak 22) | 0,154 → — |
| RF | ALL26 → M4, random | 0,999 → 0,998 | 0,947 (ortak 22) | 0,145 → — |

**Gözlemler:**
1. **Genel önem sıralamaları, performans çok farklı olduğu halde benzer kalıyor.** Rastgele bölme ile katlama arasında τ_b = 0,84–0,89 ve top-5 kesişimi 4–5/5. Aynı modeller katlamada belirgin biçimde düşük başarım gösteriyor. Genel SHAP sıralaması tek başına dosya/dönem dışı başarım düşüşünü yansıtmıyor.
2. **Dört alanın SHAP payı ile çıkarma etkisi uyuşmuyor.** G4 payı rastgele bölmede ve katlamada benzer (%13–15). Ancak çıkarmanın performansa etkisi rastgele bölmede ≈ 0 (RF Δ = +0,0014; E1), RF katlamada ise büyük (0,626 → 0,868; E5). SHAP payı bir özelliğin modelde **kullanıldığını** gösteriyor; çıkarıldığında ne olacağını (yedeklilik, başka özelliklerin yerini alması) ya da başka bir döneme aktarılıp aktarılmadığını göstermiyor. Bu, plandaki "SHAP tek başına kanıt değildir" ilkesiyle uyumlu bir **ampirik örnek**.
3. **Dört alan çıkarıldığında ortak özelliklerin sıralaması büyük ölçüde korunuyor** (RF τ_b 0,88–0,95). Yani RF'de dört alanın payı belirli bir özelliğe aktarılmıyor, dağılıyor. LightGBM katlama modelinde benzerlik daha düşük (τ_b 0,72, top-5 3/5): M4 modelinde FLOW_DURATION_MS ve L4_SRC_PORT aşırı büyük değerler alıyor (ortalama \|φ\| 461,7 ve 105,3 log-odds; diğer özellikler ≤ 3). Bu, hata analizinde aynı katlamada görülen uç ham skorlarla (en büyük \|raw\| = 62.187) ve L4_SRC_PORT'taki kazanç yoğunlaşmasıyla tutarlı. Ortalama \|φ\| az sayıdaki uç satıra duyarlı olduğu için bu iki değer dikkatli yorumlanmalı.
4. **RF ve LightGBM açıklamaları orta düzeyde uyuşuyor** (τ_b 0,53–0,62, top-5 3/5). İki model sınıfları büyük ölçüde farklı özellik kombinasyonlarıyla ayırıyor. Açıklama modele bağlıdır.
5. **Port alanları** (PORTS grubu) özellikle LightGBM'de toplam atfın %16–27'sini alıyor. Hata analizinde L4_SRC_PORT'un oturuma göre değiştiği görülmüştü (PortScan'de KS 0,50–0,58). Port alanları da veri toplama oturumuna özgü bilgi taşıyor olabilir; bu henüz test edilmedi.

Bu farklar nedensel iddia olarak sunulmamıştır. Açıklamaların değişmesi ya da değişmemesi, tek başına modelin doğru veya yanlış olduğunun kanıtı değildir.

## 4. Sınırlılıklar
- **Kapsam:** tek dosya/dönem dışı katlama (03-19). Diğer katlamalarda örüntü farklı olabilir; örneğin 03-15'te RF ve LightGBM ALL26 tüm satırları Normal'e atıyordu.
- **Açıklama örneklemi:** sınıf dengeli, sınıf başına 300 satır. Önemler doğal sınıf dağılımında değil, bu örneklemde hesaplandı. Rastgele bölmede tohum 1–2 için açıklanan satır sayısı 267–272.
- **Arka plan:** interventional SHAP 200 satırlık arka plana bağlıdır. Arka plan duyarlılığı (ör. 500 satır) test edilmedi.
- **Birimler:** RF olasılık, LightGBM log-odds birimindedir; büyüklükler modeller arasında karşılaştırılamaz. Ortalama \|φ\| uç değerlere duyarlıdır (LightGBM M4 katlama).
- **Grup önemi:** toplanmış SHAP olarak hesaplandı; Owen veya grup-Shapley değeri değildir. Bu yaklaşım, grup içindeki etkileşimler nedeniyle grup katkısını olduğundan büyük veya küçük gösterebilir.
- **LIME:** hesaplama maliyeti ve kapsam nedeniyle bu aşamada yapılmadı.

## 5. Tekrar üretme
```bash
cd src
python -m xai_ids_audit.error_analysis          # hata analizi (16 model yeniden fit + doğrulama)
python -m xai_ids_audit.error_analysis_lgbm     # LightGBM takip tanısı
python -m xai_ids_audit.shap_e3e6               # 24 SHAP koşusu (~12 dk, ≤ 750 MB)
python -m xai_ids_audit.shap_e3e6_summarize
```
Ön koşul: `data/interim/simargl2022_sample_u0.05_seed20261018_dedup_v1/` ve kayıtlı `results/E1`, `results/E5` (doğrulama için).

## 6. Araştırma soruları: durum
| RQ | Durum | Not |
|---|---|---|
| RQ1 | Cevaplandı (E1; E5 ile tamamlandı) | — |
| **RQ2** — SHAP önemleri tek özellikli deneyler ve ablasyonla tutarlı mı? | **Bu kapsamda cevaplandı (iki model, iki protokol, tek katlama)** | Tutarlılık kısmi. SHAP dört alanın modelde kullanıldığını gösteriyor (grup payı %13–15; LightGBM'de PortScan çıktısında ilk 5'te). Tek özellikli modeller güçlü rastgele bölme sinyali verdi (E1). Ancak SHAP payı çıkarma etkisini öngörmüyor: rastgele bölmede etki ≈ 0, dosya/dönem dışında RF'de büyük. İlişkili alanlarda atıf bölünüyor |
| RQ3 | Cevaplandı (E1 rastgele bölme + E5 dosya/dönem dışı) | Port alanlarını da içeren ek ablasyon önerilir |
| RQ4 | Dosya/dönem dışı için kısmen cevaplandı (E5 + hata analizi). **Zamansal genelleme cevaplanmadı** | Hata analizi ek etkenler gösterdi: eğitimde olmayan bir DoS varyantı ve LightGBM'in varsayılan ayarlarla eğitim dönemlerine aşırı uyumu |
| **RQ5** — Ablasyon sonrası açıklamalar nasıl değişiyor? | **Bu kapsamda cevaplandı** | Ortak özelliklerin sıralaması büyük ölçüde korunuyor (τ_b 0,72–0,95). Tohumlar arası kararlılık yüksek (τ_b 0,80–0,95). Rastgele bölme ile katlama arasında sıralamalar benzer, performans çok farklı. Alan bilgisiyle tutarlılık: DoS ve PortScan çıktılarında TCP pencere/bayrak alanları öne çıkıyor (betimsel); LightGBM katlama M4'te port ve süre alanlarına aşırı yoğunlaşma var |

## 7. Ek deney önerileri (onay gerektirir)
1. **Grup ablasyonu:** port alanlarını da (L4_SRC_PORT, L4_DST_PORT) çıkaran bir koşulla E1/E5 tekrarı (RQ3/RQ4). Hata analizi ve SHAP bulguları bu alanları aday olarak gösteriyor.
2. **SHAP sağlamlığı:** diğer üç uygun katlamada aynı analiz; arka plan boyutu duyarlılığı (200 → 500); doğal dağılımlı açıklama örneklemi.
3. **LightGBM:** eğitim içi grup doğrulamasıyla (test kümesi kullanılmadan) erken durdurma. Bu bir model değişikliğidir; ayrı ve önceden kayıtlı bir deney olarak yapılmalı.
4. **Literatür:** özgünlük ifadesi için `docs/literature/sources.md`'deki tam metin karşılaştırmasını tamamlamak. Özgünlük iddiası henüz kesinleştirilmedi.
