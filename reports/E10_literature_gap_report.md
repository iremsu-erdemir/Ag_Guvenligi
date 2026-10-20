# E10 — Literatür Boşluğu Raporu

Tarih: 18 Ekim 2026 · Bu aşamada **yeni deney, model eğitimi veya veri değişikliği yapılmadı**.
Dayanak dosyalar: `results/E10/literature_sources_E10.md` (doğrulanmış kaynaklar), `results/E10/literature_gap_matrix.md` (karşılaştırma matrisi), `docs/literature/E10/` (indirilen tam metinler).

## 1. Literatür tarama yöntemi ve kapsamı
- **Başlangıç noktaları:** Kullanıcının verdiği beş DOI ve proje içindeki iki tam metin (Arreche vd. 2024; Mihailescu vd. 2021).
- **Arama:** OpenAlex başlık ve anahtar sözcük araması (sorgular `results/E10/openalex_title_search.json` içinde). Konular:
  - IDS veri kümelerinde metadata ve contaminant özellikler;
  - veri kümesi tasarım kusurları;
  - rastgele bölme ile zaman/grup farkındalıklı değerlendirme;
  - NetFlow standart özellik setleri;
  - SHAP ile NIDS açıklaması ve açıklama değerlendirmesi;
  - RoEduNet-SIMARGL2021 kullanan çalışmalar.
- **Doğrulama:** 21 kaynağın künyesi (yazarlar, yıl, yayın yeri, tür, DOI) Crossref, OpenAlex veya arXiv ile doğrulandı. Açık erişimli 14 kaynağın tam metni indirildi ve ilgili bölümleri okundu. Kaynakların kendi ifadeleri tam metinden alındı; özetten çıkarım yapılmadı.
- **Erişilemeyenler:**
  - D'hooge vd. 2022 (DIMVA, metadata contamination): ne tam metin ne özet alınabildi. İçeriği yalnızca aynı yazarların PST 2022 makalesindeki atıftan biliniyor.
  - Kenyon vd. 2020, D'hooge vd. 2020 (JISA) ve "Two-Level Ensemble" (IEEE Access 2024): yalnızca künye.
- **Kapsam sınırı:** Bu sistematik bir literatür taraması değildir. Konu başına sınırlı sayıda kaynak incelendi. Projede literatür Excel dosyası veya kaynakça (.bib/.ris) dosyası **bulunmadı**; mevcut kayıt `docs/literature/sources.md` olup değiştirilmedi.

## 2. Doğrulanmış ilgili çalışmalar (özet)
| Grup | Çalışmalar (tam metin okunanlar kalın) | Bizim için ilgili içerik |
|---|---|---|
| Temel çalışma ve veri | **Arreche 2024**, **Mihailescu 2021**, **Arreche 2025**, **Ensemble-IDS 2025** | Üç alan (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP) bu veri kümesiyle yapılan çalışmalarda özellik olarak kullanılıyor. Ensemble-IDS 2025'te IG ve ANOVA ilk-10 listelerinde IPV4_SRC_ADDR, IPV4_DST_ADDR, FLOW_ID, TOTAL_FLOWS_EXP, ANALYSIS_TIMESTAMP ve FIRST_SWITCHED yer alıyor |
| Contaminant / metadata özellikler | **D'hooge 2022b (PST)**, D'hooge 2022a (DIMVA, erişilemedi) | Tek özellikli "kör genelleme" testiyle contaminant özelliklerin tespiti. Metadata özellikleri önceden çıkarılmış |
| Veri kümesi tasarım kusurları | **Flood 2024**, **Engelen 2021** | Dar saldırı zaman pencereleri (CIC-IDS2018'de Timestamp), neredeyse aynı akışlar ve rastgele bölmede sızıntı, etiket sorunları |
| NetFlow özellik setleri ve SHAP | **Sarhan 2021**, **Sarhan 2022**, **Layeghy 2023** | Kimlikler, IP'ler, portlar ve zaman damgaları **önceden** çıkarılıyor ("saldırgan/kurban uçlarına yanlılığı önlemek için"). Veri kümeleri arası genellemede belirgin başarım düşüşü; SHAP ile açıklama |
| Değerlendirme tuzakları | **Arp 2022** (+ Arp 2024 CACM), **Pendlebury 2019**, **Apruzzese 2023** | Sahte korelasyonlar (NIDS örneği: model belirli bir IP aralığını öğrenir), veri gözetleme, mekânsal ve zamansal yanlılık |
| Açıklama değerlendirmesi | **Warnecke 2020**, Nadeem 2023 (künye) | Kararlılık, açıklamaların güvenlikte değerlendirilmesi için ölçütlerden biri |

## 3. Karşılaştırma matrisinin özeti
- **İncelenen kaynaklarda bulunanlar:**
  - Artefakt veya contaminant özelliklerin modelleri yanılttığı (D'hooge 2022a/b, Flood 2024, Arp 2022).
  - Zaman penceresi artefaktları (Flood 2024).
  - Kimlik, IP, port ve zaman damgalarının NetFlow verisinde önceden çıkarılması (Sarhan 2021/2022).
  - Rastgele bölmenin ötesinde başarım düşüşü (Layeghy 2023; Pendlebury 2019 malware alanında).
  - NIDS'de SHAP kullanımı (Sarhan 2022; Layeghy 2023; Arreche 2024).
- **İncelenen kaynaklarda bulunmayanlar:**
  - RoEduNet-SIMARGL verisinde sayaç ve zaman alanları ile port alanlarının, aynı veri ve bölmeler altında dışa aktarma dosyası dışı başarımla kontrollü biçimde ilişkilendirilmesi.
  - Kaynak ve hedef portun etkilerinin ayrı ayrı ölçülmesi.
  - XAI-IDS kodunun ve metriklerinin bağımsız denetimi.
  - Bu veri kümesinin Kaggle "Simargl2022" dosyalarındaki birebir tekrarların ve alan semantiğinin (TOTAL_FLOWS_EXP = FLOW_ID; FIRST/LAST_SWITCHED'ın belgelenmiş "sysUptime, ms" tanımıyla çelişen değerleri) raporlanması.

## 4. Bilinen çalışmalarla örtüşen noktalar
1. **Kavramsal çerçeve yeni değil:** Kısayol/contaminant özellik kavramı (Arp 2022 P4; D'hooge 2022b; Geirhos 2020) ve veri kümesi kaynaklı yanlılık (Flood 2024; Engelen 2021) iyi bilinen konular.
2. **Zaman artefaktı benzer:** Flood 2024'ün CIC-IDS2018'deki Timestamp bulgusu, bizim E1/E5'te gözlediğimiz örüntüye benziyor: rastgele bölmede güçlü, dosya dışında aktarılmayan zaman/sayaç sinyali.
3. **Portların çıkarılması yaygın bir ön işleme:** Sarhan 2021/2022 bunu gerekçesiyle yapıyor ama etkisini test etmiyor.
4. **Tek özellikli testler bilinen bir yöntem:** E1'deki tek alanlı modeller D'hooge 2022b'deki tek özellikli testlere yöntemsel olarak benziyor (onlar saldırı sınıfları arası, biz dosyalar arası test ediyoruz).
5. **SHAP ile genellemenin açıklanması denenmiş** (Layeghy 2023). Açıklama kararlılığı bir değerlendirme ölçütü olarak tanımlanmış (Warnecke 2020).

## 5. Kanıtlarla desteklenen olası boşluk
| # | Olası katkı | Kategori | Gerekçe |
|---|---|---|---|
| 1 | Dört ilişkili alanın ve port alanlarının kontrollü çıkarılması | **Bilinen yöntemlerin bu veri kümesine uygulanması** | Ablasyon ve contaminant analizi bilinen yöntemler. Yeni olan, bu veri kümesindeki belirli alan grupları ve bu protokol |
| 2 | Aynı veri ve koşullarda RF ve LightGBM | **Bilinen yöntemlerin uygulanması** | Tek başına bir katkı değil; bulguların modele bağlılığını göstermek için gerekli |
| 3 | Rastgele bölme ile dosya/dönem dışı değerlendirme farkı | **Bilinen yöntemlerin uygulanması** (bulgu bu veri kümesi için yeni kanıt) | Rastgele bölmenin iyimserliği bilinen bir sorun (Flood 2024; Pendlebury 2019; Layeghy 2023). Bu veri kümesi için incelenen kaynaklarda raporlanmamış |
| 4 | Kaynak ve hedef portun ayrı etkileri | **Mevcut kanıtlarla özgünlüğü belirlenemeyen konu** (incelenen kaynaklarda bulunmadı) | Literatürde portlar genellikle birlikte ve önceden çıkarılıyor. İki portu ayrı test eden bir çalışma incelenen kaynaklarda yok, ama daha geniş bir tarama gerekli |
| 5 | SHAP katkılarının performans değişimleriyle birlikte değerlendirilmesi | **Bilinen yöntemlerin uygulanması**; bulgusu belirlenemeyen düzeyde | SHAP + genelleme ilişkisi incelenmiş (Layeghy 2023). Bizim gözlemimiz, SHAP payının çıkarma etkisini öngörmediği ve sıralamaların performans çökerken benzer kaldığı yönünde. Bu ampirik bir sonuç ama özgünlüğü belirlenemiyor |
| 6 | Açıklamaların tohumlar ve protokoller arası kararlılığı | **Bilinen yöntemlerin uygulanması** | Kararlılık ölçütü bilinen bir kavram (Warnecke 2020) |
| 7 | XAI-IDS kod ve metriklerinin bağımsız denetimi | **Mevcut kanıtlarla özgünlüğü belirlenemeyen konu**; incelenen kaynaklarda bulunmadı, en güçlü aday | İncelenen ve bu veri kümesini kullanan çalışmalar (Arreche 2025, Ensemble-IDS 2025) bu sorunları raporlamıyor. Denetim bulguları doğrudan doğrulanabilir: kod satırları, ham veri sayımları |
| 7b | Veri kümesi sürümü, birebir tekrarlar ve alan semantiğinin denetimi | **Mevcut kanıtlarla özgünlüğü belirlenemeyen konu** | Benzer veri denetimleri başka veri kümeleri için yapılmış (Engelen 2021; Flood 2024). Bu veri kümesi için incelenen kaynaklarda yok |

**En güçlü olası katkı (savunulabilir biçimde):** Yayımlanmış bir XAI-IDS iş akışının bağımsız ve tekrarlanabilir denetimi. Bu denetim üç parçayı birleştiriyor:
- (a) kod ve metrik denetimi;
- (b) veri sürümü, birebir tekrar ve alan semantiği denetimi;
- (c) bu denetimden türeyen kontrollü ablasyon ve dışa aktarma dosyası dışı değerlendirme.

Bu üç parça birlikte, RoEduNet-SIMARGL (Simargl2022 dosyaları) üzerinde sayaç/zaman alanlarının ve kaynak portun rastgele bölmedeki yararının dosya dışına aktarılmadığını gösteriyor. Hiçbir parça tek başına yöntemsel olarak yeni değil; katkı bu bileşim ve veri kümesine özgü kanıttır.

## 6. Özgünlük iddialarının sınırları
- **Kullanılmayacak ifadeler:** "ilk çalışma", "literatürde hiç incelenmemiştir", "yeni bir yöntem".
- **Ablasyon ve dosya dışı değerlendirme:** Yöntemsel değil, **uygulamaya dayalı** katkılar.
- **Kaynak/hedef port ayrımı:** Yalnızca "incelenen kaynaklarda raporlanmamış" olarak ifade edilmeli.
- **Tamamlanmamış karşılaştırma:** D'hooge 2022a'nın içeriği (hangi metadata alanları, hangi veri kümeleri) doğrulanamadığı için bu çalışmayla ayrıntılı karşılaştırma yapılamaz.
- **Tek bir veri kümesi:** Bulgular yalnızca bu veri kümesi, bu örneklem (%1, kayıt düzeyinde tekilleştirilmiş), iki model (varsayılan ayarlar) ve 4 uygun dosya/dönem katlamasıyla sınırlı.

## 7. Eksik literatür veya ek doğrulama gerektiren noktalar
1. D'hooge vd. 2022 (DIMVA) tam metni: kurum erişimiyle okunmalı. Özellikle hangi alanların "metadata" sayıldığı ve port veya flow-ID alanlarının ayrı test edilip edilmediği kontrol edilmeli.
2. RoEduNet-SIMARGL2021 / Simargl2022 kullanan diğer çalışmaların daha geniş taranması: Google Scholar, Scopus, IEEE Xplore. Özellikle bu alanların çıkarıldığı veya dosya bazlı test yapıldığı bir çalışma olup olmadığı.
3. Kaynak ve hedef port etkilerini ayrı ölçen NIDS çalışmaları: hedefli arama (ör. "destination port" ablation, "source port" bias).
4. SHAP açıklama kararlılığı ve ilişkili özellikler: hakemli kaynak eklenmeli (bu taramada Krishna vd. yalnızca ön baskı olarak bulundu).
5. Ensemble-IDS 2025'in yazar listesi ve hangi Kaggle dosyalarını kullandığı.
6. TESSERACT ve Arp 2022 için USENIX bildiri künyesi (sayfa numaraları) kontrol edilmeli.

## 8. Makale için önerilen katkı ifadeleri (İngilizce, temkinli)
1. *"We independently re-implement and audit the published XAI-IDS pipeline for RoEduNet-SIMARGL data, identifying a dataset-version mismatch, row-level duplicates across export files, metric definitions that differ from standard accuracy and macro-F1, and code defects that affect feature naming."*
2. *"Using the audited pipeline, we quantify, under identical data and splits, how counter/time-like fields (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID) and port fields contribute to performance under a random split versus an export-file hold-out."*
3. *"We separate the effects of the source and destination port fields, which, in the sources we examined, are typically removed jointly and a priori."*
4. *"We relate TreeSHAP attributions and their rank stability to the measured performance changes and show that global attribution shares did not anticipate the effect of removing a feature group."*

**Önerilen başlık:** *"Auditing Identifier-Like Features in an Explainable NIDS Pipeline: Controlled Ablation and Export-File Hold-Out Evaluation on RoEduNet-SIMARGL Data"*. Gerekçe: Önerilen geçici başlık ("…Export-File Distribution Shifts…") dağılım kaymasını ana konu gibi gösteriyor. Oysa çalışmanın merkezinde bir denetim ve kontrollü ablasyon var; dağılım kaymasının kendisi ölçülmedi. Geçici başlık da alternatif olarak kullanılabilir.
