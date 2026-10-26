# E15 — Değişiklik Günlüğü

Tarih: 18 Ekim 2026.

**Dosyalar:**
- Yeni taslak: `reports/E15_manuscript_revision.md`.
- Temel alınan taslak: `reports/E13_manuscript_revision.md` (değiştirilmedi).
- Dayanaklar:
  - `reports/E14_source_verification.md` (**E14-SV**)
  - `reports/E14_author_decisions.md` (**E14-AD**)
  - `results/E14/bibliographic_verification.csv` (**E14-BIB**)
  - `results/E14/claim_source_matrix.csv` (**E14-CSM**)
- Makine okunur özet: `results/E15/change_matrix.csv` (24 satır).

**Yöntem:**
- Taslak, E13 metninden tam metin eşleşmeli 20 değişiklikle üretildi; ardından C14 ifadesi bir kez daraltıldı (§2.3). Her eski ifadenin E13'te tam olarak bir kez bulunması zorunlu tutuldu. Betik, var olan bir E15 dosyasının üzerine yazmayı reddeder.
- Yeni deney, model eğitimi, veri toplama veya hiperparametre araması yapılmadı. Hiçbir sayısal sonuç değiştirilmedi.

## 1. D1, D3 ve D4'ün E14'teki tanımları
| Karar | E14-AD'deki tanım | E15'te yapılan |
|---|---|---|
| **D1** | Veri sürümü maddesinin yeniden çerçevelenmesi. Kaggle "Simargl2022" sayfası Mihailescu 2021'e atıf istiyor; E13 Özet l.15 versiyon farkını XAI-IDS'e ait bulgu gibi sunuyor. Önerilen metin verilmiş; "aynı değişiklik Türkçe özet, §4.1 ve §9 RQ1'de" | Uygulandı (C02–C09). Önerilen metin başlangıç noktası olarak kullanıldı; bir ifade ihtiyatlı hâle getirildi (§2.1) |
| **D3** | D'hooge 2022a erişim ifadeleri: l.55 notu, §2 l.82, §10 ve kaynakça notu "accepted manuscript consulted" olarak; isteğe bağlı "p. 23" | Uygulandı (C10, C11, C13, C15, C18), "p. 23" dahil |
| **D4** | (a) l.77'deki kısayol adayları ifadesine zaman metadata alanları için D'hooge 2022a atfı; (b) §9 RQ3'e hedef port karşıtlığı | Uygulandı: (a) C11, C12; (b) C14, açıklama test edilmedi olarak işaretlendi |

## 2. Değişiklikler
### 2.1 D1: veri sürümü ve kaynak atfı
| ID | Bölüm | Önceki ifade (özet) | Yeni ifade (özet) | Gerekçe | Dayanak | Kanıt düzeyi |
|---|---|---|---|---|---|---|
| C02 | Özet (A) madde 1 | Dosyalar Komisarek 2022'ye bağlanıyor, "whereas the paper cites the 2021 dataset paper" | Kaggle sayfası 44 özellik tanımlıyor ve Mihailescu 2021'e atıf istiyor; XAI-IDS bu makaleye atıf yapıyor. Dosyalar Mart 2022 kayıtları, 3 sınıf, 31 ortak sütun içeriyor; tanımla uyuşmuyor. İnceleme Komisarek 2022'ye bağlıyor; tam metin okunamadı | Eski ifade XAI-IDS'e atıf hatası yüklüyordu | E14-SV §2.1; `results/E14/raw/kaggle_simargl2022.json`; E14-CSM K04 | Yayıncı metadatası + proje veri denetimi + ikincil kaynak + özet |
| C03, C04 | §2 madde 1; §3 Katkı A | "data version" | "data provenance (dataset page, cited dataset paper and file content)" | Terim tutarlılığı | E14-AD D1 | Yalnızca ifade |
| C05 | §4.1 | "Which dataset this is" (Komisarek tanımı + Mihailescu tanımı tek maddede) | Üç ayrı madde: (1) dataset sayfasının söyledikleri (yayıncı metadatası); (2) atıf yapılan makalenin tanımı; (3) diğer kaynaklar (inceleme; Komisarek özeti "Simargl2022" adını geçirmiyor; tam metin okunamadı). Dosya içeriği gözlemi ayrı maddede kaldı ("What the 19 files contain") | Yayıncı açıklamaları ile doğrudan dosya gözlemlerini ayırmak | E14-SV §2, §2.1; Goldschmidt TXT l.2415–2421; OpenAlex özeti | Yayıncı metadatası + tam metin (Mihailescu) + ikincil kaynak + özet |
| C06 | §4.1 (yeni madde) | — | "Observed metadata inconsistency": dosya içeriği ile sayfa tanımı ve atıf istenen makale uyuşmuyor. Hangi tanımın doğru olduğu ve XAI-IDS atfının yanlış olduğu kanıtlanmıyor; XAI-IDS sayfanın talimatını izliyor | Talep madde 3.4–3.5 | E14-SV §2.1 | Yayıncı metadatası + proje veri denetimi |
| C07 | §9 RQ1 | "the data version" | "an inconsistency between the dataset page's description and citation and the content of the files" | D1 | E14-AD D1 | Aynı |
| C08 | §11 Sonuç | "its metrics, data version, …" | "its metrics, the provenance of its data, …" | D1 | E14-AD D1 | Yalnızca ifade |
| C09 | Türkçe Özet (A) madde 1 | "makale ise 2021 veri kümesi yayınına atıf yapmaktadır" | İngilizce özetle aynı yeni çerçeve | D1 | E14-AD D1 | C02 ile aynı |
| C20 | Software and data | Kaggle URL (CC BY 4.0) | Sahip, sürüm 1, 13 Mayıs 2022, erişim 18 Ekim 2026 eklendi | Veri sayfası kaydının izlenebilirliği | `kaggle_simargl2022.json` | Yayıncı metadatası |

**E14 önerisinden bilinçli sapma:**
- E14-AD D1'deki "but that paper describes a different release" ifadesi kullanılmadı. Yerine "which does not match that description" yazıldı.
- **Gerekçe:** "farklı sürüm" demek, iki tanımın farklı veri sürümlerine ait olduğunu kesinleştirir. Kanıt yalnızca tanım ile dosya içeriği arasındaki uyuşmazlığı gösteriyor; Komisarek tam metni okunmadan sürüm ilişkisi kesinleşmez.

**Komisarek kaynakça notu (C19):** "[AUTHOR VERIFICATION REQUIRED: bibliographic details]" kaldırıldı. Yazarlar, başlık, yıl, ARES 2022, s. 1–8 ve DOI E14'te Crossref ile doğrulandı (E14-BIB). "abstract consulted; full text not accessed" notu korundu.

### 2.2 D3: D'hooge 2022a erişim durumu
| ID | Bölüm | Önceki | Yeni | Dayanak | Kanıt düzeyi |
|---|---|---|---|---|---|
| C10 | §1, madde 1 | İki alıntı, sayfa yok | Aynı alıntılar, "(D'hooge et al., 2022a, p. 23)" | E14-SV §1; `docs/literature/E14/DHooge2022a_DIMVA_accepted.pdf` | Tam metin (kabul edilmiş sürüm; basılı sayfalama). Yayıncı PDF'i karşılaştırılmadı |
| C11 | §2, D'hooge 2022a maddesi | "(Abstract consulted; full text not accessed.)" | "(Accepted manuscript consulted via the institutional repository; page numbers follow its printed pagination.)" | E14-SV §1 | Erişim kaydı |
| C13 | §2 sonu | "two key sources … abstract level only" | Yalnızca Komisarek 2022 özet düzeyinde; D'hooge tam metnine erişim taramayı sistematik yapmıyor | E14-SV §1, §7 | Erişim kaydı |
| C15 | §10 Literature coverage | "Two key sources … abstract level only" | Tarama sistematik değil; dört veri tabanı aranmadı; Komisarek yalnızca özet; D'hooge kabul edilmiş sürümle (yayıncı sürümü karşılaştırılmadı); TON yayımlanmış sürümüne erişilemedi | E14-SV §1, §3, §7 | Erişim kaydı |
| C18 | Kaynakça | "(abstract consulted)" | "(accepted manuscript consulted: imec deposu bağlantısı)" | `results/E14/raw/imec_pid.json` | Depo kaydı |

**Alıntıların kapsamı:** İki alıntı yalnızca hedef portun kısayol adayı olduğu ve ilişkinin veri kümesi içinde anlamlı olduğu bağlamında kullanılıyor. Kaynağın bütün sonuçlarını veya bizim deneylerimizi doğruluyormuş gibi genişletilmedi.

### 2.3 D4: tam metindeki ek bulgular
| ID | Bölüm | Değişiklik | Değerlendirme | Dayanak |
|---|---|---|---|---|
| C11 (devamı) | §2, D'hooge 2022a maddesi | Zaman damgası türü metadata alanları tek başına yaklaşık %70 ile %85'in üzeri arasında doğruluk veriyor; modeller saldırı zaman aralıklarını öğreniyor (s. 37). Literatür bağlamı olarak, dolaylı anlatımla | **Eklendi.** Sayaç/zaman benzeri alanlara odaklanan bir makale için doğrudan ilgili literatür. Bizim deney sonucumuz olarak sunulmadı | Kabul edilmiş sürüm s. 37 |
| C12 | §2 Position of this work | "ports and identifier-like fields" → "ports, IP addresses and timestamp-like metadata fields are recognised shortcut candidates (D'hooge et al., 2022a)" | **Eklendi.** Özgünlük sınırını kaynakla destekliyor; katkı iddiasını daraltıyor, genişletmiyor | s. 23 (özet: "or any other metadata feature"), s. 34 (source IP), s. 37 (destination IP, time features) |
| C14 | §9 RQ3 | D'hooge (s. 37): hedef portu kullanan modeller, önceden belirlenmiş test kümeleri görülmemiş portlarda yeni saldırılar içerdiğinde daha kötü sonuç veriyor. Bizim testimiz tek ağda ve her dönemde aynı saldırgan ve kurban adresleriyle; bunun farkı açıklayıp açıklamadığı **test edilmedi** | **Eklendi, ihtiyatlı.** "Veri kümesi içi" sınırlamasını literatürle bağlıyor. Olası açıklama varsayım olarak değil, test edilmemiş bir koşul olarak yazıldı. "Aynı saldırgan ve kurban adresleri" E3 bulgusu: her saldırı sınıfında tek kaynak; DoS'ta tek hedef | Kabul edilmiş sürüm s. 37; `results/data_audit/e3_diagnostics.json` (`top_ip_shares_by_class`) |

**Dikkat edilen nokta (C14):** PortScan'in hedef adresleri birden fazla (en büyük pay %9,8). "Same attacker and victim addresses" ifadesi saldırgan için kesin, kurban için DoS'ta kesin; PortScan'de kurban kümesi aynı ağ içinde. Bu nedenle cümle §4.3'e gönderme yapıyor; ayrıntı orada betimsel olarak var ("All DoS flows go from one source to one destination address, and all PortScan flows originate from one source address"). Bu nedenle ifade E15'te daraltıldı: "with the same attacker address per attack class (and, for DoS, the same victim address) in every period".

### 2.4 Veri paylaşımı ve mahremiyet (E14-AD §C)
| ID | Bölüm | Önceki | Yeni |
|---|---|---|---|
| C16 | §5 Reproducibility | "…are archived at [REPOSITORY URL]" | "…are to be archived at [REPOSITORY URL]. Whether raw or row-level data will be shared has not been decided (see Declarations)." |
| C17 | Declarations, veri erişimi | Yer tutucu + "the Kaggle data are CC BY 4.0" | Yer tutucu + dosyaların IP adresi içerdiği + ham veya satır düzeyinde paylaşımın YAZAR/KURUM KARARI gerektirdiği + lisansın tek başına IP adreslerini paylaşmak için yeterli gerekçe sayılmadığı |

Hiçbir veri bir depoya yüklenmedi; ham veri paylaşımı etkinleştirilmedi.

## 3. Korunan önemli ifadeler
| Konu | Durum |
|---|---|
| Tüm sayısal sonuçlar, Tablo 2–4, özetlerdeki sayılar | **Korundu.** `results/E15/numeric_check_E15.py` 147/151 doğrulandı (E13 ile aynı). Tablo 2–4 metin olarak E13 ile birebir aynı. Sayı karşılaştırmasında E13'teki hiçbir değer kaybolmadı |
| E0 ve E1–E9 protokol ayrımı (§4.2, §5.1, §5.2, §6.1, §10) | **Korundu** |
| TON 2026: arXiv sürümü belirtimi ve `[AUTHOR VERIFICATION REQUIRED]` | **Korundu.** Sürümlerin aynı olduğu iddia edilmiyor |
| Zaman alanlarının takvim zamanı olarak doğrulanmadığı | **Korundu** |
| "Not systematic" beyanı | **Korundu ve genişletildi** (C13, C15) |
| Özgünlük çerçevesi: yeni yöntem yok, "ilk çalışma" yok | **Korundu**; D4 ile daraltıldı |
| Yazar, kurum, dergi, depo, DOI ve beyan yer tutucuları | **Korundu**; uydurma bilgi yok |

## 4. Uygulanmayan E14 önerileri
| E14-AD | Öneri | Neden uygulanmadı |
|---|---|---|
| D6 | Ke 2017 "NIPS 2017" adı | Biçim kararı; dergi stiline bağlı |
| D7 | D'hooge 2022a için "LNCS 13358" | Biçim kararı; isteğe bağlı |
| D8 | nProbe erişim tarihi | `[ACCESS DATE]` yer tutucusu yazar tarafından doldurulmalı. E14 kontrol tarihi (18.10.2026) ve sürüm (10.0) `E15_remaining_issues.md` listesinde öneri olarak duruyor |
| D10 | Sarhan 2021 yılı | Dergi stiline bağlı |
| D2, D5, D9 | Tam metinler ve sistematik tarama | Dış erişim gerektiriyor |

## 5. Yeni kaynak
Yeni kaynakça girişi eklenmedi. Kaggle veri sayfası zaten "Software and data" satırındaydı; yalnızca sürüm ve erişim bilgisi eklendi (kanıt: `results/E14/raw/kaggle_simargl2022.json`).
