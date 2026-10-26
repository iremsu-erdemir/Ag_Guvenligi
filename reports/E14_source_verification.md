# E14 — Kaynak Doğrulama Raporu

Tarih: 18 Ekim 2026 · Denetlenen taslak: `reports/E13_manuscript_revision.md` (değiştirilmedi).

**Okunan girdiler:** E13 taslağı, değişiklik günlüğü ve kalan sorunlar; `results/E13/integrity_check.md`; E12 denetim ve hazırlık raporları; E10/E11 literatür kayıtları.
- İstenen `reports/E12_unresolved_author_checks.md` dosyası **mevcut değil**. E12'nin oluşturduğu dosya `results/E12/unresolved_author_checks.md`; bu dosya ayrı bir dosya olarak okundu.

**Yöntem ve sınırlar:**
- **Künyeler:**
  - 24 DOI için Crossref REST API kayıtları 18.10.2026'da alındı ve `results/E14/raw/crossref_*.json` dosyalarına kaydedildi.
  - DOI'siz kaynaklar için resmî sayfalar kaydedildi: USENIX ve NeurIPS sayfaları, NeurIPS BibTeX, nProbe belgesi.
  - Ek kayıtlar: Kaggle veri kümesi API kaydı, OpenAlex, Unpaywall, arXiv API.
- **Tam metin:** D'hooge 2022a'nın kabul edilmiş sürümü imec deposundan indirildi: `docs/literature/E14/` (yeni klasör; mevcut tam metinlere dokunulmadı).
- **Aranmayan yerler:** Google Scholar, Scopus, Web of Science ve IEEE Xplore'da **arama yapılmadı**. IEEE Xplore belge sayfası boş yanıt döndürdü. ACM Digital Library sayfası Cloudflare doğrulamasında takıldı.
- **Yapılmayanlar:** Yeni deney, model eğitimi veya veri toplama yapılmadı. E1–E9 sonuçları yeniden hesaplanmadı.

---

## 1. D'hooge vd. (2022a): iki doğrudan alıntı
| | Alıntı 1 | Alıntı 2 |
|---|---|---|
| Taslaktaki ifade (E13 §1, l.38) | "a prime target for shortcut learning" | "only meaningful within the dataset" |
| Taslaktaki bağlam | "…This makes it 'a prime target for shortcut learning' whose relationship to the label is 'only meaningful within the dataset' (D'hooge et al., 2022a)." | aynı cümle |
| Yayıncı özeti (Springer, `results/E14/raw/springer_dhooge2022a.html`) | "…this feature acts as a prime target for shortcut learning." | "…will learn this strong relationship during training which is only meaningful within the dataset." |
| Tam metin (kabul edilmiş sürüm, imec deposu "Accepted version"; ambargo bitişi 24.06.2023) | Özet, PDF s. 1 = yayın sayfası **23** | Özet, PDF s. 1 = yayın sayfası **23** |
| Kelime karşılaştırması | **Birebir** (PDF'te satır sonu tirelemesi "learn-ing") | **Birebir** |
| Sonuç | **Doğrulandı** | **Doğrulandı** |

**Kaynak dosyalar:**
- Kabul edilmiş sürüm: `docs/literature/E14/DHooge2022a_DIMVA_accepted.pdf`; metin çıkarımı `.txt`.
- Kayıt: imec deposu, https://imec-publications.be/handle/20.500.12860/40718. Ambargo tarihi ve "Accepted version" açıklaması `results/E14/raw/imec_pid.json` ve `imec_bundles.json` dosyalarında.

**Sayfa notu:**
- Kabul edilmiş sürümün sayfa başlıklarında yayın sayfalaması var (ör. PDF s. 15 = "37"). Buna göre alıntılar s. 23'te.
- Yayıncının son PDF'i ile sayfa ve sözcük karşılaştırması yapılamadı (Springer tam metni ücretli).
- Atıf kabul edilmiş sürüme dayandığı için alıntının özette de birebir geçmesi ek bir güvence sağlıyor.

**Taslaktaki diğer D'hooge 2022a ifadeleri:**
- "ten datasets (the CIC collection, UNSW-NB15, CIDDS, CTU-13, NSL-KDD, ISCX-IDS2012) with 70–100% accuracy on class-balanced test sets" → doğrulandı (özet; s. 38).
- "They recommend excluding it and other metadata features" → doğrulandı (özet; s. 38).

**Taslakta kullanılmayan ama ilgili tam metin içeriği (yorum için önemli):**
1. **Zaman metadata alanları (s. 37, "Metadata Time Features").** Zaman damgası türü alanlar tek başına %70 (UNSW-NB15) ile %85'in üzeri arasında doğruluk veriyor: "The models simply learn the time frames of the attacks."
   - Bu, sayaç/zaman benzeri alanların kısayol adayı olduğunu **farklı veri kümelerinde** zaten gösteriyor.
   - E13'ün "identifier-like fields are recognised shortcut candidates" cümlesi (l.77) bu kaynağa atıfla güçlendirilebilir.
   - Özgünlük çerçevesi değişmez: bu veri kümesi, dışa aktarma dosyası/dönem dışı test ve kontrollü ablasyon bu kaynakta yok.
2. **Hedef port (s. 37).** Hedef portu içeren modeller, önceden belirlenmiş eğitim/test bölmeleri olan veri kümelerinde (NSL-KDD, UNSW-NB15) daha çok zarar görüyor; çünkü test kümesinde yeni portlarda yeni saldırılar var.
   - Bizim bulgumuz bunun tersi yönde: dosya/dönem dışında hedef portu tutmak yanlış alarmı azalttı.
   - Bu bir çelişki değil, farklı bir düzen: bizim testimizde aynı saldırgan ve aynı hedef port deseni tüm dönemlerde var.
   - E13'ün "within-dataset … not a recommendation" sınırlaması bu nedenle yerinde. Bu karşıtlığın tartışmada belirtilmesi önerilir.

**E13'te güncellenmesi gereken erişim ifadeleri:** E13 §2 (l.82) ve §10 D'hooge 2022a'yı "abstract level only" olarak sunuyor. E14 sonrası bu ifade **artık doğru değil**; kaynak kabul edilmiş sürümden tam metin olarak okundu. Kaynakçadaki "(abstract consulted)" notu da buna göre güncellenmeli (bkz. `reports/E14_author_decisions.md` D3).

---

## 2. Komisarek vd. (2022): künye ve veri sürümü
| Alan | Doğrulanan değer | Kaynak | Durum |
|---|---|---|---|
| Yazarlar ve sıra | Komisarek, Mikołaj; Pawlicki, Marek; Mihailescu, Maria-Elena; Mihai, Darius; Carabas, Mihai; Kozik, Rafał; Choraś, Michał | Crossref (`crossref_10.1145_3538969.3544486.json`) | Doğrulandı; taslakla aynı ad ve sıra |
| Tam başlık | "A novel, refined dataset for real-time Network Intrusion Detection" | Crossref; OpenAlex | Doğrulandı (taslakta küçük harfli "network intrusion detection"; biçim farkı) |
| Yıl | 2022 (yayın 23.08.2022) | Crossref | Doğrulandı |
| Yayın yeri | Proceedings of the 17th International Conference on Availability, Reliability and Security (ARES 2022), ACM | Crossref | Doğrulandı |
| Sayfa | 1–8 (makale numarası alanı yok) | Crossref | Doğrulandı |
| DOI / resmî URL | 10.1145/3538969.3544486 · https://dl.acm.org/doi/10.1145/3538969.3544486 | Crossref | Doğrulandı. ACM sayfası bu ortamdan açılamadı (Cloudflare) |
| Erişim | Kapalı: OpenAlex `is_oa=false`, Unpaywall `is_oa=false`, depoda kopya yok | `openalex_komisarek2022.json`; Unpaywall yanıtı | **Tam metin okunamadı; kurum erişimi gerekli** |
| Veri kümesi adı ve sürümü | Özet: "a refined, real-world dataset collected from an academic network … a direct result from the experience gained by working on and with the SIMARGL2021 dataset". **Özet "Simargl2022" adını geçirmiyor** | OpenAlex özeti | Kısmen doğrulandı. Adın ve Kaggle dosyalarıyla özdeşliğin dayanağı yalnızca Goldschmidt 2025 (ikincil): kaynakçasında Komisarek 2022 girişine `kaggle.com/datasets/h2020simargl/simargl2022` bağlantısı eklenmiş (TXT l.2415–2421) |
| Zaman alanlarının anlamı ve dışa aktarma biçimi | Özette bilgi yok | — | **Doğrulanamadı.** E13'teki sınırlılık korunmalı |

### 2.1 Yeni ve kritik bulgu: Kaggle sayfasının atıf talimatı
Kaggle API kaydına göre (`results/E14/raw/kaggle_simargl2022.json`):

| Alan | Değer |
|---|---|
| Başlık | "Simargl2022" |
| Sahip | H2020 SIMARGL |
| Sürüm | 1 ("Initial release", 13.05.2022) |
| Lisans | CC BY 4.0 |
| Boyut | 4.786.712.457 bayt |

- **Açıklama:** "### Article" başlığı altında Mihailescu vd. 2021 (Sensors) makalesine bağlantı veriyor. Veriyi "Netflow v9 format … 44 unique features" olarak tanımlıyor.
- **Atıf talimatı:** "When using our dataset, please cite our related paper: … The Proposition and Evaluation of the RoEduNet-SIMARGL2021 Network Intrusion Detection Dataset. Sensors 21(13): 4319 (2021)".
- **Komisarek 2022:** Kaggle sayfasında geçmiyor.

**Taslağa etkisi:**
- **Sorunlu ifade:** E13 Özet (l.15) ve Türkçe özet, versiyon farkını XAI-IDS'e ait bir denetim bulgusu gibi sunuyor: "…whereas the paper cites the 2021 dataset paper".
- **Yeni kanıt:** XAI-IDS'in Mihailescu 2021'e atfı, **veri yayıncısının kendi atıf talimatıyla uyumlu**.
- **Ölçülebilir uyuşmazlık nerede:** Kaggle "Simargl2022" sayfasının açıklaması ve atıf talimatı ile dosyaların içeriği arasında. Dosyalarda Mart 2022 kayıtları, 3 sınıf ve 29 özellik + ALERT + ANALYSIS_TIMESTAMP var. Sayfanın atıf verdiği makale ise 44 özellik ve 4 sınıf tanımlıyor.
- **Sonuç:** Bu, ana katkının (A) ilk maddesinin çerçevesini değiştiren **kritik bir kanıt sorunu**. Taslak metni yeniden çerçevelenmeli; öneri `reports/E14_author_decisions.md` D1'de.
- **Önceki aşamalar:** E0–E13 dosyalarında Kaggle sayfasının atıf talimatı kayıtlı değildi (`docs/code_audit.md` l.60 yalnızca README bağlantısını ve dosya adlarını belirtiyor).

---

## 3. Arreche vd. (2026): TON sürüm kontrolü
| Alan | arXiv (E13'te kullanılan) | Yayımlanmış TON sürümü | Karşılaştırma |
|---|---|---|---|
| Kimlik | arXiv:2410.10050**v1**. arXiv API ve abs sayfasına göre **tek sürüm**; 14.10.2024; yorum "24 pages, 4 figures"; journal-ref yok | DOI 10.1109/TON.2026.3731893; IEEE Xplore belge no. 11683633 | — |
| Başlık | "XAI-based Feature Selection for Improved Network Intrusion Detection Systems" | "XAI-Based Feature Selection for Improved Network Intrusion Detection Systems" (Crossref) | Yalnızca büyük/küçük harf farkı |
| Yazarlar | Osvaldo Arreche; Tanish Guntur; Mustafa Abdallah | Arreche, Osvaldo; Guntur, Tanish R.; Abdallah, Mustafa | Aynı kişiler ve sıra; ikinci ad baş harfi farkı |
| Tarih / cilt / sayfa | 14.10.2024 | 2026; cilt 34; s. 7047–7062 (Crossref) | — |
| Özet | arXiv özeti | OpenAlex'teki özet arXiv özetiyle sözcüğü sözcüğüne aynı | OpenAlex özeti arXiv kaynağından almış olabilir; yayımlanmış özet bağımsız olarak doğrulanamadı |
| Özellik tabloları; özellik seçimi sonuçları; L4_SRC_PORT/FLOW_ID bulguları; veri kümesi ve protokol | arXiv TXT l.1722–1741 (SIMARGL tabloları) | **Erişilemedi.** IEEE Xplore boş yanıt; Unpaywall yalnızca arXiv submittedVersion gösteriyor | **Karşılaştırılamadı** |

**Sonuç:**
- Yayımlanmış sürüm bulundu, ancak içeriğine erişilemedi. Sürümlerin aynı olduğu **söylenemez**.
- arXiv'de yalnızca 2024 tarihli v1 olması, hakem süreci sonrası değişikliklerin arXiv'e yansıtılmadığını gösterebilir. Bu bir **olasılıktır, doğrulanmış değildir**.
- E13'teki arXiv sürümü belirtimi ve yazar doğrulama işareti korunmalı. Kurum erişimiyle yayımlanmış sürümün SIMARGL tabloları kontrol edilmeli.

---

## 4. Diğer bibliyografik kayıtlar
Ayrıntı: `results/E14/bibliographic_verification.csv` (28 giriş; alan bazında durum, erişim düzeyi, kanıt URL'si ve kanıt dosyası).

| Kontrol | Sonuç |
|---|---|
| Crossref ile alan bazında karşılaştırma (24 DOI) | 24 girişin hepsinde DOI çözülüyor. Yazar adları ve sırası, başlık, yıl, cilt (varsa) ve sayfa/makale no. taslakla uyumlu |
| Apruzzese 2023 | s. 592–614 → **doğrulandı** (Crossref) |
| Flood 2024 | s. 658–675 → **doğrulandı** (Crossref) |
| Arp 2022 (USENIX) | Resmî USENIX BibTeX: 8 yazar aynı sırada; "31st USENIX Security Symposium (USENIX Security 22)"; 2022; s. 3971–3988; ISBN 978-1-939133-31-1 → **doğrulandı** |
| Pendlebury 2019 (USENIX) | Resmî BibTeX: 5 yazar; "28th USENIX Security Symposium (USENIX Security 19)"; 2019; s. 729–746 → **doğrulandı** |
| Ke 2017 (LightGBM) | Resmî NeurIPS sayfası ve BibTeX: 8 yazar aynı sırada; "Advances in Neural Information Processing Systems 30"; Curran Associates; sayfa alanı **boş** → doğrulandı. Not: resmî sayfa "(NIPS 2017)" diyor; taslakta "(NeurIPS 2017)" |
| nProbe belgesi | URL çalışıyor. Sayfa başlığı "Flow Information Elements — nProbe 10.0 documentation", © 2025, erişim 18.10.2026. FIRST/LAST_SWITCHED "SysUptime (msec)", TOTAL_FLOWS_EXP "Total number of exported flows", FLOW_ID "Serial Flow Identifier" → taslakla uyumlu. **Sınır:** sayfa güncel sürümü (10.0) belgeliyor; 2022 kaydında kullanılan nProbe sürümü bilinmiyor |
| RFC 3954 | Crossref türü "report"; yazar/editör alanı boş. "Claise, B. (Ed.)" bilgisi Crossref'ten doğrulanamadı (RFC sayfasından kontrol edilebilir; düşük risk) |
| D'hooge 2022a | Crossref'te cilt alanı yok; imec kaydı LNCS cilt 13358 ve ISSN 0302-9743 veriyor. Kaynakçaya "LNCS 13358" eklenebilir |
| Sarhan 2021 | Crossref: çevrimiçi 2021, basılı 2022 (cilt 27, sayı 1). Yıl seçimi dergi stiline bağlı |
| Sürüm notları | Cantone, Goldschmidt, Sarhan 2021/2022 ve TON için arXiv sürümleri taslakta belirtiliyor (E13) |

**Ek not (kendi işlemim):** İlk Crossref sorgusunda HTTP User-Agent başlığına hesabına bağlı e-posta adresini yazdım; bu yalnızca bir istekte (Komisarek DOI'si) oldu. Bu dosya silindi; sonraki tüm isteklerde genel bir User-Agent kullanıldı. Projeye etkisi yok, ama paylaşılmaması gereken bir bilgiyi dış bir servise gönderdiğim için bildiriyorum.

---

## 5. Kaynak–iddia eşleştirmesi (özet)
Ayrıntı: `results/E14/claim_source_matrix.csv` (35 iddia; literatür iddiaları ile proje sonuçları ayrı türlerle işaretli).

| Durum | Sayı | İddialar |
|---|---|---|
| Doğrudan destekleniyor | 29 | Literatür: K02, K05, K08–K09, K12–K19, K21–K27. Proje ve belge: K01, K06–K07, K10–K11, K28–K29, K32–K33. Beyan: K35 |
| Kısmen destekleniyor | 3 | K03 (Komisarek: "refined" ve SIMARGL2021 bağı özette var, "Simargl2022" adı yok); **K04 (versiyon farkının XAI-IDS'e ait bulgu olarak sunulması: Kaggle atıf talimatı nedeniyle)**; K30 (TON: yalnızca arXiv v1 için) |
| Yalnızca dolaylı kanıt var | 3 | K20 (Timestamp smell benzerliği: yorum); K31 (TON'a ilişkin proje yorumu); K34 (özgünlük: sistematik olmayan tarama) |
| Doğrulanamıyor | 0 | Ayrı satır yok. Doğrulanamayan kısımlar (TON yayımlanmış sürümü, Komisarek tam metni) K03 ve K30 içinde belirtildi |

---

## 6. Özgünlük ve yorum (erişilen kanıt ölçüsünde)
| Kaynak | E13 katkı iddiasına etkisi |
|---|---|
| D'hooge 2022a (artık tam metin) | Port ve **zaman** metadata alanlarının kısayol adayı olduğu farklı veri kümelerinde gösterilmiş. Bizim katkımız fikir olarak değil, bu veri kümesinde ve dosya/dönem dışı testte kontrollü ölçüm olarak kalmalı (E13 bu çerçevede) |
| E-XAI (Arreche 2024b) | Aynı veri kümesinde açıklama kararlılığı ölçülmüş; katkımız protokoller ve ablasyonlar arası kararlılıkla sınırlı (E13'te belirtiliyor) |
| Cantone 2024 | Kaynak ve hedef portu farklı ele almak önsel bir uygulama olarak mevcut; katkımız kontrollü ampirik ayrıştırma (E13'te belirtiliyor) |
| Goldschmidt 2025 | Veri sürümü bağlantısının tek dayanağı (ikincil) |
| Sarhan 2021/2022 | Kimlik ve port alanlarının önsel çıkarılması yaygın; etkisi test edilmemiş (ön işleme bölümleri, arXiv) |
| TON 2026 (arXiv) | Motivasyon; yayımlanmış sürüm doğrulanmadı |

**Sonuç:**
- E13'ün katkı çerçevesi korunabilir: ana katkı bağımsız denetim; ikincil katkılar kontrollü ablasyon ve dosya/dönem dışı değerlendirme.
- Yeni yöntem veya "ilk çalışma" iddiası yok. Tarama sistematik değil.
- Tek gerekli düzeltme, denetimin veri sürümü maddesinin Kaggle kanıtına göre yeniden çerçevelenmesi.

## 7. Doğrulanamayan noktalar
1. **Komisarek 2022 tam metni** (kapalı erişim): veri kümesinin Kaggle dosyalarıyla özdeşliği, "Simargl2022" adı, zaman alanlarının anlamı ve dışa aktarma biçimi.
2. **TON 2026 yayımlanmış sürümü:** tablolar, özellik seçimi sonuçları, protokol.
3. **D'hooge 2022a yayıncı PDF'inin sayfalaması:** kabul edilmiş sürümle karşılaştırılmadı.
4. **2022 kaydında kullanılan nProbe sürümü.**
5. **RFC 3954 editör bilgisi:** Crossref'te yok.
6. **Sistematik tarama:** Scholar, Scopus, WoS ve IEEE Xplore aranmadı.
