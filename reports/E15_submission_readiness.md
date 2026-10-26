# E15 — Gönderim Hazırlığı

Tarih: 18 Ekim 2026 · Taslak: `reports/E15_manuscript_revision.md`

## Karar: **GÖNDERİME HAZIR DEĞİL**

**Neden:**
- E14'teki kritik kanıt sorunu (D1 veri sürümü çerçevesi) metinde giderildi. D3 ve D4 de uygulandı.
- Ancak yazarlık, dergi, depo ve beyan bilgileri eksik. Ham veri paylaşımı ve etik/mahremiyet değerlendirmesi kararsız.
- İki kaynağın tam metni hâlâ erişilemez: Komisarek 2022 ve TON 2026'nın yayımlanmış sürümü.
- Yalnızca kaynak metnini düzeltmek makaleyi gönderime hazır hâle getirmez.

## 1. Bilimsel kanıt
| Ölçüt | Durum |
|---|---|
| Sayısal sonuçlar | E13 ile aynı. `results/E15/numeric_check_E15.py` 151 iddiadan 147'sini doğruladı; kalan 4 kayıt E13'te kaldırılmış eski ifadelere ait. Tablo 2–4 birebir aynı |
| Deney protokolleri | E0 (betiklerin protokolü: tüm örneklemde ölçekleme, test oversampling, 301.472 satır) ile E1–E9 (yalnızca eğitimde ölçekleme ve oversampling, doğal test, 243.743 satır) ayrı anlatılıyor |
| Yorum sınırları | Takvim zamanı, sızıntı ve nedensellik iddiası yok. Port bulguları "veri kümesi içi" |
| Yeni deney | **Yapılmadı.** Performans iddiaları değiştirilmedi |

**Değerlendirme:** Hazır.

## 2. Kaynak doğrulaması
| Ölçüt | Durum |
|---|---|
| D1 veri sürümü | **Giderildi.** Kaggle sayfasının tanımı ve atıf talimatı, atıf yapılan makalenin tanımı, ikincil kaynak ve dosya içeriği ayrı ayrı veriliyor. Uyuşmazlık gözlenmiş bir metadata tutarsızlığı olarak sunuluyor; XAI-IDS'e atıf hatası yüklenmiyor |
| D'hooge 2022a | **Güncellendi.** Kabul edilmiş sürüm tam metni; alıntılar s. 23; zaman metadata bulgusu (s. 37) literatür bağlamı olarak eklendi |
| Künyeler | 28 girişin hepsi E14'te doğrulandı; E15'te yeni giriş yok |
| Komisarek 2022 | **Yalnızca özet**; tam metin kurum erişimi gerektiriyor |
| TON 2026 | **Yalnızca arXiv v1**; yayımlanmış sürüm doğrulanmadı |
| Sistematik tarama | Yapılmadı (beyan taslakta var) |

**Değerlendirme:** Kısmen hazır; iki tam metin dış erişim gerektiriyor.

## 3. Yeniden üretilebilirlik
- **Mevcut:** Kod, konfigürasyonlar, koşu başına sonuçlar ve SHA-256 kayıtları proje içinde var.
- **Eksik:** Depo adresi ve arşiv DOI'si yok (`[REPOSITORY URL]`, `[ARCHIVAL DOI]`).

**Değerlendirme:** Engelleyici. Taslak tekrarlanabilirliği depoya bağlıyor.

## 4. Veri paylaşımı ve mahremiyet
- **Durum:** Ham veya satır düzeyinde veri paylaşımı **karara bağlanmadı**. Dosyalar IP adresleri içeriyor ve lisans (CC BY 4.0) tek başına yeterli gerekçe sayılmadı.
- **Seçenekler:** Kod, örneklem kimlikleri, parmak izleri ve özet tablolar; yararları ve sınırları `reports/E15_remaining_issues.md` §4'te.
- **Gerekli karar:** İnsan değerlendirmesi ve kurum veya danışman kararı. Etik beyanının "not applicable" gerekçesi de onay gerektiriyor.

**Değerlendirme:** Engelleyici.

## 5. Yazarlık
Yazar adları ve sırası, kurumlar, sorumlu yazar, katkılar, fon ve çıkar çatışması yer tutucu olarak duruyor. Hiçbiri uydurulmadı.

**Değerlendirme:** Engelleyici.

## 6. Dergi gereklilikleri
- Hedef dergi belli değil. Bu nedenle şablon, sözcük sınırı, atıf stili ve dergiye özgü beyanlar (ör. yapay zekâ kullanımı) belirlenemiyor.
- Başlık "nihai değil" olarak işaretli.
- Madde işaretli yazımın düzyazıya çevrilmesi gerekebilir.

**Değerlendirme:** Engelleyici.

## Engeller (önem sırasıyla)
1. Yazar ve kurum bilgileri; katkılar, fon, çıkar çatışması (A1–A6).
2. Hedef dergi ve dergiye özgü beyanlar (A8–A9).
3. Depo adresi ve arşiv DOI'si (P1–P2).
4. Ham veri paylaşımı ve etik/mahremiyet kararı (P3, P5).
5. Komisarek 2022 tam metni ve TON 2026 yayımlanmış sürümü (S1–S2). Taslak sınırlarıyla birlikte duruyor, ama gönderimden önce kontrol edilmesi önerilir.
6. nProbe erişim tarihi (F1).
