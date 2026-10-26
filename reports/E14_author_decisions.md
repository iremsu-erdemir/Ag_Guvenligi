# E14 — Yazar ve Danışman Kararları

Tarih: 18 Ekim 2026. Her madde için: gereken karar, öneri ve **karar verilmezse uygulanacak ihtiyatlı seçenek**. Hiçbir bilgi uydurulmadı. E13 taslağı değiştirilmedi; metin önerileri bir sonraki taslakta (ör. E15) uygulanmak üzere.

## A. Kaynak ve kanıt kararları
| # | Konu | Gereken karar | Öneri | Karar verilmezse |
|---|---|---|---|---|
| D1 | **Veri sürümü maddesinin çerçevesi (kritik).** Kaggle "Simargl2022" sayfası kullanıcılardan Mihailescu 2021'e atıf yapmalarını istiyor (`results/E14/raw/kaggle_simargl2022.json`). E13 Özet l.15 ise versiyon farkını XAI-IDS'e ait bir bulgu gibi sunuyor | Maddenin yeniden çerçevelenmesi | Önerilen İngilizce metin: "The code reads the files distributed on Kaggle as 'Simargl2022' (March 2022 captures; three classes; 31 common columns). The Kaggle page asks users to cite the 2021 dataset paper (Mihailescu et al., 2021), which XAI-IDS cites, but that paper describes a different release (44 features; four classes). A dataset survey attributes Simargl2022 to a later paper (Komisarek et al., 2022; Goldschmidt & Chudá, 2025)." Aynı değişiklik Türkçe özet, §4.1 ve §9 RQ1'de yapılmalı | Uyuşmazlık yalnızca betimsel olarak verilir ("files differ from the release described in the cited paper"). XAI-IDS'e kusur atfeden ifade kullanılmaz |
| D2 | Komisarek 2022 tam metni | Kurum erişimiyle tam metnin edinilmesi | Tam metinden şunlar kontrol edilmeli: veri kümesi adı, dosya ve sınıf yapısı, FIRST/LAST_SWITCHED'ın dışa aktarım biçimi, saldırı zamanlaması | E13'teki sınırlılık korunur: "abstract consulted; full text not accessed". Zaman alanları doğrulanmamış kalır |
| D3 | D'hooge 2022a erişim ifadeleri | Kabul edilmiş sürüme dayalı atfın kabulü | E13 l.55 "(Abstract consulted; full text not accessed)", §2 l.82, §10 ve kaynakça notu güncellenmeli: "accepted manuscript consulted (institutional repository)". İsteğe bağlı: alıntılara "p. 23" eklenmesi | Alıntılar özette de birebir geçtiği için korunabilir; erişim ifadesi "abstract and accepted manuscript" olarak yazılır |
| D4 | D'hooge 2022a'nın zaman metadata ve hedef port bulguları (s. 37) | Tartışmaya eklenip eklenmeyeceği | (a) l.77'deki "recognised shortcut candidates" ifadesine zaman metadata alanları için D'hooge 2022a atfı. (b) §9 RQ3'e karşıtlık: D'hooge'da hedef port hazır bölmelerde zarar görüyor; bizim aynı ağdaki dosya/dönem dışı testimizde yanlış alarmı azalttı. Bu, bulgunun veri kümesi içi olduğunu destekliyor | Ekleme yapılmaz; mevcut sınırlama ("within-dataset … not a recommendation") yeterli kabul edilir |
| D5 | TON 2026 yayımlanmış sürümü | Kurum erişimiyle SIMARGL tablolarının karşılaştırılması | Karşılaştırma yapılana kadar arXiv belirtimi ve `[AUTHOR VERIFICATION REQUIRED]` işareti korunmalı | İddia yalnızca "arXiv version (v1, 2024)" için yapılır; yayımlanmış sürüme ilişkin hiçbir şey söylenmez |
| D6 | Ke 2017 yayın adı | "NeurIPS 2017" mi, resmî sayfadaki "NIPS 2017" mi? | Resmî ad "Advances in Neural Information Processing Systems 30"; parantezli kısaltma dergi stiline bırakılabilir | Kısaltma kaldırılır; yalnızca resmî ad yazılır |
| D7 | D'hooge 2022a kaynakçasına "LNCS 13358" eklenmesi | Biçim kararı | imec kaydına göre eklenebilir; Crossref'te cilt alanı yok | Mevcut biçim korunur |
| D8 | nProbe atfı | Erişim tarihi ve sürüm | "nProbe 10.0 documentation, accessed 18 October 2026" ve 2022 kaydında kullanılan sürümün bilinmediği notu | `[ACCESS DATE]` yer tutucusu kalır; gönderimden önce doldurulmalı |
| D9 | Sistematik tarama | Gönderimden önce yapılıp yapılmayacağı | Kurum erişimiyle hedefli Scholar/Scopus/WoS/IEEE Xplore araması: Simargl2022 kullanan çalışmalar ve port ablasyonu | "In the sources we examined" sınırlaması ve "not systematic" beyanı korunur |
| D10 | Sarhan 2021 yılı | 2021 (çevrimiçi) mi, 2022 (basılı) mı? | Dergi stiline göre | 2021 korunur (Crossref "issued" tarihi) |

## B. Gönderim bilgileri (uydurulmayacak; yazar veya danışmandan gelmeli)
| # | Bilgi | Taslaktaki durum | Karar verilmezse |
|---|---|---|---|
| G1 | Yazar adları ve sırası | `[AUTHOR NAMES]` | Gönderilemez |
| G2 | Kurum ve bölüm bilgileri | `[AFFILIATIONS]` | Gönderilemez |
| G3 | Sorumlu yazar ve iletişim | `[EMAIL]` | Gönderilemez |
| G4 | Yazar katkıları (ör. CRediT) | Declarations yer tutucusu | Gönderilemez (çoğu dergi zorunlu tutuyor) |
| G5 | Fon desteği | Yer tutucu | Fon yoksa "no specific funding" beyanı yazarca onaylanmalı |
| G6 | Çıkar çatışması | Yer tutucu | Yazarca beyan edilmeli |
| G7 | Veri ve kod erişilebilirliği | Yer tutucu | Bkz. G13 |
| G8 | Etik onay | Yer tutucu | İnsan veya hayvan katılımcı yok; kamuya açık, CC BY 4.0 lisanslı ağ akışı verisi. "Not applicable" gerekçesi yazar veya kurum tarafından onaylanmalı (verinin IP adresleri içerdiği not edilmeli) |
| G9 | Teşekkür | Yok | Boş bırakılabilir; yazar kararı |
| G10 | Depo adresi | `[REPOSITORY URL]` | Gönderilemez (taslak tekrarlanabilirliği depoya bağlıyor) |
| G11 | Arşiv DOI'si | `[ARCHIVAL DOI]` | Hakem aşaması için depo yeterli olabilir; yayın için gerekli |
| G12 | Hedef dergi | `[TARGET JOURNAL/CONFERENCE]` | Şablon, sözcük sınırı, atıf stili ve beyanlar belirlenemez |
| G13 | Dergiye özgü beyanlar (yapay zekâ kullanımı, veri beyanı vb.) | Yer tutucu | Hedef dergiye göre |

## C. Veri paylaşımı ve lisans
- **Lisans:** Kaggle kaydına göre lisans **CC BY 4.0** (`kaggle_simargl2022.json`). CC BY 4.0 atıf koşuluyla yeniden dağıtıma genel olarak izin verir.
- **Kişisel veri:** Dosyalar IP adresleri içeriyor (IPV4_SRC_ADDR, IPV4_DST_ADDR); bunlar akademik bir ağın adresleri.
- **Önerilen ihtiyatlı seçenek:**
  - Ham dosyalar yeniden yayımlanmaz.
  - Depoda kod, konfigürasyonlar, örneklem kimlikleri (dosya + satır indeksi veya karma), SHA-256 kayıtları ve türetilmiş özet tablolar paylaşılır.
  - Kullanıcı ham veriyi Kaggle'dan indirir.
- **Ham veri veya türetilmiş satır düzeyinde veri yayımlanacaksa:**
  - CC BY 4.0 atıf koşulu: Kaggle sayfası ve sayfanın istediği Mihailescu 2021 atfı.
  - IP adresleri ve kurum politikası yazar veya danışman tarafından değerlendirilmeli.

## D. İçerik ve biçim kararları (E13'ten devreden)
- **Başlık seçimi:** alternatifler `reports/E13_remaining_issues.md` §2'de.
- **Özgün yazarlarla paylaşım ve ton:** `[AUTHOR DECISION REQUIRED]`.
- **Örneklem ve yöntem yeterliliği:** %1 örneklem, varsayılan hiperparametreler ve dört uygun katlama hedef dergi için yeterli mi? (danışman kararı).
- **Düzyazı:** Madde işaretli yazımın düzyazıya çevrilmesi.
- **Önceki raporlara not:** E3 ve E5 raporlarına düzeltme notu eklenmesi.
