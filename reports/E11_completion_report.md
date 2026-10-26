# E11 — Tamamlanma Raporu

Tarih: 18 Ekim 2026 · **Yeni deney, model eğitimi veya veri toplama yapılmadı.** E1–E9 yeniden çalıştırılmadı. Önceki raporlar, E10 dosyaları ve veri dosyaları değiştirilmedi (bkz. §7).

## Oluşturulan dosyalar
| Dosya | İçerik |
|---|---|
| `results/E11/literature_extension.md` | Yeni kaynaklar, erişim düzeyleri, örtüşmeler, farklar ve özgünlüğe etkileri |
| `results/E11/openalex_theme_queries.json`, `openalex_targeted_queries.json`, `crossref_shortlist.json` | Arama ve doğrulama ham çıktıları |
| `docs/literature/E11/` | 8 tam metin (PDF ve metin hâli) |
| `reports/E11_consistency_audit.md` | 13 tutarsızlık (C1–C13) ve önerilen düzeltmeler |
| `reports/E11_novelty_assessment.md` | Özgünlük değerlendirmesi |
| `reports/E11_manuscript_revision.md` | Düzeltilmiş taslak (İngilizce, Türkçe özet ve anahtar kelimelerle) |
| `results/E11/pre_hashes.sha256` | E11 başlangıcındaki 235 mevcut dosyanın parmak izi |

## 1. İncelenen yeni kaynaklar ve erişim düzeyleri
| Kaynak | Erişim |
|---|---|
| D'hooge vd. 2022a (DIMVA): E10'da erişilemeyen kaynağın **özeti** bu kez yayıncı sayfasından alındı | Özet |
| Komisarek vd. 2022 (ARES): Simargl2022 veri kümesi yayını | Özet (kapalı erişim) |
| Goldschmidt & Chudá 2025 (Computers & Security): veri kümesi incelemesi | Tam metin (arXiv) |
| Arreche vd. 2026 (IEEE TON): E10'daki ön baskının hakemli sürümü | Tam metin (yalnızca arXiv sürümü; yayımlanmış sürüm okunmadı) |
| Arreche vd. 2024b (E-XAI, IEEE Access) | Tam metin (kararlılık bölümü) |
| Cantone vd. 2024 (IEEE Access) | Tam metin (arXiv; ön işleme) |
| D'hooge vd. 2023a (IoTBDS, "Castles") | Tam metin (özet ve yöntem) |
| D'hooge vd. 2023b (JCP) | Tam metin (özet) |
| Corsini vd. 2021 (ARES) | Tam metin (özet) |
| Magán-Carrión vd. 2020 | Künye (PDF indirildi, analiz edilmedi) |
| Kılıç & Şengül 2026 (IEEE Access) | Yalnızca künye |

**Kapatılan künye eksikleri:** Ensemble-IDS yazarları (Bibers vd.); LightGBM (Ke vd. 2017) tam yazar listesi; Arp vd. 2022 ve Pendlebury vd. 2019 USENIX sayfa numaraları.

## 2. Literatür boşluğu konusunda değişen sonuçlar
1. **Portlar literatürde zaten kısayol adayı.** D'hooge 2022a'nın özeti hedef portu açıkça kısayol hedefi olarak tanımlıyor. Cantone 2024 kaynak portu çıkarıp hedef portu önsel olarak tutuyor. Bu nedenle kaynak/hedef port ayrımı **fikir olarak yeni değil**. Katkı, kontrollü ampirik ayrıştırma olarak daraltıldı.
2. **Açıklama kararlılığı aynı veri kümesinde ölçülmüş.** E-XAI bunu tekrarlı denemelerde top-k ortaklığıyla yapıyor. Bizim katkımız protokoller ve ablasyonlar arası kararlılık olarak daraltıldı.
3. **Denetimin önemi arttı.** Aynı grubun TON 2026 çalışması (arXiv sürümü), XAI tabanlı özellik seçiminde L4_SRC_PORT ve FLOW_ID'yi üst sıralara koyuyor. Bizim sonuçlarımız tam bu alanların dosya dışına aktarılmadığını gösteriyor.
4. **Veri sürümü artık kaynaklı yazılabiliyor.** Komisarek 2022 sayesinde ifade şöyle oldu: XAI-IDS 2021 veri kümesi makalesine atıf yapıyor, kodu ise Komisarek 2022'nin tanımladığı Simargl2022 verisini kullanıyor.
5. **En savunulabilir merkezî katkı:** yayımlanmış iş akışının ve verisinin bağımsız denetimi. Ablasyon ve dosya/dönem dışı değerlendirme bu denetimden türeyen testler.

## 3. Bulunan teknik tutarsızlıklar (özet; ayrıntı `E11_consistency_audit.md`)
- **Yüksek önem (C6):** E10 taslağında hedef port "anlamlı hizmet göstergesi" olarak sunuluyordu. Bu ifade, hedef portun kısayol adayı olduğunu gösteren literatürle çelişiyordu. Düzeltme: bulgu yalnızca veri kümesi içi olarak sunuluyor.
- **Orta önem:**
  - E5'teki 17 Mart ifadesi (C1);
  - dosya/dönem dışında üç uygun katlama hücresinde tohum değişkenliğinin büyük olması (C2);
  - veri sürümünün kaynaklı tanımlanmaması (C7);
  - kapsamı belirtilmemiş "to our knowledge" ifadesi (C8);
  - E-XAI'nin anılmaması (C10);
  - port uygulamasının eksik betimlenmesi (C11);
  - TON 2026'nın yer almaması (C13).
- **Düşük önem:**
  - eğitim doğruluğu "≥0,997" yerine "≥0,996" (C3);
  - iterasyon aralığı "ilk 25" yerine "ilk 10" (C4);
  - DNN MCC'sinin 0,99 değil 0,978 olması (C5);
  - Sarhan için kapsam ifadesi (C9);
  - künye eksikleri (C12).
- **Tutarlı bulunanlar:** E1/E5–E8 adlandırması, E8 port sayıları, E9'daki 11 ana koşu ve başarısız koşunun anlatımı, XAI-IDS metrik farkı, zaman alanları ve "takvim-zamanı genellemesi değil" ifadeleri.

## 4. Düzeltilmiş taslağın durumu
- **Düzeltmeler:** 13 düzeltmenin hepsi uygulandı.
- **Yapı:** Katkılar (A) denetim, (B) kontrollü ablasyon ve (C) dosya/dönem dışı değerlendirme ile açıklama karşılaştırması olarak ayrıldı.
- **Yeni kaynaklar:** D'hooge 2022a özet içeriği, Komisarek 2022, Goldschmidt 2025, Arreche 2024b ve 2026, Cantone 2024, D'hooge 2023a/b eklendi.
- **Türkçe özet ve anahtar kelimeler** eklendi.
- **Otomatik kontrol:**
  - 70 kritik sayının 70'i taslakta mevcut. Bunlar E10 kontrolünde kaynaklarla doğrulanmıştı; E11 düzeltmeleri E11 denetiminde kaynaklardan yeniden okundu.
  - Kaynakçadaki 27 girişin hepsine metinde atıf var; metinde kaynakçada olmayan atıf yok.
- **Kalan yer tutucular:** yazar adları, kurumlar, e-posta, hedef dergi, depo adresi ve arşiv DOI'si, nProbe erişim tarihi, bir yazar kararı (bulguların özgün yazarlarla paylaşılması) ve bir doğrulama işareti (TON 2026 tabloları).

## 5. Sizin veya danışmanınızın doğrulaması gerekenler
1. **Tam metinler (kurum erişimi):** D'hooge 2022a (DIMVA) ve Komisarek 2022 (ARES). Özellikle Komisarek 2022'de FIRST/LAST_SWITCHED'ın nasıl dışa aktarıldığı kontrol edilmeli; bu, zaman alanlarının semantiğini doğrulayabilir.
2. **TON 2026:** Top-feature tablolarının yayımlanmış sürümde arXiv sürümüyle aynı olduğu.
3. **Sistematik literatür araması:** Scholar, Scopus, WoS ve IEEE Xplore ile hedefli aramalar. Özellikle bu veri kümesiyle yapılmış başka çalışmalar ve kaynak/hedef port ablasyonu.
4. **E5 raporu:** 17 Mart ifadesi için düzeltme notu eklenip eklenmeyeceği.
5. **Özgün yazarlar:** Denetim bulgularının XAI-IDS yazarlarıyla paylaşılıp paylaşılmayacağı ve makaledeki ton (yeniden kullanım uyarısı, suçlama değil).
6. **Makale bilgileri:** yazar, kurum, hedef dergi, depo adresi ve yazılım atıf biçimi.

## 6. Erişim engelleri ve doğrulanamayan iddialar
- **Arama erişimi yok:** Google Scholar, Scopus, Web of Science ve IEEE Xplore aramaları bu ortamdan yapılamadı. Tarama bu nedenle **sistematik değildir**.
- **Yalnızca özet okunanlar:** D'hooge 2022a, Komisarek 2022.
- **Yalnızca künye:** Kenyon 2020, D'hooge 2020, "Two-Level Ensemble" (IEEE Access 2024), Kılıç & Şengül 2026.
- **Kullanılmayan ön baskılar:** Krishna vd. ("Disagreement Problem") ve 2026 tarihli SHAP kararlılığı ön baskısı.
- **Taslakta bilerek sınırlanan iddialar:**
  - "İncelenen kaynaklarda bulunmadı" ifadeleri: tarama sistematik olmadığı için.
  - Hedef portun yararı: yalnızca veri kümesi içi.
  - Zaman alanlarının epoch yorumu: doğrulanmamış.
  - LightGBM'in PortScan başarısızlığının nedeni: test edilmemiş açıklama.
  - E9'daki başarısız SHAP koşusunun nedeni: belirlenemedi.

## 7. Bütünlük
E11 başlangıcında parmak izi alınan 235 dosyanın (önceki sonuçlar, konfigürasyonlar, raporlar, belgeler, ara veri ve E10 çıktıları) değişmediği son kontrolde doğrulandı (`sha256sum -c results/E11/pre_hashes.sha256`).
