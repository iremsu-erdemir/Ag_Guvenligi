# E13 — Yazar veya Danışmanın Çözmesi Gereken Konular

Tarih: 18 Ekim 2026 · İlgili taslak: `reports/E13_manuscript_revision.md`. Bu maddeler bu ortamda çözülemez veya yazar kararı gerektirir. Hiçbiri tahminle doldurulmadı.

## 1. Yazar ve dergi bilgileri (gönderimi engeller)
| # | Konu | Taslaktaki yer tutucu |
|---|---|---|
| 1.1 | Yazar adları, kurumlar, sorumlu yazar e-postası | `[AUTHOR NAMES]`, `[AFFILIATIONS]`, `[EMAIL]` |
| 1.2 | Hedef dergi veya konferans. Biçim, sözcük sınırı, atıf stili ve beyan türleri buna bağlı | `[TARGET JOURNAL/CONFERENCE]` |
| 1.3 | Kod, konfigürasyon, koşu başına sonuçlar ve SHA-256 kayıtları için depo adresi ve arşiv DOI'si. Taslak tekrarlanabilirliği bu depoya bağlıyor | `[REPOSITORY URL]`, `[ARCHIVAL DOI]` |
| 1.4 | Dergi beyanları: yazar katkıları (CRediT), finansman, çıkar çatışması, veri ve kod erişimi, üretken yapay zekâ kullanımı, etik | "Declarations" bölümündeki yer tutucular |
| 1.5 | Yazılım atıf biçimi | `[Software citation format as required by the venue]` |
| 1.6 | Ham verinin yeniden dağıtımı: Kaggle verisi CC BY 4.0. Depoda yalnızca örneklem kimlikleri mi, türetilmiş veri mi paylaşılacak? | Veri erişimi beyanı |

## 2. Başlık seçimi (yazar kararı)
Taslakta çalışma başlığı kullanıldı ve **nihai değil** olarak işaretlendi.

1. **Çalışma başlığı:** "Auditing Identifier-Like Features in an Explainable Network Intrusion Detection Pipeline"
2. "An Independent Audit of the XAI-IDS Pipeline and Its RoEduNet-SIMARGL (Simargl2022) Data: Identifier-Like Features Under Random-Split and Export-File Hold-Out Evaluation"
3. "Auditing a Published Explainable NIDS Pipeline: Identifier-Like Features, Ablation and Export-File Hold-Out on Simargl2022 Data"
4. "Reproducing and Auditing an Explainable Intrusion Detection Pipeline: Identifier-Like Features in RoEduNet-SIMARGL Flow Data"

**Not:**
- 2 ve 3 numaralı başlıklar yayımlanmış çalışmanın ve veri sürümünün adını doğrudan veriyor; ton kararı (madde 4.1) ile birlikte değerlendirilmeli.
- 1 numaralı başlık veri sürümünü belirtmiyor; dergi alt başlık istiyorsa veri adı eklenebilir.

## 3. Tam metin ve dış kaynak erişimi
| # | Kaynak | Mevcut erişim | Neden gerekli |
|---|---|---|---|
| 3.1 | D'hooge vd. 2022a (DIMVA) | Yalnızca özet; özet metni yerelde arşivlenmedi | Giriş'te iki doğrudan alıntı ("prime target for shortcut learning", "only meaningful within the dataset") ve "%70–100" ifadesi; hedef port tartışması |
| 3.2 | Komisarek vd. 2022 (ARES) | Yalnızca özet; yerel künye kaydı yok (kaynakçada doğrulama işareti var) | Veri sürümü iddiası; Kaggle dosyalarıyla aynı veri olup olmadığı; FIRST/LAST_SWITCHED'ın dışa aktarım biçimi ve saldırı zamanlaması. Zaman alanları burada doğrulanabilirse gelecek çalışmadaki zamansal değerlendirme mümkün olur |
| 3.3 | Arreche vd. 2026 (IEEE TON), yayımlanmış sürüm | Yalnızca arXiv:2410.10050 | L4_SRC_PORT ve FLOW_ID içeren top-feature tabloları (taslakta doğrulama işareti var) |
| 3.4 | Cantone 2024, Goldschmidt 2025, Sarhan 2021/2022, yayımlanmış sürümler | arXiv sürümleri; taslakta belirtildi | Atıf yapılan ifadelerin aynı olduğunun teyidi (düşük risk) |
| 3.5 | Apruzzese 2023 ve Flood 2024 sayfa numaraları; Arp 2022, Pendlebury 2019 (USENIX) ve Ke 2017 (NeurIPS) bibtex kayıtları | Yerelde yok | Künye doğruluğu (düşük risk) |
| 3.6 | nProbe belge sayfası | Erişim tarihi yok | `[ACCESS DATE]` |
| 3.7 | Sistematik literatür taraması (Scholar, Scopus, WoS, IEEE Xplore) | Bu ortamdan erişilemedi | "In the sources we examined … we did not find" ifadelerinin kapsamı; özellikle Simargl2022 kullanan başka çalışmalar ve kaynak/hedef port ablasyonu |
| 3.8 | Kaggle "Simargl2022" sayfasının sürümü ve indirme tarihi | Kaydedilmemiş olabilir | Veri sürümünün tekrarlanabilirliği |

## 4. Yazar kararı gerektiren içerik noktaları
| # | Konu | Durum |
|---|---|---|
| 4.1 | Bulguların XAI-IDS yazarlarıyla paylaşılması ve makalenin tonu | `[AUTHOR DECISION REQUIRED]` (§9 RQ1) korunuyor |
| 4.2 | E5 raporundaki 17 Mart ifadesine ve E3 raporundaki "sabit günlük pencereler" ifadesine düzeltme notu eklenmesi | Eski raporlar değiştirilmedi; karar yazara ait |
| 4.3 | %1 örneklem, ayarlanmamış hiperparametreler ve dört uygun katlama, hedef dergi için yeterli mi? | Sınırlılık olarak raporlanıyor. Yeni deney E13 kapsamı dışında; danışman kararı |
| 4.4 | E0'da ayrıca koşulan R_paperHP ve temiz (C) varyantları taslakta raporlanmıyor | `reports/E0_report.md`'de mevcut; ek materyal olarak eklenip eklenmeyeceği yazar kararı |
| 4.5 | Makale uzunluğu ve madde işaretli yazım | Taslak denetim kolaylığı için çok sayıda madde işareti kullanıyor; hedef derginin üslubuna göre düzyazıya çevrilmesi gerekebilir |

## 5. Bu ortamda doğrulanamayan iddialar (taslakta sınırlarıyla birlikte duruyor)
- FIRST/LAST_SWITCHED'ın epoch/takvim zamanı yorumu. Taslak bu alanları takvim zamanı olarak kullanmıyor; saat aralıkları "unvalidated epoch reading" koşuluyla veriliyor.
- LightGBM'in dosya dışı PortScan başarısızlığının nedeni: "consistent with, but do not demonstrate".
- 15 Mart DoS profilinin nedeni (saldırı yapılandırması, kayıt koşulları veya etiketleme). Taslak nedeni bilinmiyor olarak sunuyor.
- E9'daki başarısız SHAP koşusunun nedeni.
- XAI-IDS LightGBM top-15 farkının nedeni ve hangi kod sürümünün hangi yayımlanmış sonucu ürettiği.
- Hedef portun başka ağlara aktarılabilirliği.

## 6. Gönderime hazırlık değerlendirmesi
**Bilimsel içerik:** E12'nin metinsel ve teknik düzeltmeleri uygulandı. Sayısal kontrol E13 taslağına karşı yeniden çalıştırıldı (`results/E13/integrity_check.md`).

**Gönderime hazır değil.** Madde 1'deki yazar ve dergi bilgileri ile beyanlar eksik. Madde 3.1–3.3'teki kaynaklar doğrulanmadan iki doğrudan alıntı, veri sürümü ifadesi ve TON 2026 iddiası yalnızca özet veya ön baskı düzeyinde kanıta dayanıyor.
