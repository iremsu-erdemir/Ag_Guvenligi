# E16 — Karar Kaydı

Tarih: 18 Ekim 2026 · Temel taslak: `reports/E15_manuscript_revision.md` (değiştirilmedi) · Kaynak: `reports/E15_remaining_issues.md` (S1–S7, F1–F6, A1–A13, P1–P5, R1–R2) + E16'da eklenen N1–N4.

**Kategoriler:**
- **BLOCKER**: güvenilir gönderimi engeller.
- **AUTHOR DECISION**: yazar kararı.
- **ADVISOR/INSTITUTION**: danışman veya kurum kararı.
- **EXTERNAL ACCESS REQUIRED**: dış kaynağa erişim gerekir.
- **JOURNAL DEPENDENT**: hedef dergiye bağlı.
- **OPTIONAL**: isteğe bağlı.
- **RESOLVED**: çözüldü.

Bir madde birden fazla kategori taşıyabilir.

**Durum:** açık · beklemede · çözüldü · dış erişim gerekli.

**Kural:** Bir madde yalnızca somut kanıt veya karar varsa "çözüldü" sayıldı; raporda tekrar yazılmış olması yeterli görülmedi.

## Proje dosyalarında yazarlık bilgisi kontrolü
- **Aranan yerler:** `README.md`, `Yeni_Makale_Calisma_Plani_REVIZE.docx`, `docs/`, `reports/`.
- **Sonuç:** Yazar adı, kurum, sorumlu yazar, fon, etik onay veya hedef dergi bilgisi **bulunamadı**. Çalışma planında yalnızca adı verilmeyen bir danışmandan ("hoca") söz ediliyor.
- **Kaydedilen durum:** Aşağıdaki A maddeleri `AUTHOR/INSTITUTION INPUT REQUIRED` olarak kaydedildi.

## 1. Kaynak ve erişim
| ID | Kategori | E15 durumu | Neden gerekli | Gerekli karar veya kanıt | Sorumlu | Önem | Çözülmezse ihtiyatlı seçenek | Çözüldü sayılma koşulu | E16 durumu |
|---|---|---|---|---|---|---|---|---|---|
| S1 | EXTERNAL ACCESS REQUIRED | Komisarek 2022 yalnızca özet | Veri sürümü ve zaman alanı anlamının birincil kaynağı | Tam metin (kurum erişimi veya yazardan kopya) | Yazar / kurum kütüphanesi | Orta. E15 bu kaynağa özetten fazlasını yüklemiyor (`E16_source_access_report.md` §1) | Mevcut özet düzeyindeki ifadeler korunur | Tam metin okunup §4.1, §4.3 ve gelecek çalışma ifadeleri karşılaştırıldığında | **dış erişim gerekli.** E16'da yeniden denendi: Semantic Scholar ve Unpaywall kapalı; açık kopya yok |
| S2 | EXTERNAL ACCESS REQUIRED | TON 2026 yalnızca arXiv v1 | Motivasyondaki L4_SRC_PORT/FLOW_ID iddiası | Yayımlanmış sürümün SIMARGL tabloları | Yazar / kurum | Orta. İddia arXiv ile sınırlı yazılmış | arXiv belirtimi ve doğrulama işareti korunur | Yayımlanmış tablolar arXiv v1 ile karşılaştırıldığında | **dış erişim gerekli.** IEEE Xplore içerik vermedi |
| S3 | AUTHOR DECISION | Yayıncıya sorulup sorulmayacağı açık | Kaggle tanımı ile dosya içeriği uyuşmazlığının açıklığa kavuşması | Gönderim kararı; isteğe bağlı yanıt | Yazar | Düşük–orta. Gönderimi engellemez | E15'teki betimsel çerçeve | Yazar karar verdiğinde (göndermemek de bir karardır) | **açık.** Taslak e-posta hazır: `E16_publisher_inquiry_draft.md` (**gönderilmedi**) |
| S4 | OPTIONAL | D'hooge yayıncı PDF'i karşılaştırılmadı | Sayfa numaralarının teyidi | Springer PDF'i | Yazar | Düşük | Kabul edilmiş sürümün basılı sayfalaması kullanılır (taslakta belirtiliyor) | PDF ile karşılaştırma yapıldığında | açık |
| S5 | EXTERNAL ACCESS REQUIRED · ADVISOR/INSTITUTION | Sistematik tarama yok | "In the sources we examined" iddialarının kapsamı | Scholar/Scopus/WoS/IEEE Xplore taraması; tarama protokolü | Yazar / danışman | Orta. Özgünlük iddiası bu nedenle dar tutuldu | "Not systematic" beyanı ve dar özgünlük ifadeleri korunur; tarama gelecek iş olarak önerilir | Belgelenmiş bir tarama yapıldığında | **açık** |
| S6 | OPTIONAL | 2022 nProbe sürümü bilinmiyor | Belge tanımlarının sürüme uygunluğu | Veri yayıncısından bilgi (S3 ile sorulabilir) | Yazar | Düşük | nProbe 10.0 belgesi "current documentation" olarak atıflanır | Sürüm öğrenildiğinde | açık |
| S7 | RESOLVED | E15'te daraltıldı | — | Kanıt: E15 §9 RQ3 metni; `e3_diagnostics.json` | — | — | — | — | **çözüldü** |
| N2 | OPTIONAL · EXTERNAL ACCESS REQUIRED | Yeni | Komisarek 2022 makale numarası: Crossref "pp. 1–8"; DBLP'nin "43:1–43:8" verdiği yalnızca bir arama özetinden biliniyor | ACM DL kaydı | Yazar | Düşük | Crossref'e uygun "pp. 1–8" korunur | ACM kaydı görüldüğünde | dış erişim gerekli |

## 2. Kaynakça biçimi
| ID | Kategori | Gerekli işlem | Sorumlu | Çözülmezse | Çözüldü koşulu | E16 durumu |
|---|---|---|---|---|---|---|
| F1 | BLOCKER (gönderimden önce) · AUTHOR DECISION | nProbe `[ACCESS DATE]` | Yazar | E14 kontrol tarihi önerilir (18.10.2026; nProbe 10.0); yazar onayıyla girilir | Tarih taslağa girildiğinde | açık |
| F2 | JOURNAL DEPENDENT | Ke 2017: "NIPS 2017" ve "NeurIPS 2017" | Yazar | Resmî ad (Advances in NIPS 30) yazılır | Dergi stili belirlendiğinde | beklemede |
| F3 | OPTIONAL | D'hooge 2022a: LNCS 13358 | Yazar | Mevcut biçim | — | açık |
| F4 | JOURNAL DEPENDENT | Sarhan 2021 yılı (çevrimiçi 2021 / basılı 2022) | Yazar | 2021 korunur | Dergi stili | beklemede |
| F5 | OPTIONAL | RFC 3954 editör bilgisi | Yazar | Mevcut biçim | RFC sayfası kontrol edildiğinde | açık |
| F6 | JOURNAL DEPENDENT | Yazılım atıf biçimi | Yazar | Mevcut "Software and data" satırı | Dergi stili | beklemede |

## 3. Yazarlık ve akademik beyanlar
| ID | Bilgi | Doğrulama durumu | Kategori | Sorumlu | Gerekli belge | Çözülmezse | E16 durumu |
|---|---|---|---|---|---|---|---|
| A1 | Yazar tam adları ve sırası | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER · AUTHOR DECISION | Yazarlar | Yazar listesi ve sıra kararı | Gönderilemez | açık |
| A2 | Kurum/bölüm bilgileri | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER | Yazarlar | Resmî kurum adları | Gönderilemez | açık |
| A3 | Sorumlu yazar ve iletişim | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER | Yazarlar | Ad ve e-posta | Gönderilemez | açık |
| A4 | Yazar katkıları (CRediT vb.) | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER · JOURNAL DEPENDENT | Yazarlar | Katkı beyanı | Gönderilemez | açık |
| A5 | Fon bilgisi | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER | Yazarlar / kurum | Proje numaraları veya "fon yok" beyanı | Gönderilemez | açık |
| A6 | Çıkar çatışması | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER | Yazarlar | Beyan | Gönderilemez | açık |
| A7 | Teşekkür | AUTHOR/INSTITUTION INPUT REQUIRED | OPTIONAL | Yazarlar | — | Bölüm boş bırakılır | açık |
| A8 | Hedef dergi | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER · AUTHOR DECISION | Yazarlar / danışman | Dergi seçimi ve güncel yazar kılavuzu | Şablona geçilmez | açık |
| A9 | Dergiye özgü zorunlu beyanlar (ör. üretken yapay zekâ kullanımı) | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER · JOURNAL DEPENDENT | Yazarlar | Dergi kılavuzu | Gönderilemez | beklemede (A8'e bağlı) |
| A10 | Başlık seçimi | — | AUTHOR DECISION | Yazarlar | — | Çalışma başlığı "nihai değil" işaretiyle kalır | açık |
| A11 | Bulguların XAI-IDS yazarlarıyla paylaşılması ve ton | — | AUTHOR DECISION · ADVISOR/INSTITUTION | Yazarlar / danışman | — | `[AUTHOR DECISION REQUIRED]` işareti kalır; ton betimsel tutulur | açık |
| A12 | Düzyazıya çevirme | — | JOURNAL DEPENDENT | Yazarlar | Dergi stili | Madde işaretli taslak kalır | beklemede |
| A13 | %1 örneklem, varsayılan hiperparametreler ve dört uygun katlama yeterli mi? | — | ADVISOR/INSTITUTION | Danışman | Danışman değerlendirmesi | Sınırlılık olarak raporlanır (taslakta var) | açık |
| — | Veri ve kod kullanılabilirliği beyanı | AUTHOR/INSTITUTION INPUT REQUIRED | BLOCKER | Yazarlar / kurum | P3 kararı | İhtiyatlı taslak beyan: `E16_data_sharing_ethics_options.md` §4 | açık |
| P5 | Etik onay / gerekmeme gerekçesi | **NOT APPLICABLE — JUSTIFICATION REQUIRED** | BLOCKER · ADVISOR/INSTITUTION | Kurum etik kurulu / danışman | Kurum kuralı veya kurul görüşü | Kamuya açık veri olması tek başına gerekçe sayılmaz; beyan yer tutucu kalır | açık |

## 4. Veri paylaşımı ve depo
| ID | Kategori | Neden gerekli | Gerekli karar | Sorumlu | Çözülmezse | E16 durumu |
|---|---|---|---|---|---|---|
| P1 | BLOCKER · AUTHOR DECISION | Taslak tekrarlanabilirliği depoya bağlıyor | Depo adresi | Yazarlar | Gönderilemez | açık |
| P2 | BLOCKER (yayın için) · AUTHOR DECISION | Kalıcı arşiv | Arşiv DOI'si (ör. arşiv hizmeti seçimi) | Yazarlar | Hakem aşamasında depo bağlantısı yeterli olabilir (dergiye bağlı) | açık |
| P3 | ADVISOR/INSTITUTION · BLOCKER | Dosyalarda IP adresleri var | Hangi veri ürünlerinin paylaşılacağı | Danışman / kurum | Ham ve satır düzeyinde veri paylaşılmaz; yalnızca kod, konfigürasyon, tohum, örneklem kimlikleri, parmak izleri ve toplulaştırılmış sonuçlar (onay sonrası) | açık |
| P4 | AUTHOR DECISION | Paylaşım seçeneklerinin seçimi | Seçenek seti (`E16_data_sharing_ethics_options.md` §2) | Yazarlar | §3'teki ihtiyatlı öneri | açık |
| N1 | AUTHOR DECISION | XAI_NIDS deposunda lisans yok (`license: null`) | Yazarların kodunun depoya konup konmayacağı | Yazarlar | Kod kopyalanmaz; commit karması ve bağlantı verilir | açık |
| N4 | AUTHOR DECISION | Kendi kodumuzun lisansı | Lisans seçimi | Yazarlar / kurum | Depo yayımlanmadan karar verilmeli | açık |

## 5. Diğer
| ID | Kategori | Konu | E16 durumu |
|---|---|---|---|
| R1 | AUTHOR DECISION · OPTIONAL | E3 ve E5 raporlarına düzeltme notu | açık |
| R2 | RESOLVED | Kaggle atıf talimatı E14'te kaydedildi (kanıt: `results/E14/raw/kaggle_simargl2022.json`; E15 §4.1) | **çözüldü** (bilgi notu) |
| N3 | OPTIONAL · AUTHOR DECISION | Literatür taramasının gelecekte sistematik yapılması (protokol, veri tabanları, tarih) | açık; gelecek iş olarak önerildi |

## Özet sayım
| Durum | Sayı | Maddeler |
|---|---|---|
| Çözüldü | 2 | S7, R2 |
| Dış erişim gerekli | 3 | S1, S2, N2 |
| Beklemede (dergi seçimine bağlı) | 5 | A9, A12, F2, F4, F6 |
| Açık | Diğerleri | — |

**BLOCKER etiketli maddeler:** A1–A6, A8, A9, veri/kod beyanı, P1, P2, P3, P5, F1.
