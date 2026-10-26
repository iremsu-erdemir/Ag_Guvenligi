# Danışman Karar Özeti (E17)

**Konu:** "Auditing Identifier-Like Features in an Explainable Network Intrusion Detection Pipeline" (çalışma başlığı)
**Taslak:** `reports/E15_manuscript_revision.md` (değiştirilmedi)
**Durum:** Gönderime hazır değil (E16: NOT READY)
**Tarih:** 18 Ekim 2026

> Bu belge **öneri** içerir; hiçbir karar danışman adına verilmemiştir. Her başlıkta "Karar" satırı boştur ve sizin tarafınızdan doldurulmalıdır.

## 1. Çalışmanın kapsamı ve ana katkısı
**Ne yapıldı:**
- Yayımlanmış XAI-IDS iş akışının (Arreche vd., 2024) ve kullandığı Kaggle "Simargl2022" dosyalarının bağımsız denetimi. Yazarların betikleri çalıştırılmadı; kod okundu ve iş akışı yeniden uygulandı.
- Denetimden türeyen kontrollü deneyler:
  - Random Forest ve LightGBM;
  - kayıt düzeyinde tekilleştirilmiş %1 örneklem (243.743 satır);
  - rastgele bölme ile dışa aktarma dosyası/dönem dışı değerlendirme;
  - TreeSHAP karşılaştırması.

**Ana bulgular:**

| Kategori | Bulgu |
|---|---|
| Veri | 5.789.190 birebir tekrar. TOTAL_FLOWS_EXP = FLOW_ID. Kaggle sayfasının tanımı ile dosya içeriği uyuşmuyor |
| Metrikler | Yayımlanan metrikler standart dışı (precision = recall = F1 = mikro doğruluk) |
| Kod | 17/27 sütun yanlış adlandırılmış; yayımlanan bir betik bu hâliyle çalışmıyor (statik kod okuması) |
| Deneyler | Sayaç/zaman alanları rastgele bölmede güçlü; dosya/dönem dışında referans modelden iyi değil. Bu alanların çıkarılması RF'nin dosya dışı ortalamasını 0,372'den 0,879'a çıkarıyor. Kaynak portun çıkarılması LightGBM'i 0,498'den 0,908'e çıkarıyor |

**Sınırlar:**
- Tek veri kümesi; %1 örneklem.
- Varsayılan hiperparametreler.
- Dört uygun katlama.
- Dosya/dönem dışı test zamansal değil.
- Sızıntı veya nedensellik iddiası yok.
- Literatür taraması sistematik değil.

**Kararlar:**

| Karar | Önerim | Gerekçe | Alternatif |
|---|---|---|---|
| 1a. Katkı çerçevesi uygun mu? (Ana katkı denetim; deneyler ikincil) | Uygun | E14 kaynak doğrulaması bu çerçeveyle tutarlı. Yeni yöntem iddiası yok | Deneyleri öne çıkaran bir çerçeve. Ama bu durumda katkı literatüre göre zayıf kalır: ports/time alanlarının kısayol adayı olduğu biliniyor (D'hooge 2022a) |
| 1b. Yöntem yeterli mi? (%1 örneklem, ayarlanmamış modeller, 4 katlama) | Sınırlılık olarak raporlamak yeterli olabilir; dergiye bağlı | Ana katkı denetim olduğu için deneylerin kapsamı ikincil önemde | Ek deneyler (daha büyük örneklem, grup farkında ayar). Bu yeni bir aşama gerektirir |

**Karar (1a):** ______ **Karar (1b):** ______

## 2. Yazarlar ve katkılar
- **Proje dosyalarında yazar bilgisi yok.**
- **Belirlenmesi gerekenler:** yazar adları ve sırası, kurumlar, sorumlu yazar, katkı beyanı (ör. CRediT), fon, çıkar çatışması, teşekkür.
- **Bilgi notu:** Analizler ve metin taslakları yapay zekâ destekli bir kodlama asistanıyla hazırlandı. Birçok dergi bunun beyan edilmesini istiyor. Beyan biçimi dergiye bağlı.

**Karar:** ______

## 3. Etik değerlendirme
- **Durum:** Veri kamuya açık ve önceden toplanmış; insan katılımcı yok. Ancak dosyalar bir akademik ağın gerçek IP adreslerini içeriyor.
- **Önerim:** Kurum etik kurulunun muafiyet veya "gerekmez" görüşünü yazılı olarak almak ya da kurum kuralına göre gerekçeyi belgelemek.
- **Neden:** "Kamuya açık veri" tek başına yeterli gerekçe sayılmadı.

**Karar:** ______ (gerekli / gerekmez + belge)

## 4. Ham ve satır düzeyinde veri paylaşımı
**Önerim:**
- Ham veri ve satır düzeyinde türetilmiş veri **paylaşılmasın**.
  - Yerel ara örneklem dosyaları (`data/interim/*.parquet`) IP sütunlarını içeriyor.
  - IP'leri maskelemek, kamuya açık orijinal veriyle yeniden eşleştirme riskini kaldırmıyor.
- Paylaşılabilecekler (onay sonrası): kod, konfigürasyonlar, tohumlar, örneklem kimlikleri (kaynak dosya + satır indeksi), parmak izleri ve toplulaştırılmış sonuçlar.
- SHAP dosyaları ve örneklem kimlikleri satır indeksi içerdiği için ayrıca onay gerektiriyor.

Ayrıntı: `reports/E17_reproducibility_plan.md`.

**Karar:** ______

## 5. Kod lisansı ve depo
- **Kendi kodumuz için lisans seçilmedi.** Lisans seçimi kurumun fikrî mülkiyet kurallarına da bağlı olabilir.
- **Yazarların deposunda (XAI_NIDS) lisans yok.** Önerim: bu kod bizim depomuza kopyalanmasın; yalnızca commit karması (2ba38d3) ve bağlantı verilsin.
- **Depo ve arşiv DOI'si:** Seçilmedi.

**Karar:** lisans ______ · depo ______ · arşiv DOI hizmeti ______

## 6. Hedef dergi ve gönderim stratejisi
- **Hedef dergi seçilmedi.** Dergi önerisi verilmedi.
- **Seçim ölçütleri:** `reports/E17_journal_selection_requirements.md`.
  - Ağ güvenliği ve IDS kapsamı.
  - Yeniden üretilebilirlik veya denetim çalışmalarını kabul etmesi.
  - Veri ve etik politikası.
  - Uzunluk, ücret ve indeksleme.
- **Strateji sorusu:** Dergi mi, konferans mı? Denetim türü bir çalışmanın uygunluğu dergi kapsamından doğrulanmalı.

**Karar:** ______

## 7. Veri yayıncısına ve ilgili yazarlara soru
| Konu | Önerim | Not |
|---|---|---|
| 7a. Veri yayıncısı (H2020 SIMARGL / 2021 makalesinin sorumlu yazarı) | Göndermek yararlı. Yanıt gelmezse taslak betimsel çerçeveyle kalır | Taslak hazır: `reports/E16_publisher_inquiry_draft.md` (**gönderilmedi**). Alıcı adresi 2021 makalesinden; güncelliği doğrulanmadı |
| 7b. XAI-IDS yazarlarına bulguların bildirilmesi | Gönderimden önce kısa ve tarafsız bir bildirim düşünülebilir (adil süreç; olası yanıtlar metni düzeltebilir) | Taslak hazırlanmadı. Karar sonrası hazırlanabilir. Ton betimsel olmalı, suçlayıcı değil |

**Karar (7a):** ______ **Karar (7b):** ______

## Ek: kararlardan bağımsız olarak yapılabilecek işler
`reports/E17_next_actions.md` §2: depo içeriği taslağı (yayımlamadan), örneklem kimliği dosyası tasarımı, kaynakça biçim seçenekleri, düzyazı dönüşümüne hazırlık.
