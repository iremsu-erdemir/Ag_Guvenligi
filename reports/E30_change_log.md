# E30 — Değişiklik Günlüğü

Tarih: 19 Ekim 2026.

**Dosyalar:**
- **Yeni taslak:** `reports/E30_manuscript_revision.md` (sha256 `1203c283f4ada433dff8c9a25036929e98dc69c8c24374c3a081a81a4e54f2bb`).
- **Temel alınan taslak:** `reports/E20_manuscript_revision.md`. Değiştirilmedi; karması başta ve sonda `c41f755d…`.
- **Makine okunur değişiklik matrisi:** `results/E30/change_matrix.csv` (12 satır: bölüm, eski metin, yeni metin, gerekçe, dayanak, E29 iddia numarası).
- **Üreten betik:** `results/E30/make_e30.py`.

**Yöntem:**
- 12 tam metin eşleşmeli değişiklik. Her eski ifadenin E20'de tam olarak bir kez bulunması zorunlu tutuldu.
- Betik, E20'nin karmasını doğrulamadan çalışmaz ve var olan bir çıktının üzerine yazmayı reddeder.
- E20 ile fark: 11 satır değişti, 2 madde eklendi (diff'te 26 satır).
- Yeni deney, model eğitimi veya SHAP hesabı yapılmadı.
- Yeni sayıların hepsi E29'un mevcut SHAP kayıtlarından yaptığı yeniden analizden alındı. E20'deki hiçbir sayı değiştirilmedi.
- Kaynakça ve tablo numaraları değişmedi. Yeni kaynak eklenmedi.

**Üretim notu:**
- İlk üretimde E20'nin CRLF satır sonları yazım sırasında bozuldu (karışık CR/CRLF).
- Bu aşamada yeni oluşturulmuş iki hatalı dosya (`reports/E30_manuscript_revision.md` ve `results/E30/change_matrix.csv`) silindi. Betik CRLF'yi koruyacak şekilde düzeltilip yeniden çalıştırıldı.
- Silinen dosyaların hiçbiri E30 öncesine ait değildi; bütünlük karşılaştırmasında görünmezler.

**Sayısal kontrol:** `results/E30/numeric_check_e30.py` → `results/E30/numeric_check_E30.csv`, **28/28 PASS**.
- 22 kontrol: yeni metindeki her sayı veya aralık, E29 CSV'lerinden yeniden türetilip birebir metin olarak karşılaştırıldı (yuvarlama dahil).
- 6 kontrol: korunan E20 değerleri (0,84–0,89; 0,53–0,62; 0,93–0,96; 0,849→0,912; 0,867→0,922; 0,824) metinde duruyor; E29 doğrulamasında bu değerlerin satırları PASS.

## Değişiklikler
| # | Bölüm / paragraf | Önceki iddia | Yeni ifade (özet) | Gerekçe | Dayanak |
|---|---|---|---|---|---|
| X1 | Başlık notu | E20 notu | E30 notu: yalnızca E29 yeniden analizinden tohum bazında değerler; deney, eğitim, SHAP hesabı yok | İzlenebilirlik | Bu günlük |
| X2 | Özet, "Explanations" | "rankings were stable across seeds and similar across protocols even when performance differed strongly; attribution shares, however, differed strongly between seeds for one LightGBM model" | Kapsam (rastgele bölme ve bir katlama, üç tohum); "largely similar"; tohumlar arası τ_b 0,74–0,97; aynı tohumda protokoller arası 0,78–0,97; "Similar rankings did not imply similar attribution shares"; bir LGBM modelinde paylar ve toplam büyüklükler belirgin biçimde farklı | E29'da C1 kısmen destekleniyor: "stable/similar" aralıksız ve kapsamsızdı. **Bilimsel anlam:** iddia daraltıldı; sıra ve pay ayrımı açıkça yazıldı | E29 rapor §2, §3, §5, §6 (C1, C2) |
| X3 | §5.2 Explanations, "Measures" | Kararlılık tohum çiftleriyle; karşılaştırmalar tohum ortalamalı | + Yeniden analiz (SHAP değeri yeniden hesaplanmadı): 34 tohum çiftinin bileşimi; ortak sıfır özellikler çıkarılmış τ_b; aynı tohumlu koşul karşılaştırmaları; toplam varyasyon uzaklığı ve büyüklük oranı tanımı | Yeni değerlerin yöntemi ve niteliği (yeniden analiz) belirtilmeli | E29 ön denetim §3; rapor §1 |
| X4 | §8, "Rankings stay similar…" | "rankings were stable across seeds (pairwise Kendall τ_b, mean 0.80–0.95) and similar between P1 and P2 (τ_b 0.84–0.89)" | 24 çiftte τ_b 0,74–0,97 (koşul ortalamaları 0,80–0,95); her çiftte top-5'in en az 4'ü ortak; P1–P2 0,84–0,89 tohum ortalamalı ve aynı tohumda 0,78–0,97 | E29'da C4 ve C5 kısmen destekleniyor. "Stable" yerine çift bazında aralık. **Bilimsel anlam:** aralık genişledi | E29 rapor §2, §5 |
| X4b | §8, yeni madde "Features with zero importance" | — | Dört özellik her kayıtta tam sıfır; bağlar τ_b'yi yükseltiyor; bunlar çıkarılınca τ_b her çiftte düşük (0,01–0,10, ortalama 0,042; aralık 0,65–0,96); düşük değerler karşılaştırılan özellik kümesini yansıtıyor, tek başına daha az kararlı model kanıtı değil | E29 S1. Ölçüt sınırlılığı; aşırı yorum engellendi | E29 rapor §2; `seedwise_similarity.csv` |
| X5 | §8, "Model dependence" | "(τ_b 0.53–0.62, on seed-averaged importances)" | + "0.48–0.65 for the same seed, ALL26 and M4" | E29'da C6 destekleniyor. Tutarlılık için tohum bazında aralık eklendi | E29 rapor §5 |
| X6 | §8, RF (M5_SRC vs. M4) | "changed little (τ_b 0.93–0.96)" | + "on seed-averaged importances; 0.88–0.96 for the same seed" | E29'da C7 kısmen destekleniyor (tohum 1 daha düşük) | E29 rapor §5 |
| X7 | §8, "P1–P2 agreement after removal" | 0,849→0,912; 0,867→0,922 | + artış her tohumda ayrı ayrı da var (RF 3/3; LGBM mevcut 2 tohumun ikisinde) | E29'da C9 destekleniyor | E29 rapor §5; `e20_claim_values.csv` |
| X8 | §8, "Rank measures can hide concentration" | τ_b = 0,824 (tohum 0 ve 2) | + "(0.84 and 0.80 for each seed)" | E29'da C10 destekleniyor | `seedmatched_cross_condition.csv` |
| X8b | §8, yeni madde "The same holds between seeds" | — | LGBM M4 fold 19 Mart: tohum 1 ile tohum 0 ve 2 arasında τ_b 0,87 ve 0,86; pay vektörleri arasındaki uzaklık iki çiftte de 0,86; büyüklük oranları 213 ve 93. Tohum 0 ile 2 arasında oran 2,3, uzaklık 0,08. Diğer 31 çiftte uzaklık ≤ 0,11, büyüklük farkı ≤ %4. Neden bilinmiyor; modeller yeniden eğitilmedi | E29 §3: sıra benzerliği pay benzerliği değildir. Değerler E29 tanımlarına ve ilgili tohum çiftlerine bağlandı. Neden çıkarımı yapılmadı | E29 rapor §3; `seedwise_share_comparison.csv` |
| X9 | §9 RQ4 | "Attribution rankings can be stable without being evidence of transfer, and stable rankings coexisted with seed-dependent attribution shares…" | "similar" (iki yerde); "strongly seed-dependent"; + "Rank agreement and share agreement therefore need to be reported separately." | X2/X4 ile terim tutarlılığı. Sıra ve pay ayrımı. **Bilimsel anlam:** "stable" iddiası "similar"a daraltıldı | E29 rapor §6 (C12), §7 |
| X10 | §10 İç geçerlilik, SHAP | "…neither choice was varied." | + τ_b, her kayıtta sıfır olan dört özellik nedeniyle yükseliyor | Ölçüt sınırlılığı | E29 rapor §2, §8 |
| X11 | §10 Dış geçerlilik, SHAP kapsamı | "SHAP results cover one fold." | Rastgele bölme ve bir katlama (19 Mart), üç tohum (0–2); LGBM M5_SRC fold'da iki tohum; tohum bazındaki karşılaştırmalar bu kayıtların yeniden analizi | E29 kapsamı | E29 rapor §4, §8 |
| X12 | Türkçe Özet, "Açıklamalar" | Sıralar kararlı ve benzer | X2'nin Türkçe karşılığı (0,74–0,97; 0,78–0,97; sıra ve pay ayrımı) | X2 ile tutarlılık | Aynı |

## Değiştirilmeyenler (bilinçli)
- **Özetin ikinci cümlesi ve RQ4'ün ilk cümlesi:** "global attribution shares did not anticipate the effect of removing a feature group" / "global SHAP shares and rank stability did not indicate how much performance would change". E29 başarım ilişkisini sınamadı (C13: doğrulanamıyor). E29'a dayanarak ne güçlendirildi ne zayıflatıldı; dayanakları E6 ve E5/E7 kayıtları (E26 C28–C29).
- **§8 LightGBM M4 maddesi (0,807 / 0,184 vb.):** E29'da destekleniyor (C8); değişmedi.
- **"Failed run" ve "Interpretation" paragrafları:** Değişmedi.
- **Sonuç bölümü:** SHAP iddiası içermiyor; değişmedi.
- **Diğerleri:** SHAP dışı bölümler, tablolar, kaynakça, yer tutucular, E0/E1–E9 ayrımı.
- **E27/E28 tek hücre yeniden üretimleri:** Taslağa eklenmedi. Bu aşamanın talimatı yalnızca E29 bulgularını kapsıyor. Ekleme kararı `reports/E30_remaining_issues.md` dosyasında.
