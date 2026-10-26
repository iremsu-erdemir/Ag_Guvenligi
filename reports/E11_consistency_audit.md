# E11 — Teknik Tutarlılık Denetimi

Tarih: 18 Ekim 2026 · Denetlenen: `reports/E10_manuscript_draft.md` (E10 taslağı), E1–E9 raporları ve tabloları · **Önceki dosyaların hiçbiri değiştirilmedi.** Düzeltmeler `reports/E11_manuscript_revision.md` içinde uygulandı.
Yöntem: Taslaktaki her sayısal iddia ilgili raporla veya `results/E*/` tablolarıyla karşılaştırıldı; E10 otomatik denetimi `results/E10/quality_check.md` içinde. Ek olarak tohum aralıkları (`results/E5/per_run.csv`, `results/E7/fold_per_run.csv`, `results/E8/per_run_fold.csv`) ve hata analizi kayıtları (`results/error_analysis/lgbm_followup.json`) yeniden okundu. Hiçbir model veya deney çalıştırılmadı.

## 1. Bulunan tutarsızlıklar
| # | Dosya / bölüm | Mevcut ifade | Doğrulanmış bilgi | Önerilen düzeltme | Önem |
|---|---|---|---|---|---|
| C1 | `reports/E5_report.md` §6 bulgu 1 (önceki rapor) | THREE ve FS "altı katlamanın hepsinde tüm test satırlarını tek sınıfa (Normal) atadı; referansla birebir aynı" | E5 T3: 17 Mart katlamasında RF THREE Normal recall 0,6565; LGBM THREE PortScan recall 0,20. Tahminler tek sınıf değil, macro-F1 0,18–0,23 (referans 0,29) | E10 taslağında düzeltilmişti. Revizyonda korunuyor: "beş katlamada referansla birebir aynı, 17 Mart'ta referansın altında". E5 raporu değiştirilmedi; düzeltme notu eklenip eklenmeyeceği yazarın kararı | Orta |
| C2 | E10 taslağı §10 "Conclusion validity" | "folds are deterministic, so seed variability under P2 is small" | Çoğu hücrede doğru, ancak uygun katlamalarda büyük aralıklar var: RF ALL26 20 Mart 0,194–0,625; RF M3 20 Mart 0,627–0,987; RF M5_DST 16 Mart 0,736–0,942. Uygun olmayan 17 Mart'ta da büyük (RF ALL26 0,292–0,650 vb.) | "Seed variability under P2 was small in most cells but large in three eligible cells (…)" ve bu hücrelerde ortalamanın dikkatle okunması gerektiği | Orta |
| C3 | E10 taslağı §7 (LightGBM/PortScan) | "training accuracy was ≥0.997 for every class" | En düşük değer 0,9969 (DoS, 19 Mart katlaması) | "≥0.996" | Düşük |
| C4 | E10 taslağı §7 | "Held-out PortScan recall was 0.38–0.87 within the first 25 boosting iterations" | İterasyon 25'te 15 Mart katlaması 0,373. "0,38–0,87" yalnızca iterasyon 1–10 için geçerli | "0.38–0.87 within the first 10 iterations (0.37–0.87 up to iteration 25)" | Düşük |
| C5 | E10 taslağı §6.1 (DNN) | "we reproduced the reported 0.99 … for DNN (pooled F1 0.9855 ± 0.0007; MCC 0.978)" | Pooled Acc 0,9904 ve pooled F1 0,9855 iki ondalıkta 0,99'a yuvarlanıyor; MCC 0,978 ise 0,98'e yuvarlanıyor ve makaledeki 0,99 ile eşleşmiyor (E0 raporu da "Acc/F1 üretildi; MCC 0,978" diyor) | "reproduced the reported 0.99 for pooled accuracy and F1; MCC was 0.978 (reported 0.99)" | Düşük |
| C6 | E10 taslağı §9 RQ2 ve §2 | Hedef port "is a semantically meaningful service indicator"; D'hooge 2022a yalnızca ikincil kaynaktan "metadata features" olarak anılıyor | E11'de DIMVA özeti okundu: hedef port "prime target for shortcut learning", tek başına %70–100 doğruluk ve "only meaningful within the dataset"; öneri: modele dahil edilmemeli | Hedef portun dosya/dönem dışı testteki yararı **veri kümesi içi** bir bulgu olarak sunulmalı. Başka ağlara aktarılabilirlik iddia edilmemeli. D'hooge 2022a'nın özet içeriği doğru aktarılmalı ve bulgumuzla ilişkisi tartışılmalı | **Yüksek** |
| C7 | E10 taslağı §4.1, Özet | Veri sürümü yalnızca Kaggle sayfasıyla tanımlanıyor; "the 2021 release described in the dataset paper" | Komisarek vd. 2022 (ARES) Simargl2022'yi SIMARGL2021 deneyiminden türetilmiş yeni bir veri kümesi olarak tanıtıyor (özet düzeyinde); Goldschmidt 2025 bu bağlantıyı listeliyor | "XAI-IDS cites the 2021 dataset paper (Mihailescu et al., 2021), whereas its code uses the Simargl2022 files, described as a refined, later dataset (Komisarek et al., 2022)". İçerik özet düzeyinde doğrulandı diye not edilmeli | Orta |
| C8 | E10 taslağı §1 | "To our knowledge, based on the full texts we examined, no controlled test of these fields has been reported for this dataset" | E11'de TON 2026 (arXiv sürümü) ve E-XAI incelendi: alanlar seçiliyor veya açıklanıyor, ama çıkarılıp dosya dışı test edilmiyor. Tarama sistematik değil | "In the sources we examined (Section 2), we did not find …" biçiminde kapsamı belirtilerek yazılmalı | Orta |
| C9 | E10 taslağı §2 (Sarhan) | "the effect of this choice is not itself tested" | Sarhan 2021/2022'nin yalnızca ön işleme bölümleri okundu; tüm makalede test yapılmadığı doğrulanmadı | "we did not find a test of this choice in these papers (pre-processing sections read)" | Düşük |
| C10 | E10 taslağı §2 (stabilite) | Açıklama kararlılığı yalnızca Warnecke 2020'ye bağlanıyor | E-XAI (Arreche vd. 2024b) aynı veri kümesinde SHAP/LIME kararlılığını (tekrarlı denemelerde top-k ortaklığı) ölçüyor | E-XAI'ye atıf yapılmalı; bizim katkımız protokoller ve ablasyonlar arası kararlılık olarak daraltılmalı | Orta |
| C11 | E10 taslağı §2, §9 (port ayrımı) | Kaynak/hedef port ayrımı "usually removed jointly and a priori" | Cantone 2024 Source Port'u çıkarıp Destination Port'u tutuyor (önsel) | "Ports are often removed a priori, either jointly (Sarhan et al.) or selectively (Cantone et al. remove the source port but keep the destination port)" | Orta |
| C12 | E10 taslağı Kaynakça | Ensemble-IDS yazarları, Ke 2017 yazarları ve USENIX sayfaları eksik | Bibers, Arreche, Alayed, Abdallah (2025); Ke, Meng, Finley, Wang, Chen, Ma, Ye, Liu (2017, NeurIPS 30); Arp 3971–3988; Pendlebury 729–746 | Revizyonda tamamlandı | Düşük |
| C13 | E10 taslağı §2 | Arreche 2026 TON yok (E10'da yalnızca ön baskı olarak biliniyordu) | Hakemli sürüm doğrulandı. arXiv sürümünde SIMARGL top-feature tablolarında L4_SRC_PORT ve FLOW_ID var | Motivasyona eklenmeli; tablo içeriğinin yayımlanan sürümde aynı olduğu yazar tarafından doğrulanmalı | Orta |

## 2. Kontrol edilen ve tutarlı bulunan noktalar
| Konu | Kontrol | Sonuç |
|---|---|---|
| E1 / E5–E8 adlandırması | "random split" (E1) ve "export-file/period hold-out" (E5/E7/E8) taslak boyunca tutarlı; "temporal" yalnızca olumsuzlama bağlamında | ✓ |
| E8 kaynak/hedef port sayıları | Tablo 4 ve §6.4 değerleri `results/E8/summary_tables.md` ve `random_phase_summary.md` ile birebir | ✓ |
| E9 | 11 doğrulanmış ana koşu; LGBM/19 Mart/tohum 1 başarısız; tanı değerleri dahil edilmedi; o katlamada LGBM 2 tohuma dayanıyor | ✓ |
| XAI-IDS metrikleri | Prec = Rec = F1 = mikro doğruluk; Acc = 1 − 2(1 − doğruluk)/3; makaledeki LightGBM satırıyla tutarlı (0,70 vs 0,69) | ✓ |
| Zaman alanları | Takvim zamanı olarak doğrulanmadığı §4.3 ve §10'da açık; hiçbir bölmede kullanılmadı | ✓ |
| Dosya/dönem dışı ≠ takvim-zamanı genellemesi | §5 ve §10'da açık | ✓ |
| Diğer sayılar | E10 otomatik kontrolü: 138 değerden 113 birebir, 24 doğru yuvarlama, 1 kaynak eşleme hatası (değer doğru) | ✓ |
| Yazarların betikleri | "not executed" ifadesi §5, §6.1, §9'da var | ✓ |

## 3. Uygulanan düzeltmelerin yeri
Tüm düzeltmeler (C1–C13) `reports/E11_manuscript_revision.md` içinde uygulandı. E10 taslağı ve önceki raporlar korunuyor (E11 başlangıç parmak izleri: `results/E11/pre_hashes.sha256`).
