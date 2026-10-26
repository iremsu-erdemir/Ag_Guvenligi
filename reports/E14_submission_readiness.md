# E14 — Gönderim Hazırlığı

Tarih: 18 Ekim 2026 · Taslak: `reports/E13_manuscript_revision.md` (değiştirilmedi)

**Dayanaklar:**
- `reports/E14_source_verification.md`
- `results/E14/bibliographic_verification.csv`
- `results/E14/claim_source_matrix.csv`
- `reports/E14_author_decisions.md`

## Karar: **3 — Kritik kaynak veya kanıt sorunları devam ediyor**

**Gerekçe:**
1. **Ana katkının ilk denetim maddesinin çerçevesi kanıtla tam uyuşmuyor.**
   - E13 Özet ve §4.1, versiyon farkını XAI-IDS'in 2021 makalesine atıf yapmasıyla ilişkilendiriyor.
   - Oysa Kaggle "Simargl2022" sayfası kullanıcılardan tam da bu makaleye (Mihailescu 2021) atıf yapmalarını istiyor.
   - Uyuşmazlık, Kaggle sayfasının açıklaması ile dosya içeriği arasında. Bu, mevcut kanıtla metinsel olarak düzeltilebilir (`E14_author_decisions.md` D1), ama düzeltilmeden makale yanıltıcı bir denetim iddiası taşır.
2. **Veri sürümünün birincil kaynağı okunamadı.**
   - Komisarek 2022 kapalı erişimli; özet "Simargl2022" adını içermiyor.
   - Kaggle dosyaları ile bu yayın arasındaki bağın tek dayanağı ikincil bir kaynak (Goldschmidt 2025).
   - Zaman alanlarının anlamı doğrulanamıyor; E13 bu sınırı zaten belirtiyor.
3. **TON 2026'nın yayımlanmış sürümüne erişilemedi.** İddia yalnızca arXiv v1 için geçerli; taslak bunu belirtiyor.

**Neden kategori 2 değil:** Kategori 2 ("bazı kaynaklar doğrulandı; dış erişim gerekli") yalnızca 2. ve 3. maddeler için yeterli olurdu. 1. madde ise dış erişim gerektirmeyen, ama makalenin merkezî bir iddiasını etkileyen bir kanıt sorunudur.

## Doğrulanan noktalar
- **Künyeler:** 28 kaynakça girişinin tamamı. 24 DOI Crossref ile alan bazında; Arp, Pendlebury, Ke ve nProbe resmî sayfalardan. Yazar adı ve sırası, başlık, yıl, cilt ve sayfa taslakla uyumlu. Küçük biçim notları: Ke "NIPS 2017"; D'hooge 2022a için LNCS 13358; RFC editör alanı.
- **D'hooge 2022a:** İki doğrudan alıntı yayıncı özetinde ve kabul edilmiş sürümün tam metninde (s. 23) **kelimesi kelimesine** doğrulandı.
- **Kaynak–iddia matrisi:** 35 iddianın 29'u doğrudan destekleniyor, 3'ü kısmen destekleniyor (K03, K04, K30), 3'ünde yalnızca dolaylı kanıt var (K20, K31, K34; yorum veya özgünlük ifadeleri, taslakta ihtiyatlı).
- **Apruzzese ve Flood sayfaları; USENIX ve NeurIPS kayıtları; nProbe URL'si ve tanımları:** doğrulandı.

## Engeller (önem sırasıyla)
| Sıra | Engel | Tür | Nasıl çözülür |
|---|---|---|---|
| 1 | Veri sürümü maddesinin Kaggle atıf talimatına göre yeniden çerçevelenmesi (Özet, Türkçe özet, §4.1, §9) | Kritik kanıt / metin | D1: mevcut kanıtla yeni taslakta |
| 2 | Yazar, kurum, iletişim, katkılar, fon, çıkar çatışması, etik, teşekkür | Yazar bilgisi | G1–G9 |
| 3 | Hedef dergi ve dergiye özgü beyanlar | Yazar kararı | G12–G13 |
| 4 | Depo adresi ve arşiv DOI'si; veri paylaşım biçimi (ham veri yerine kimlikler ve kod önerilir) | Yazar kararı | G10–G11, §C |
| 5 | Komisarek 2022 tam metni | Dış erişim (kurum) | D2 |
| 6 | TON 2026 yayımlanmış sürümü | Dış erişim (kurum) | D5 |
| 7 | D'hooge 2022a erişim ifadelerinin güncellenmesi (artık tam metin) ve isteğe bağlı tartışma eklemeleri | Metin | D3, D4 |
| 8 | nProbe erişim tarihi ve sürüm notu; küçük künye biçim düzeltmeleri | Metin | D6–D8, D10 |
| 9 | Sistematik tarama (isteğe bağlı ama önerilir) | Dış erişim | D9 |

## Erişilemeyen kaynaklar
- **Komisarek vd. 2022, ACM DL:** kapalı erişim; ACM sayfası bu ortamdan açılamadı (Cloudflare).
- **Arreche vd. 2026, IEEE TON yayımlanmış sürümü:** IEEE Xplore boş yanıt döndürdü.
- **D'hooge vd. 2022a, Springer yayıncı PDF'i:** ücretli. Kabul edilmiş sürüm okundu.
- **Google Scholar, Scopus, Web of Science, IEEE Xplore araması:** yapılmadı.

## Yapılmayanlar
Yeni deney, model eğitimi, veri toplama veya E1–E9 sonuçlarının yeniden hesaplanması yapılmadı. E13 ve önceki dosyalar değiştirilmedi (bkz. `results/E14/integrity_check.md`).

## Sonraki adım
1. D1'in onayı, ardından D1, D3 ve D4 metin değişikliklerinin yeni bir taslakta (E15) uygulanması.
2. Komisarek 2022 ve TON 2026 tam metinlerinin kurum erişimiyle edinilmesi.
3. G1–G13 bilgilerinin yazar veya danışmandan alınması.

Bu üç adım tamamlandığında karar kategori 1'e ("kaynak doğrulaması tamamlandı; yazar kararları bekleniyor") ya da tümüyle hazır duruma geçebilir.
