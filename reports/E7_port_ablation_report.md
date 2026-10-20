# E7 Raporu — Port Alanlarının Ablasyonu

Tarih: 18 Ekim 2026 · Yazarların betikleri **çalıştırılmadı** · Test verisi eğitim, ayar, model seçimi veya erken durdurma için **kullanılmadı** · Dosya/dönem dışı değerlendirme takvim-zamanı genellemesi **değildir**.

İncelenen önceki raporlar: `E0_report.md`, `E1_report.md`, `E5_report.md`, `error_analysis_report.md`, `E3_E6_report.md`.

## 1. Plan, dosyalar ve ayarlar
| | |
|---|---|
| Amaç | Dört alana (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID) ek olarak port alanları çıkarıldığında rastgele bölme ve dosya/dönem dışı değerlendirmede ne değiştiğini ölçmek |
| Port sütunları (doğrulandı) | `L4_SRC_PORT`, `L4_DST_PORT`. Kaynaklar: parquet şeması, ham CSV başlığı (`results/code_audit/repo_column_audit.json`), `configs/e1.json` ve `configs/e5.json`. Adında "PORT" geçen başka sütun yok |
| Koşullar | **ALL26** (26 özellik) · **ALL26_M4** (22; dört alan çıkarılmış) · **ALL26_M6** (20; M4 + iki port alanı çıkarılmış) |
| Protokoller | E1 rastgele 70/30 (tabakalı, tohum 0–4) ve E5 dosya/dönem dışı (6 katlama, uygunluk: üç sınıfın her biri testte ≥ 100) |
| Değişmeyenler | Veri (`dedup_v1`, `SAMPLE_U < 0,01`, 243.743 satır), tohumlar, bölmeler, katlamalar, uygunluk kuralı, RF (50 ağaç, derinlik 10) ve LightGBM (varsayılan) ayarları, MinMax + `RandomOverSampler('not majority')` yalnızca eğitimde, doğal test dağılımı, metrikler. E1 ve E5 kod yolları değiştirilmeden kullanıldı |
| Yeni dosyalar | `configs/e7.json` (`e5.json`'dan programatik türetildi; ALL26/M4 listeleri birebir kopya) · `results/E7/random/runs.jsonl` · `results/E7/fold/runs.jsonl` + `folds.json` · `results/E7/{reproduction_check.json, random_per_seed.csv, fold_per_run.csv, paired_diffs.csv, summary_tables.md}` · `src/xai_ids_audit/e7_summarize.py` · bu rapor · günlükler `results/logs/e7_*.log` |
| Değiştirilen tek mevcut dosya | `src/xai_ids_audit/e5_pipeline.py`. `folds.json` artık `--out` ile verilen dosyanın yanına yazılıyor. Önceden yol sabitti ve E7 çalıştırması `results/E5/folds.json`'ın üzerine yazacaktı. Varsayılan `--out` değişmediği için E5 davranışı aynı |
| Koşu sayısı ve süre | Rastgele bölme 30 koşu (duvar saati 303 s; fit+tahmin toplamı 140 s). Dosya/dönem dışı 180 koşu (1.275 s; 1.109 s). Hata kaydı yok (`Traceback` = 0); iki süreç de `exit=0` |
| Kaynak | Disk başlangıçta 1,4 GB boş; yeni çıktılar < 5 MB. Büyük ara dosya üretilmedi |

## 2. Güvenlik ve yeniden üretim kontrolleri
- **Mevcut sonuçlar korundu.** E7 öncesinde alınan SHA-256 parmak izleri E7 sonrasında karşılaştırıldı: `results/E1/runs.jsonl`, `results/E5/runs.jsonl`, `results/E5/folds.json`, `configs/e1.json`, `configs/e5.json` → **5/5 OK**. Önceki raporlar değiştirilmedi.
- **Protokol aynı.** E7'de yeniden koşulan ALL26 ve ALL26_M4 koşulları kayıtlı sonuçları karışıklık matrisi düzeyinde **birebir** yeniden üretti: rastgele bölmede 20/20, dosya/dönem dışında 120/120. Katlama tanımları E5 ile aynı (test satır karmaları ve uygunluk eşit).
- **Sızıntı kontrolleri.** E1/E5 kodundaki otomatik `assert`'ler her koşuda çalıştı: eğitim-test kesişimi yok, kaynak dosyalar ayrık, ölçekleyici yalnızca eğitimde fit, test dağılımı değişmemiş.
- **Test verisi kullanılmadı.** Hiperparametre, iterasyon sayısı veya model seçimi yapılmadı. Yeni koşul önceden tanımlandı ve sonuçlara bakılarak değiştirilmedi.

## 3. Rastgele bölme (E1 protokolü): ortalama [min–max], 5 tohum
| Model | Koşul | Macro-F1 | R DoS | R Normal | R PortScan | P PortScan |
|---|---|---|---|---|---|---|
| RF | ALL26 | 0,9991 [0,999–0,999] | 1,0000 | 0,9990 | 0,9996 | 0,9965 |
| RF | ALL26_M4 | 0,9977 [0,998–0,998] | 0,9999 | 0,9971 | 0,9997 | 0,9902 |
| RF | **ALL26_M6** | **0,9916** [0,991–0,992] | 0,9999 | **0,9881** | 0,9997 | 0,9810 |
| LGBM | ALL26 | 0,9997 [1,000–1,000] | 1,0000 | 0,9998 | 0,9995 | 0,9994 |
| LGBM | ALL26_M4 | 0,9995 [0,999–1,000] | 0,9999 | 0,9996 | 0,9995 | 0,9986 |
| LGBM | **ALL26_M6** | **0,9916** [0,991–0,992] | 1,0000 | **0,9881** | 0,9998 | 0,9810 |

Tohum bazında macro-F1 değerleri ve sınıf bazlı F1: `summary_tables.md` R1–R1b.
Karışıklık matrisi (5 tohum toplamı, LGBM M6): Normal → DoS 1.480, Normal → PortScan 1.211 (M4'te 16 ve 85).

## 4. Dosya/dönem dışı (E5 protokolü)

### 4.1 Uygun 4 katlama: macro-F1* (5 tohum ortalaması [min–max])
| Model | Koşul | 03-15 | 03-16 | 03-19 | 03-20 | 4 katlama ort. |
|---|---|---|---|---|---|---|
| RF | ALL26 | 0,2021 [0,202–0,202] | 0,2075 [0,207–0,207] | 0,6257 [0,626–0,626] | 0,4524 [0,194–0,625] | 0,372 |
| RF | ALL26_M4 | 0,6598 [0,660–0,660] | 0,9934 [0,991–0,994] | 0,8681 [0,868–0,868] | 0,9967 [0,997–0,997] | 0,880 |
| RF | **ALL26_M6** | 0,6585 [0,659–0,659] | 0,9410 [0,941–0,941] | 0,9901 [0,990–0,990] | 0,9885 [0,988–0,988] | **0,895** |
| LGBM | ALL26 | 0,2021 | 0,2075 | 0,6257 | 0,6252 | 0,415 |
| LGBM | ALL26_M4 | 0,2067 [0,202–0,222] | 0,5317 [0,531–0,532] | 0,6256 [0,625–0,626] | 0,6277 [0,626–0,630] | 0,498 |
| LGBM | **ALL26_M6** | 0,6585 [0,658–0,658] | 0,9410 [0,941–0,941] | 0,9901 [0,990–0,990] | 0,9885 [0,988–0,988] | **0,895** |

### 4.2 PortScan recall ve DoS recall (uygun katlamalar)
| Model | Koşul | PortScan recall: 03-15 / 03-16 / 03-19 / 03-20 | DoS recall: 03-15 / 03-16 / 03-19 / 03-20 |
|---|---|---|---|
| RF | ALL26 | 0 / 0 / 0 / 0 | 0 / 0 / 1,00 / 0,57 [0–1] |
| RF | ALL26_M4 | 1,000 / 0,998 / **0,511** / 1,000 | **0** / 1 / 1 / 1 |
| RF | ALL26_M6 | 1,000 / 1,000 / **0,999** / 1,000 | **0** / 1 / 1 / 1 |
| LGBM | ALL26 | 0 / 0 / 0 / 0 | 0 / 0 / 1 / 1 |
| LGBM | ALL26_M4 | **0,006 / 0,001 / 0,001 / 0,004** | 0 / 1 / 0,998 / 0,999 |
| LGBM | ALL26_M6 | **1,000 / 1,000 / 0,999 / 1,000** | **0** / 1 / 1 / 1 |

### 4.3 Uygun olmayan katlamalar (ayrı raporlanır, ana özete dahil değil)
- **03-18:** PortScan testte yok. PortScan metrikleri **NA**; macro-F1* yalnızca 2 sınıf üzerinden. M6'da macro-F1* 0,990 (M4: 0,999), Normal recall 0,987 (M4: 0,997).
- **03-17:** PortScan n = 2; recall değerleri güvenilir tahmin değildir. M6'da DoS ve Normal recall değerleri 1,000 / 0,9915.
- Altı katlamanın tamamı (P/R/F1, NA'lar dahil): `summary_tables.md` F2. Karışıklık matrisleri: C.

## 5. Eşleştirilmiş farklar (aynı satırlar, aynı tohum)
**Port alanlarını çıkarmanın etkisi (M6 − M4):**

| Model | Metrik | Rastgele bölme (5 tohum) | Dosya/dönem dışı, katlama başına (5 tohum ort.; işaret) |
|---|---|---|---|
| RF | Δ macro-F1 | **−0,0061** [−0,0063, −0,0060] (0+/5−) | 03-15 −0,001 (0/5) · 03-16 **−0,052** (0/5) · 03-19 **+0,122** (5/0) · 03-20 −0,008 (0/5) |
| RF | Δ R PortScan | +0,0000 | +0,000 · +0,002 · **+0,488** · +0,000 |
| RF | Δ R DoS | 0 | 0 · 0 · 0 · 0 |
| LGBM | Δ macro-F1 | **−0,0080** [−0,0082, −0,0077] (0+/5−) | 03-15 **+0,452** · 03-16 **+0,409** · 03-19 **+0,365** · 03-20 **+0,361** (hepsi 5/0) |
| LGBM | Δ R PortScan | +0,0003 | +0,993 · +0,999 · +0,999 · +0,996 |
| LGBM | Δ R DoS | +0,0001 | 0 · 0 · +0,002 · +0,001 |

M6 − ALL26 ve M4 − ALL26 farklarının tamamı: `summary_tables.md` P; tohum bazında değerler: `paired_diffs.csv`.

## 6. Bulgular (gözlem düzeyinde)
1. **Port alanlarını çıkarmak iki protokolde farklı etki gösterdi.**
   - Rastgele bölmede iki modelde de küçük ama 5/5 tohumda tutarlı bir **düşüş** var (macro-F1 −0,006 / −0,008). Kaynağı Normal recall'daki azalma (0,997–1,000 → 0,988): Normal akışların bir kısmı DoS veya PortScan olarak tahmin ediliyor.
   - Dosya/dönem dışında LightGBM'de dört uygun katlamanın hepsinde büyük ve tutarlı bir **artış** var (+0,36 … +0,45).
   - RF'de dosya/dönem dışı etki karışık: 03-19'da +0,12 (PortScan recall 0,51 → 1,00), 03-16'da −0,05, diğer iki katlamada küçük düşüşler.
2. **LightGBM'in PortScan davranışı.** Port alanları modeldeyken (ALL26, M4) LightGBM dosya/dönem dışı testte PortScan'i neredeyse hiç tanımıyordu (recall ≤ 0,006). Port alanları çıkarılınca dört uygun katlamada recall 0,999–1,000. Bu, hata analizindeki gözlemlerle (kazancın L4_SRC_PORT'ta yoğunlaşması, PortScan'de L4_SRC_PORT'un dönemler arası KS 0,50–0,58 kayması) **tutarlıdır**. Ancak bu deney iki port alanını birlikte çıkardığı için etkinin hangi alandan geldiğini ayırmıyor.
3. **RF ve LightGBM M6'da neredeyse aynı sonuca yakınsıyor.** Dosya/dönem dışında M6 macro-F1* değerleri iki modelde katlama bazında aynı (0,6585 / 0,9410 / 0,9901 / 0,9885; 4 katlama ort. 0,895). Rastgele bölmede de ikisi 0,9916. M6 özellik kümesi sınıfları iki modelde benzer biçimde ayırıyor.
4. **Ports'un çıkarılmasının bedeli: Normal–saldırı ayrımı.** M6'da Normal recall rastgele bölmede 0,988, dosya/dönem dışında 0,977–0,992; 03-16'da DoS precision 0,97 → 0,71 (Normal → DoS 445 satır). Port alanları, özellikle hizmet portu bilgisini taşıyan L4_DST_PORT, Normal trafiği saldırıdan ayırmada da bilgi taşıyor görünüyor.
5. **03-15 DoS hiçbir koşulda tanınmıyor** (recall 0 tüm koşul ve modellerde). Bu hata port alanlarıyla ilişkili görünmüyor. Hata analizindeki profil farkıyla (eğitimde temsil edilmeyen tamamlanmış TCP oturumları) uyumlu.
6. **Uyarı.** Port alanlarının önemi veya çıkarılmalarının etkisi **veri sızıntısı olarak nitelendirilmedi**. L4_DST_PORT hizmet bilgisi taşıyan, alan bilgisiyle anlamlı bir özelliktir. L4_SRC_PORT çoğunlukla geçici (ephemeral) bir değerdir ve dönemler arası kayması gösterilmiştir. Bulgular, bu alanların bir kısmının oturuma özgü bilgi taşıyabileceği açıklamasıyla uyumludur; nedensellik kanıtlanmamıştır.

## 7. Önceki raporlarla ilişki
- **E1:** ALL26 ve M4 sayıları E1 ile birebir aynı. Yeni bilgi: rastgele bölmede ilk kez portların çıkarılması tutarlı bir düşüş veriyor (dört alanın çıkarılmasında RF −0,0014, LGBM ≈ 0 idi).
- **E5:** ALL26 ve M4 sayıları E5 ile birebir aynı. M6, LightGBM'in E5'te gözlenen PortScan başarısızlığını ortadan kaldırıyor ve RF'nin 03-19'daki PortScan hatasını gideriyor.
- **Hata analizi / E3-E6:** Port grubunun LightGBM'deki yüksek SHAP payı (%16–27) ve L4_SRC_PORT kayması, bu deneyde portların dosya/dönem dışı başarımla güçlü ilişkisiyle örtüşüyor. SHAP payı tek başına bu etkiyi öngörmüyordu: rastgele bölmede port çıkarımı başarımı düşürüyor, dosya/dönem dışında artırıyor.

## 8. Sınırlılıklar
- **İki port alanı birlikte çıkarıldı.** L4_SRC_PORT ve L4_DST_PORT'un ayrı katkıları bilinmiyor.
- **Sınırlı katlama:** yalnızca 4 uygun katlama; katlamalar arası varyans büyük; 03-17 PortScan n = 2, 03-18 PortScan yok.
- **Kapsam:** %1 örneklem; tek hiperparametre seti (varsayılan LightGBM, E0 RF ayarları); DNN yok. LightGBM'deki iyileşme varsayılan ayarlara özgü olabilir.
- **Tohum varyansı:** Dosya/dönem dışında katlamalar deterministik; tohum yalnızca model ve oversampling rastgeleliğini değiştiriyor. Bu yüzden tohum aralıkları dar, asıl belirsizlik katlamalar arası.
- **Zaman:** Bu sonuçlar takvim-zamanı genellemesi olarak yorumlanmamalı.

## 9. Araştırma soruları ve sonraki adım
- **RQ3:** Genişletildi. Dört alan ve port alanlarının ayrı ayrı çıkarılma etkileri iki protokolde ölçüldü.
- **RQ4:** Dosya/dönem dışı test için güçlendirildi. Dört alan + port alanları çıkarıldığında iki modelde de 4 katlama ortalaması 0,895. Kalan ana hata kaynakları 03-15 DoS profili ve Normal precision/recall dengesi. Zamansal genelleme hâlâ cevaplanmadı.
- **Önerilen (onay gerektiren) ek deneyler:**
  1. Port alanlarını ayrı ayrı çıkaran iki koşul (M4 − L4_SRC_PORT ve M4 − L4_DST_PORT), aynı protokollerle.
  2. M6 için SHAP / E6 karşılaştırması (önem dağılımının nereye kaydığı).
  3. Özgünlük ifadesi, literatür tam metin karşılaştırmasından sonra yazılmalı; henüz kesinleştirilmedi.
