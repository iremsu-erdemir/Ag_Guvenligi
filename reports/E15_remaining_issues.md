# E15 — Çözülmemiş Konular

Tarih: 18 Ekim 2026 · Taslak: `reports/E15_manuscript_revision.md`

**Etiketler:**
- **BLOCKER**: gönderimi engeller.
- **AUTHOR DECISION**: yazar kararı.
- **ADVISOR/INSTITUTION**: danışman veya kurum kararı ya da kurum erişimi.
- **OPTIONAL**: isteğe bağlı.

Hiçbir bilgi tahminle doldurulmadı.

## 1. Kaynak ve erişim
| # | Konu | Etiket | Durum |
|---|---|---|---|
| S1 | **Komisarek vd. 2022 tam metni** (ACM, kapalı erişim) | ADVISOR/INSTITUTION | Doğrulanamadı. Belirsiz kalanlar: Kaggle dosyalarıyla özdeşlik, "Simargl2022" adı, sınıf ve sütun yapısı, FIRST/LAST_SWITCHED'ın dışa aktarım biçimi, saldırı zamanlaması. Taslak bu kaynağa yalnızca özet düzeyinde dayanıyor ve bunu belirtiyor |
| S2 | **Arreche vd. 2026 (TON) yayımlanmış sürümü** | ADVISOR/INSTITUTION | Doğrulanamadı. Tablolar ve L4_SRC_PORT/FLOW_ID bulguları yalnızca arXiv v1'de doğrulandı. Taslakta `[AUTHOR VERIFICATION REQUIRED]` işareti var |
| S3 | **Kaggle sayfası ile dosya içeriği arasındaki uyuşmazlık** | AUTHOR DECISION | Taslak uyuşmazlığı betimsel olarak sunuyor. Veri yayıncısına (H2020 SIMARGL) sorulup sorulmayacağı yazar kararı. Hangi tanımın doğru olduğu çözülmedi |
| S4 | **D'hooge 2022a yayıncı PDF'i** | OPTIONAL | Kabul edilmiş sürüm okundu; sayfalar onun basılı sayfalamasından (s. 23, 34, 37). Yayıncı PDF'iyle karşılaştırılmadı |
| S5 | **Sistematik literatür taraması** (Scholar, Scopus, WoS, IEEE Xplore) | ADVISOR/INSTITUTION | Yapılmadı. Taslakta "not systematic" ve "in the sources we examined" sınırlamaları var |
| S6 | **2022 kaydında kullanılan nProbe sürümü** | OPTIONAL | Bilinmiyor. Belge tanımları güncel sürüm (10.0) sayfasından |
| S7 | C14 ifadesi (saldırgan ve kurban adresleri) | Çözüldü | E15'te "same attacker address per attack class (and, for DoS, the same victim address)" olarak daraltıldı |

## 2. Kaynakça biçimi
| # | Konu | Etiket | Not |
|---|---|---|---|
| F1 | nProbe `[ACCESS DATE]` | BLOCKER (gönderimden önce) | E14 kontrolü 18.10.2026'da nProbe 10.0 belgesi üzerinde yapıldı. Tarih yazar tarafından onaylanıp girilmeli |
| F2 | Ke 2017: "NeurIPS 2017" ve resmî "NIPS 2017" | OPTIONAL | Dergi stiline göre |
| F3 | D'hooge 2022a: "LNCS 13358" eklenmesi | OPTIONAL | imec kaydına dayanıyor |
| F4 | Sarhan 2021: 2021 (çevrimiçi) mi 2022 (basılı) mı | OPTIONAL | Dergi stiline göre |
| F5 | RFC 3954 editör bilgisi (Crossref'te yok) | OPTIONAL | RFC sayfasından kontrol edilebilir |
| F6 | Yazılım atıf biçimi | AUTHOR DECISION | Dergiye bağlı |

## 3. Yazarlık ve dergi
| # | Bilgi | Etiket |
|---|---|---|
| A1 | Yazar adları ve sırası | BLOCKER · AUTHOR DECISION |
| A2 | Kurum ve bölüm bilgileri | BLOCKER · AUTHOR DECISION |
| A3 | Sorumlu yazar ve iletişim | BLOCKER · AUTHOR DECISION |
| A4 | Yazar katkıları (ör. CRediT) | BLOCKER · AUTHOR DECISION |
| A5 | Fon desteği | BLOCKER · AUTHOR DECISION |
| A6 | Çıkar çatışması | BLOCKER · AUTHOR DECISION |
| A7 | Teşekkür | OPTIONAL · AUTHOR DECISION |
| A8 | Hedef dergi; şablon, sözcük sınırı, atıf stili | BLOCKER · AUTHOR DECISION |
| A9 | Dergiye özgü beyanlar (ör. üretken yapay zekâ kullanımı) | BLOCKER · AUTHOR DECISION |
| A10 | Başlık seçimi (çalışma başlığı nihai değil; alternatifler `reports/E13_remaining_issues.md` §2) | AUTHOR DECISION |
| A11 | Bulguların XAI-IDS yazarlarıyla paylaşılması ve ton | AUTHOR DECISION |
| A12 | Düzyazıya çevirme (madde işaretli yazım) | AUTHOR DECISION |
| A13 | %1 örneklem, varsayılan hiperparametreler ve dört uygun katlamanın hedef dergi için yeterliliği | ADVISOR/INSTITUTION |

## 4. Veri paylaşımı, etik ve mahremiyet
| # | Konu | Etiket | Not |
|---|---|---|---|
| P1 | Depo adresi | BLOCKER · AUTHOR DECISION | `[REPOSITORY URL]` |
| P2 | Arşiv DOI'si | BLOCKER (yayın için) · AUTHOR DECISION | `[ARCHIVAL DOI]` |
| P3 | **Ham veya satır düzeyinde veri paylaşımı** | ADVISOR/INSTITUTION | Karara bağlanmadı. Dosyalarda IP adresleri var (IPV4_SRC_ADDR, IPV4_DST_ADDR). CC BY 4.0 lisansı tek başına IP adreslerini paylaşmak için yeterli gerekçe sayılmadı. İnsan değerlendirmesi ve kurum veya danışman kararı gerekli |
| P4 | Ham veri yerine paylaşılabilecekler | AUTHOR DECISION | Seçenekler aşağıda |
| P5 | Etik beyanı | ADVISOR/INSTITUTION | İnsan veya hayvan katılımcı yok; kamuya açık veri. Ancak IP adresleri nedeniyle "not applicable" gerekçesi kurum veya danışman tarafından onaylanmalı |

**P4 seçenekleri: yararları ve sınırları**

| Seçenek | Yarar | Sınır |
|---|---|---|
| Kod ve konfigürasyonlar | Protokolü tekrarlanabilir kılar | Veri olmadan sonuç üretmez |
| Örneklem kimlikleri (dosya + satır indeksi veya satır karması) | Kullanıcı Kaggle'dan indirdiği veriyle aynı örneklemi kurabilir | Kaggle sayfası değişirse veya kaldırılırsa çalışmaz. Satır karmaları içerik hakkında bilgi sızdırabilir (düşük olasılık; değerlendirilmeli). Kimlikler, kişisel veri içeren kaynağa bağımlılığı ortadan kaldırmaz |
| SHA-256 parmak izleri | Dosya bütünlüğünü doğrular | Veri sağlamaz |
| Türetilmiş özet tablolar | Sonuçları denetlenebilir kılar | Yeniden eğitim için yetmez |

Bu seçeneklerin hiçbiri tek başına mahremiyet veya yeniden üretilebilirlik sorununu kendiliğinden çözmez.

## 5. Eski raporlara not (E13'ten devreden)
| # | Konu | Etiket |
|---|---|---|
| R1 | E3 raporundaki "sabit günlük pencereler" ve E5 raporundaki 17 Mart ifadesine düzeltme notu eklenmesi | AUTHOR DECISION |
| R2 | E0–E13 raporlarında Kaggle atıf talimatının kayıtlı olmaması: bu bulgu ilk kez E14'te kaydedildi | OPTIONAL (bilgi notu) |
