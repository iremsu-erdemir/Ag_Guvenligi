# E12 — Gönderim Öncesi Son Bilimsel Denetim

Tarih: 18 Ekim 2026 · Denetlenen: `reports/E11_manuscript_revision.md` (436 satır; satır numaraları bu dosyaya göre).

**Bu aşamada yapılmayanlar:**
- Yeni model eğitilmedi; yeni deney yapılmadı; veri toplanmadı.
- E1–E9 yeniden çalıştırılmadı.
- Mevcut sonuçlar, raporlar, E10/E11 dosyaları ve taslak değiştirilmedi (bkz. §6).

Tüm öneriler bu raporda **eski metin → önerilen metin** biçiminde verilmiştir; taslağa uygulanmamıştır.

**Ayrıntılı çıktılar:**
- `results/E12/numeric_claim_check.csv`: sayısal iddia tablosu.
- `results/E12/numeric_check.py`: tabloyu üreten salt okuma betiği; kayıtlı sonuç dosyalarını okur, model eğitmez.
- `results/E12/citation_verification.md`: atıf denetimi.
- `results/E12/unresolved_author_checks.md`: açık kontroller.

---

## 1. Sayısal iddia doğrulaması

### 1.1 Kapsam ve yöntem
- Taslaktaki **151 sayısal iddia** kayıtlı kaynaklardan yeniden hesaplandı veya birebir okundu: Özet, §4.1–4.3, §6.1–6.4, §7, §8 ve Türkçe özetteki aynı değerler.
- Kaynak dosyalar:
  - E3 veri denetimi JSON'ları;
  - E0 `runs.jsonl`;
  - E1 `per_seed.csv`;
  - E5 `per_run.csv`;
  - E7/E8 `per_run_*.csv` ve karışıklık matrisleri;
  - hata analizi JSON/CSV;
  - E6 SHAP `npz` dosyaları;
  - E9 `shap_runs.jsonl`, `rank_similarity.csv` ve tanı JSON'u;
  - XAI-IDS metni.
- SHAP payları E6 `npz` dosyalarından yeniden hesaplandı.
- Her satırda taslak satır numarası, beklenen değer, yeniden hesaplanan değer, kaynak ve durum var.

**Sonuç:**

| Durum | Sayı |
|---|---|
| doğrulandı | 144 |
| yuvarlama farkı | 3 |
| tutarsız | 3 |
| doğrulanamadı | 1 |

Kullanıcının istediği kontrol başlıklarının tümü doğrulandı:
- **E1:** Tablo 2, ALL26−M4 farkı, tek alan aralıkları, hata analizi.
- **E5 dört katlama ortalaması:** Tablo 3; bir yuvarlama farkı aşağıda.
- **17 Mart düzeltmesi:** 0,18–0,23 < 0,29; tek sınıf olmadığı doğru.
- **E7/E8 port sonuçları:** Tablo 4; karışıklık sayıları 618→1.208, 85→1.208, 38→1.478, 16→1.487; LightGBM PortScan recall değerleri.
- **E6/E9 SHAP:** 11 doğrulanmış koşu; başarısız koşu fold/LGBM/tohum 1; tanıda 0/2.700 hücre, en büyük fark 2·10⁻⁷.
- **RF ve LightGBM sıralama uyumu:** τ_b 0,53–0,62.
- **DNN MCC:** 0,978.
- **Eğitim doğruluğu:** en düşük 0,9969 ≥ 0,996.
- **İterasyonlar:** ilk 10 iterasyonda 0,38–0,87; 25'e kadar 0,37–0,87; 100'de ≈0,001.

### 1.2 Doğrulanamayan veya farklı çıkan iddialar
| ID | Taslak (satır) | Taslaktaki | Kaynaktaki | Durum | Önerilen düzeltme |
|---|---|---|---|---|---|
| E0h | §4.2 l.116; §6.1 l.199 | "Data used in our experiments … 243,743 rows" | E0 yeniden üretimi tekilleştirilmemiş **301.472** satırlık %1 örneklemi kullandı (`results/E0/runs.jsonl: sample_rows`) | **tutarsız** | Bkz. M2 |
| D21 | §4.3 l.129 | "the daily minima of the DoS files differ by about 86,400 s" | Ardışık farklar: 76.668 / 86.400 / 86.399 / 86.400 / 86.401 s | **tutarsız** | "…the minima of four of the five consecutive DoS file pairs differ by 86,399–86,401 s" |
| D22 | §4.3 l.135; §9 l.328 | "attacks occur in fixed daily windows (about 09:00–12:00 UTC for DoS, about 08:20–10:55 UTC for PortScan)" | DoS: 15 Mart 11:42–11:58, 16 Mart 09:00–09:04, diğer günler 09:00–12:00. PortScan: 15 Mart 08:00–08:19, 16 Mart 08:20–09:04, diğer günler ≈08:30–10:55 | **tutarsız** | Bkz. M5 |
| P2m_RF_M4 | Özet l.21; Tablo 3 l.238; Tablo 4 l.274; Türkçe özet l.427 | 0.880 | Dört katlama ortalaması 0,87948 (özet tablolarında 0,8795) | yuvarlama farkı | 0.879 (veya 0.8795); dört yerde birlikte değişmeli |
| P2i | §6.3 l.260 | "+0.37 to +0.46" | En küçük kazanç +0,3648 (20 Mart) | yuvarlama farkı | "+0.36 to +0.46" |
| S19 | §8 l.315 | "all others ≤0.004" | En büyük kalan pay 0,0043 | yuvarlama farkı | "all others <0.005" |
| X13 | §7 l.302 | "No training DoS has this profile" | Saklanan kontrol, 15 Mart DoS vektörlerini eğitim *Normal* vektörleriyle karşılaştırıyor (eşleşme 0). Eğitim DoS'u ile farklılık KS = 1,0 bulgusuna dayanıyor | doğrulanamadı | "Their profile does not occur among DoS rows of the other eligible periods (KS = 1.0 on six features)" |

**Doğrulanan ancak ifade düzeltmesi önerilen değerler:**
- X12 (l.300): Kaynakta medyan P(Normal) saklanıyor. "with P(Normal) = 1.0" yerine "with median P(Normal) = 1.0" yazılmalı.
- S20 (l.185): 267/272 toplam satır sayısıdır. Bu alt kümeler tam sınıf dengeli değildir. §10 l.351'deki "class-balanced" ifadesi tohum 0 ve P2 için geçerlidir.

---

## 2. Yöntem ve yorum denetimi

### 2.1 İstenen 12 ayrım
| # | Ayrım | Durum | Taslaktaki yer ve sorun | Önerilen düzeltme |
|---|---|---|---|---|
| 1 | Rastgele bölme ile dosya/dönem dışı değerlendirmenin ayrılması | **Kısmen.** P1 ve P2 ayrı tanımlı (§5), tablolar ayrı | **Özet l.20:** "Each counter- or time-like field (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP) alone reached … under a random split. When an entire export file/period was held out, these models were no better than a class-prior baseline." P2'de yalnızca THREE ve FS test edildi (`results/E5/per_run.csv`); LS-only ve TFE-only P2'de çalıştırılmadı. Türkçe özet l.426'da aynı sorun var | Bkz. M3 |
| 2 | Dosya/dönem dışı sonuçların takvimsel genelleme olarak sunulmaması | **Tamam** | l.27, l.172, l.354. "temporal" yalnızca olumsuzlama bağlamında geçiyor; "future work" maddesi (l.374) geçerli bir koşul olarak sunuluyor | — |
| 3 | FIRST/LAST_SWITCHED'ın takvim zamanı kabul edilmemesi | **Kısmen.** §4.3 açık (l.129–130) | **§9 l.327–329:** "consistent with the documented data-generation process: attacks in fixed daily windows" ifadesi doğrulanmamış epoch yorumuna dayanıyor ama "documented" diyor ve epoch koşulunu tekrarlamıyor. Ayrıca pencereler sabit değil (D22) | Bkz. M5 |
| 4 | TOTAL_FLOWS_EXP = FLOW_ID eşitliğinin sızıntı iddiasına dönüştürülmemesi | **Tamam** | l.121–124 betimsel; l.332 "do not establish leakage"; l.368 | — |
| 5 | Port bulgularının veri kümesi ve deney koşullarıyla sınırlanması | **Büyük ölçüde tamam** | l.287, l.340 açık. **Sonuç l.371:** "Removing them while keeping the destination port gave the best file-out results for both models in our setting." Öneri gibi okunabilir | "…gave the highest mean file-out macro-F1 among the tested conditions for both models; this is a within-dataset observation and not a recommendation to retain the destination port, a known shortcut candidate (D'hooge et al., 2022a)." |
| 6 | SHAP sıralama kararlılığının performans genellemesiyle karıştırılmaması | **Tamam**, kapsam notu eksik | l.308, l.342 açık. **Özet l.25:** "Global attribution shares did not anticipate the effect of removing a feature group." Kanıt tek katlama ve 2–3 tohum | "…did not anticipate the effect of removing a feature group in the one hold-out fold examined." |
| 7 | SHAP'in nedensel kanıt olarak sunulmaması | **Tamam** | l.297, l.324, l.285 ("is associated with") | — |
| 8 | XAI-IDS metriklerinin standart metriklerle doğrudan karşılaştırılmaması | **Tamam** | l.195–197 açık; Tablo 2–4 yalnızca standart metrik içeriyor; §6.1'de yalnızca "pooled" değerler karşılaştırılıyor | — |
| 9 | Yazar kodunun çalıştırıldığı izleniminin verilmemesi | **Kısmen.** l.88, l.189, l.344 açık | **§6.1 l.207:** "`DNN_final.py` raises a KeyError as published." Bu ifade betiğin çalıştırıldığını ima ediyor; oysa bulgu statik okumaya dayanıyor (`docs/code_audit.md` l.36) | "`DNN_final.py` would raise a KeyError as published: it uses `df['PROTOCOL_MAP']`, which is not among the columns it reads (static code reading; the script was not executed)." |
| 10 | Başarısız E9 koşusunun çıkarıldığının belirtilmesi | **Tamam** | l.319–322, l.351 | — |
| 11 | Dört katlama ortalamasının altı katlamayı temsil ediyormuş gibi sunulmaması | **Kısmen.** Tablo 3 ("Mean of 4"), Özet l.21 ve §5 l.174 açık | **Tablo 4 başlığı l.272:** "File-out mean macro-F1" ve "Normal false-alarm rate (file-out mean)" ifadelerinde dört uygun katlama belirtilmiyor. **Özet l.22:** "raised LightGBM's mean" ifadesinde de belirtilmiyor (önceki maddeden çıkarılabilir) | Tablo 4: "File-out mean over the four eligible folds (15, 16, 19, 20 March)". Özet l.22: "…LightGBM's four-fold mean…" |
| 12 | Sonuçların veri sürümü ve deney düzeniyle sınırlı olduğunun açık olması | **Tamam** | l.27, l.48, l.357–360, l.371. Başlık "RoEduNet-SIMARGL Data" diyor; veri sürümü (Simargl2022) başlıkta yok | §4 başlık önerisine bakınız |

### 2.2 Ek yöntem ve yorum sorunları (M1–M10)
**M1. Ön işleme iddiası E0'ı kapsamıyor (önem: yüksek).**
- **§5 l.165, eski:** "MinMax scaling and random oversampling of the minority classes were fitted on training data only; test sets keep their natural class distribution."
- **Sorun:** Bu ifade E1–E9 için doğru. Ancak §6.1'deki E0 yeniden üretimi, kodun sırasını izleyerek ölçeklemeyi tüm veride yaptı ve test kümesine de oversampling uyguladı (`configs/e0.json` → `variants.R.description`). §6.1 yalnızca "pipeline order of the code" diyor.
- **Öneri (§5'e ek paragraf):** "*Reproduction protocol (Section 6.1 only).* To reproduce the published figures, we re-implemented the order of operations in the XAI-IDS scripts: scaling by the maximum absolute value on the full sample, removal of duplicate rows, an unstratified split with the scripts' train sizes, random oversampling of training **and test** sets, and the pooled metrics. This protocol is used only in Section 6.1; all other experiments use the protocol described above."

**M2. Veri tanımı E0'ı kapsamıyor (önem: yüksek).**
- **§4.2 l.116, eski:** "Data used in our experiments. A fixed, nested per-row Bernoulli sample … followed by removal of the duplicate rows. This gives 243,743 rows"
- **Öneri:** "Data used in Sections 6.2–8. … This gives 243,743 rows (…). The reproduction in Section 6.1 used the same 1% Bernoulli sample before record-level de-duplication (301,472 rows), to which the scripts' own `drop_duplicates` step was applied."

**M3. Tek alanların P2 sonucunun aşırı genellenmesi (önem: yüksek).**
- **Özet l.20, eski:** "When an entire export file/period was held out, these models were no better than a class-prior baseline."
- **Öneri:** "When an entire export file/period was held out, models using the three fields together or FIRST_SWITCHED alone were no better than a class-prior baseline."
- **Türkçe özet l.426, eski:** "…ancak bir dışa aktarma dosyası/dönemi tümüyle dışarıda bırakıldığında sınıf öncelikli referans modelden daha iyi sonuç vermemiştir."
- **Türkçe öneri:** "…ancak bir dışa aktarma dosyası/dönemi tümüyle dışarıda bırakıldığında, üç alanı birlikte veya yalnızca FIRST_SWITCHED'ı kullanan modeller sınıf önseli (class-prior) referans modelinden daha iyi sonuç vermemiştir."
- **Aynı sorun:** §9 l.327: "models using only these fields" → "models using the three fields or FIRST_SWITCHED alone".

**M4. "En güçlü trafik özelliği" ifadesi test edilmedi (önem: orta).**
- **§6.2 l.228, eski:** "Each counter/time field alone exceeded the strongest single traffic feature (flow duration) by 0.14–0.16 macro-F1."
- **Sorun:** Flow duration, K-best sıralamasında 1. olduğu için kontrol olarak seçildi (`docs/E1_design.md` l.31). Diğer tek trafik özellikleri test edilmedi.
- **Öneri:** "…exceeded the top-ranked K-best traffic feature (flow duration), used as a single-feature control, by 0.14–0.16 macro-F1."

**M5. "Sabit günlük pencereler" ve "documented" ifadeleri (önem: orta).**
- **§4.3 l.135, eski:** "Under the unvalidated epoch reading, attacks occur in fixed daily windows (about 09:00–12:00 UTC for DoS, about 08:20–10:55 UTC for PortScan)."
- **Öneri:** "Under the unvalidated epoch reading, attacks occur within about 08:00–12:00 UTC on every day, with day-specific start times and durations (e.g., DoS 09:00–12:00 UTC on 17–20 March, but 11:42–11:58 on 15 March and 09:00–09:04 on 16 March)."
- **§9 l.327–330, eski:** "This is consistent with the documented data-generation process: attacks in fixed daily windows; single-class files; a monotone exporter counter."
- **Öneri:** "This is consistent with the data-generation properties described in Section 4.3: single-class files, a monotone exporter counter and, under the unvalidated epoch reading, attacks confined to daily morning windows."

**M6. DoS günlük minimumları (önem: düşük).** D21'e bakınız.

**M7. 15 Mart DoS profili kanıtı (önem: düşük).** X13'e bakınız. l.302'deki "and the error persisted in every feature condition" ifadesi doğrudur: `results/E5/per_class_by_fold.csv` ve `results/E8/per_run_fold.csv` dosyalarında 15 Mart DoS recall değeri RF ve LightGBM'in tüm koşullarında (ALL26, M3, M4, M5_SRC, M5_DST, M6, THREE, FS) 0,0. İlk cümle değiştirilmeli.

**M8. Hedef port ve Normal↔DoS karışması (önem: düşük).**
- **§9 l.338, eski:** "the destination port reduced Normal↔DoS confusion under both protocols."
- **Kontrol:** Yalnızca Normal→DoS yönü kontrol edildi.
  - P1: RF 38→1.478, LightGBM 16→1.487.
  - P2 (dört katlama × beş tohum): RF 73→2.180, LightGBM 103→2.238.
- **Öneri:** "removing the destination port increased Normal→DoS errors under both protocols."

**M9. Açıklama örnekleminin sınıf dengesi (önem: düşük).**
- **§10 l.351, eski:** "the explanation sample is class-balanced"
- **Öneri:** "the explanation sample is class-balanced (300 rows per class; for random-split seeds 1–2, the 267/272 rows not used for training)"

**M10. Bölüm başlıklarında katkıların karışması (önem: orta).** §4'e bakınız.

---

## 3. Atıf ve kaynakça denetimi (özet)
Ayrıntı: `results/E12/citation_verification.md`.

- **Künye:** 28 giriş incelendi.
  - 20 giriş yerel Crossref kaydıyla yıl/cilt/sayfa düzeyinde birebir uyuşuyor.
  - 7 giriş kısmen doğrulandı: sayfa veya yazar bilgisi yerelde yok.
  - Komisarek 2022 için yerel künye kaydı yok.
  - ntop girişinde erişim tarihi eksik; metinde yazar-tarih atfı yok.
  - E11 tamamlanma raporu "27 giriş" diyor; gerçek sayı 28.
- **Metin ve kaynakça eşleşmesi:** Her girişe metinde atıf var; metindeki her atfın kaynakçada karşılığı var.
- **İçerik:** Kaynaklara yüklenen 30 iddia tam metinde satır numarasıyla bulundu veya erişim düzeyine göre sınıflandı.
  - XAI-IDS Şekil 4 alıntısı metin katmanında yok, ama PDF s. 18'deki şekil görselinde birebir var.
  - D'hooge 2022a ve Komisarek 2022 alıntıları yalnızca özet düzeyinde ve özet metinleri yerelde saklanmamış.
- **Sürüm farkları:** TON 2026 (arXiv okundu; taslakta belirtiliyor). Cantone 2024, Goldschmidt 2025 ve Sarhan 2021/2022'de de okunan sürüm arXiv, ama taslakta yalnızca yayımlanmış künye var.
- **Sistematik olmayan tarama:** l.79 ve l.366'da açıkça belirtiliyor.

**Taslağa önerilen atıf düzeltmeleri:**
- **A-1 (l.44):** "One of its explanations (Fig. 4) carries the authors' note…" → "The explanation text inside one of its figures (Fig. 4) states that the model 'wrongly learned from an unimportant feature' (TOTAL_FLOWS_EXP)."
- **A-2 (l.102, l.13):** "Komisarek et al. (2022) describe Simargl2022 as a refined dataset derived from the experience with SIMARGL2021 (abstract consulted)." Bu cümle kalabilir. Özette ise "The code reads the Simargl2022 files, a later dataset (Komisarek et al., 2022)" → "The code reads the Kaggle 'Simargl2022' files, which a dataset survey attributes to a later dataset paper (Komisarek et al., 2022; Goldschmidt & Chudá, 2025)."
- **A-3 (l.123, l.127):** "nProbe documentation" → "(ntop, n.d.)"; erişim tarihi eklenmeli.
- **A-4 (Kaynakça):** Cantone 2024, Goldschmidt 2025, Sarhan 2021/2022 için "(content cited from the arXiv version, arXiv:…)" notu, TON 2026'daki gibi.

---

## 4. Katkı ve yapı denetimi
| Kontrol | Durum | Not |
|---|---|---|
| Ana katkı denetim olarak açık mı? | **Kısmen** | l.97: "Contribution A is the core of the study". Ancak başlık özellik denetimini, RQ sırası deneyleri öne çıkarıyor (RQ4 = A en sonda) |
| Denetim ve deney bulguları ayrı mı? | **Kısmen** | Özette (A) ve (B)/(C) ayrı. §6 başlıkları karışık: §6.2 "Contribution B — Random split", §6.3 "Contribution C — … hold-out", §6.4 "Contribution B — Separate port effects", §8 "Contribution C — SHAP" |
| Ablasyon denetimden türeyen test olarak konumlanıyor mu? | Tamam | l.97 |
| Port ayrımının katkısı literatürle orantılı mı? | Tamam | l.74, l.340: "controlled, within-dataset measurement … not a recommendation". Sonuç l.371 için §2 madde 5'e bakınız |
| Kararlılık–performans katkısı kanıtla orantılı mı? | Büyük ölçüde | l.311 E-XAI'ye göre daraltılmış. Özet l.25'te tek katlama kapsamı eksik (§2 madde 6) |
| Sınırlılıklar sonuç bölümünde korunuyor mu? | **Kısmen** | l.371 "in our setting" ve "of the same dataset" var. Tek veri kümesi, dört uygun katlama, %1 örneklem ve varsayılan hiperparametreler sonuçta yinelenmiyor |
| Başlık–özet–RQ–katkı–sonuç tutarlılığı | **Kısmen** | Aşağıdaki öneriler |
| Türkçe özet–İngilizce taslak | **Tutarlı**, iki ortak hata | Tüm sayılar İngilizce özetle aynı. M3 ve 0,880 sorunları iki özette birden var. "sınıf öncelikli referans model" terimi yanlış çeviri: "sınıf önseli (class-prior) referans modeli" olmalı |

**Başlık:**
- **Eski:** "Auditing Identifier-Like Features in an Explainable NIDS Pipeline: Controlled Ablation and Export-File Hold-Out Evaluation on RoEduNet-SIMARGL Data"
- **Öneri 1** (denetim merkezli; E11 yeniliği değerlendirmesiyle uyumlu): "An Independent Audit of the XAI-IDS Pipeline and Its RoEduNet-SIMARGL (Simargl2022) Data: Identifier-Like Features Under Random-Split and Export-File Hold-Out Evaluation"
- **Öneri 2** (kısa): "Auditing a Published Explainable NIDS Pipeline: Identifier-Like Features, Ablation and Export-File Hold-Out on Simargl2022 Data"

**RQ sırası:**
- **Eski:** RQ1 alanların katkısı, RQ2 portlar, RQ3 SHAP, RQ4 yeniden üretilebilirlik ve denetim.
- **Öneri:** RQ1 = eski RQ4 (denetim); RQ2 = eski RQ1; RQ3 = eski RQ2; RQ4 = eski RQ3. Katkı A–C ve §6 alt bölümleri bu sıraya göre numaralanmalı.

**§6 başlıkları:**
- **Öneri:** §6.1 "Audit and reproduction (A; RQ1)"; §6.2 "Ablation under a random split (B; RQ2)"; §6.3 "Ablation under the export-file/period hold-out (B, C; RQ2)"; §6.4 "Separate port effects (B; RQ3)"; §8 "SHAP analyses (C; RQ4)".
- **Gerekçe:** Ablasyon (B) her iki protokolde yapılıyor. Protokol karşılaştırması ve SHAP ise C'ye ait.

**Sonuç paragrafına ek (l.371 sonrası):**
- **Öneri:** "These conclusions rest on one dataset version, a 1% record-level de-duplicated sample, two untuned model families and four eligible hold-out folds; the hold-out is neither temporal nor cross-network, and no result establishes leakage or causation."
- **Türkçe özete karşılık gelen ek** (Kapsam paragrafı): "Bulgular tek bir veri sürümü, %1'lik örneklem, ayarlanmamış iki model ailesi ve dört uygun katlamayla sınırlıdır."

---

## 5. Kritik tutarsızlıklar (önem sırasıyla)
1. **M1/M2. E0 protokolü ve verisi yöntem bölümünde tanımlanmıyor.** §5 "fitted on training data only" ve §4.2 "243,743 rows" diyor. E0 ise test oversampling, tam örneklemde ölçekleme ve 301.472 satırla yapıldı. Hakem bunu bir sızıntı veya tutarsızlık olarak okuyabilir.
2. **M3. Özette tek alanların dosya dışı sonucu aşırı genelleniyor.** LAST_SWITCHED ve TOTAL_FLOWS_EXP tek başına P2'de test edilmedi. Sorun Türkçe özette de var.
3. **§2 madde 9. "raises a KeyError" ifadesi** yazar kodunun çalıştırıldığını ima ediyor.
4. **D22/M5. "Sabit günlük pencereler" ve "documented data-generation process"** veriyle tam uyuşmuyor ve doğrulanmamış epoch yorumunu tartışma bölümünde koşulsuz kullanıyor.
5. **Yapı (§4).** Merkezî katkı başlıkta ve RQ sırasında öne çıkmıyor; §6 başlıklarında B ve C karışıyor.
6. **Küçük sayısal düzeltmeler:** 0,880→0,879; +0,37→+0,36; ≤0,004→<0,005; 86.400 s (5'te 4); "No training DoS"; median P(Normal); Normal→DoS; Tablo 4 başlığı.

---

## 6. Bütünlük
- **Başlangıç parmak izi:** E12 başında `results/E12/pre_hashes.sha256` (260 dosya: `results`, `configs`, `reports`, `docs`, `data/interim`; `results/E12/*` ve `*.npy` hariç). E11 listesi (235 dosya) ayrıca doğrulandı.
- **Son kontrol** (raporlar yazıldıktan sonra): `sha256sum -c results/E12/pre_hashes.sha256` ve `sha256sum -c results/E11/pre_hashes.sha256`. Sonuç: her iki liste **OK** (260/260 ve 235/235; değişen dosya yok). Ayrıntı: `reports/E12_submission_readiness.md` §5.
- **E12'nin oluşturduğu dosyalar:**
  - `results/E12/numeric_check.py`
  - `results/E12/numeric_claim_check.csv`
  - `results/E12/citation_verification.md`
  - `results/E12/unresolved_author_checks.md`
  - `results/E12/pre_hashes.sha256`
  - `reports/E12_final_quality_audit.md`
  - `reports/E12_submission_readiness.md`
- **Geçici dosya:** XAI-IDS s. 18 görüntüsü proje dışında, oturum geçici klasöründe oluşturuldu.
