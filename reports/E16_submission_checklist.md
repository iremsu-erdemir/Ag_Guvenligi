# E16 — Gönderim Öncesi Kontrol Listesi

Tarih: 18 Ekim 2026 · Taslak: `reports/E15_manuscript_revision.md`

**Durum kodları:**
- `DONE`
- `PENDING AUTHOR`
- `PENDING ADVISOR/INSTITUTION`
- `PENDING EXTERNAL ACCESS`
- `PENDING JOURNAL SELECTION`
- `NOT APPLICABLE — JUSTIFICATION NEEDED`

## Bilimsel içerik
| Madde | Durum | Kanıt |
|---|---|---|
| Sayısal sonuçlar kaynak dosyalarla uyumlu | DONE | `results/E15/numeric_claim_check_E15.csv` (147/151; kalan 4 kayıt E13'te kaldırılmış eski ifadelere ait) |
| E0 ve E1–E9 protokolleri ayrı anlatılıyor | DONE | E15 §4.2, §5.1–5.2, §6.1, §10 |
| Takvim zamanı, sızıntı ve nedensellik iddiası yok | DONE | E13/E15 kalite kontrolleri |
| Port bulguları "veri kümesi içi" ile sınırlı | DONE | E15 §6.4, §9 RQ3, §11 |
| Veri sürümü anlatımı (D1) Kaggle atıf talimatını içeriyor | DONE | E15 Özet, §4.1; `results/E14/raw/kaggle_simargl2022.json` |
| Yeni deney yapılmadı | DONE | E15, E16 bütünlük kontrolleri |

## Kaynaklar
| Madde | Durum | Kanıt veya not |
|---|---|---|
| 28 kaynakça girişinin künyesi | DONE | `results/E14/bibliographic_verification.csv` |
| D'hooge 2022a alıntıları ve erişim ifadesi | DONE | E14 §1; E15 §1, §2, §10 |
| Komisarek 2022 tam metni | PENDING EXTERNAL ACCESS | `E16_source_access_report.md` §1 |
| Komisarek 2022 makale numarası (43?) | PENDING EXTERNAL ACCESS | Aynı rapor |
| TON 2026 yayımlanmış sürümü | PENDING EXTERNAL ACCESS | Aynı rapor §2 |
| nProbe erişim tarihi | PENDING AUTHOR | F1 |
| Sistematik tarama | PENDING ADVISOR/INSTITUTION | S5; taslakta "not systematic" beyanı var |
| Kaynakça biçimi (Ke, Sarhan, yazılım atfı) | PENDING JOURNAL SELECTION | F2, F4, F6 |
| Veri yayıncısına soru | PENDING AUTHOR | Taslak hazır, **gönderilmedi** (`E16_publisher_inquiry_draft.md`) |

## Yazarlık ve beyanlar
| Madde | Durum |
|---|---|
| Yazar adları ve sırası | PENDING AUTHOR |
| Kurum ve bölüm | PENDING AUTHOR |
| Sorumlu yazar ve iletişim | PENDING AUTHOR |
| Yazar katkıları | PENDING AUTHOR |
| Fon bilgisi | PENDING AUTHOR |
| Çıkar çatışması | PENDING AUTHOR |
| Teşekkür | PENDING AUTHOR (isteğe bağlı) |
| Etik onay veya gerekmeme gerekçesi | NOT APPLICABLE — JUSTIFICATION NEEDED (kurum veya danışman doğrulaması: PENDING ADVISOR/INSTITUTION) |
| Üretken yapay zekâ kullanım beyanı ve diğer dergiye özgü beyanlar | PENDING JOURNAL SELECTION |
| Başlık seçimi | PENDING AUTHOR |
| Özgün yazarlarla paylaşım ve ton | PENDING AUTHOR |

## Veri, kod ve yeniden üretilebilirlik
| Madde | Durum |
|---|---|
| Veri paylaşım kapsamı (IP adresleri nedeniyle) | PENDING ADVISOR/INSTITUTION |
| Veri ve kod kullanılabilirliği beyanı | PENDING AUTHOR (ihtiyatlı taslak: `E16_data_sharing_ethics_options.md` §4) |
| Depo adresi | PENDING AUTHOR |
| Arşiv DOI'si | PENDING AUTHOR |
| Kendi kodumuzun lisansı | PENDING AUTHOR |
| XAI_NIDS kodunun depoya konmaması (lisans yok) | PENDING AUTHOR (öneri: konmasın) |
| Depo içeriğinin paylaşım öncesi gözden geçirilmesi (örneklem kimlikleri ve satır indeksli SHAP dosyaları) | PENDING ADVISOR/INSTITUTION |

## Dergi
| Madde | Durum |
|---|---|
| Hedef dergi seçimi | PENDING AUTHOR |
| Şablon, sözcük sınırı, atıf stili | PENDING JOURNAL SELECTION |
| Düzyazıya çevirme | PENDING JOURNAL SELECTION |
| Derginin güncel veri ve etik politikasının kontrolü | PENDING JOURNAL SELECTION |

**Dergi önerisi verilmedi.** Seçim yapıldığında derginin güncel kapsamı, yazar kılavuzu ve veri/etik gereklilikleri ayrıca doğrulanmalı.
