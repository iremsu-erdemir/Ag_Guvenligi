# E12 — Gönderime Hazırlık Kararı

Tarih: 18 Ekim 2026 · Değerlendirilen: `reports/E11_manuscript_revision.md`

Dayanaklar:
- `reports/E12_final_quality_audit.md`
- `results/E12/numeric_claim_check.csv`
- `results/E12/citation_verification.md`
- `results/E12/unresolved_author_checks.md`

## Karar: **GÖNDERİME HAZIR DEĞİL**

**Neden hazır değil:** Bilimsel çekirdek sağlam. 151 sayısal iddianın 144'ü kaynaklarla birebir doğrulandı; kalan yedisi yuvarlama, ifade veya kapsam sorunu. Taslak ilkesel kurallara uyuyor: takvim zamanı, sızıntı, nedensellik ve özgünlük iddiaları yok. Ancak üç tür engel var:
1. Yöntem bölümü E0 yeniden üretiminin protokolünü ve verisini tanımlamıyor. Mevcut metin, E0'da yapılan test oversampling'i ve tüm örneklemde ölçeklemeyi dışlıyor gibi okunuyor.
2. Yazar bilgileri, hedef dergi, depo/DOI ve dergi beyanları eksik.
3. İki kritik kaynak yalnızca özet düzeyinde okundu (D'hooge 2022a, Komisarek 2022). Bir kaynağın yayımlanmış sürümü okunmadı (TON 2026).

### Engeller (önem sırasıyla)
| Sıra | Engel | Tür | Nerede |
|---|---|---|---|
| 1 | E0 yeniden üretim protokolü (tam örneklemde ölçekleme, test oversampling, tekilleştirilmemiş 301.472 satır) §4.2 ve §5'teki genel ifadelerle çelişiyor | Düzeltme gerekli | Denetim M1, M2; CSV `E0h` |
| 2 | Yazar adları, kurumlar, iletişim, hedef dergi | Yazar doğrulaması gerekli | `unresolved_author_checks.md` A1–A2 |
| 3 | Kod, konfigürasyon ve sonuç deposu ile arşiv DOI'si: taslak tekrarlanabilirliği buna bağlıyor | Yazar doğrulaması gerekli | A3 |
| 4 | Dergi beyanları (veri/kod erişimi, çıkar çatışması, finansman, katkılar, yapay zekâ kullanımı) | Yazar doğrulaması gerekli | A8–A9 |
| 5 | Özette (ve Türkçe özette) tek alanların dosya dışı sonucunun aşırı genellenmesi | Düzeltme gerekli | M3 |
| 6 | D'hooge 2022a tam metni (taslakta doğrudan alıntılar var) ve Komisarek 2022 tam metni ile künyesi (veri sürümü iddiasının dayanağı) | Dış kaynak erişimi gerekli | B1, B2 |
| 7 | TON 2026 yayımlanmış sürümünde L4_SRC_PORT/FLOW_ID tablolarının teyidi | Dış kaynak erişimi gerekli | A7, B3 |
| 8 | "raises a KeyError": yazar kodunun çalıştırıldığı izlenimi | Düzeltme gerekli | Denetim §2 madde 9 |
| 9 | "Sabit günlük pencereler" ve "documented data-generation process" ifadeleri | Düzeltme gerekli | D21, D22, M5 |
| 10 | Bulguların XAI-IDS yazarlarıyla paylaşılması kararı | Yazar doğrulaması gerekli | A6 |
| 11 | Yapı: başlık, RQ sırası ve §6 başlıkları | Düzeltme gerekli (yazar seçimi) | Denetim §4 |
| 12 | Küçük sayısal ve ifade düzeltmeleri (0,880→0,879 vb.) | Düzeltme gerekli | Denetim §5 madde 6 |

## 1. Tamam: mevcut kanıtlarla gönderime hazır
- **Sayısal sonuçlar:** E1 Tablo 2; E5/E7/E8 Tablo 3 ve Tablo 4 hücreleri (bir yuvarlama dışında); 17 Mart açıklaması; port karışıklık sayıları; LightGBM PortScan recall değerleri; hata analizi değerleri; SHAP payları ve τ_b aralıkları; E9'daki 11/12 koşu ve başarısız koşunun anlatımı. Kaynak dosyalarla yeniden hesaplandı.
- **Veri denetimi sayıları:**
  - 30.147.687 satır;
  - 5.789.190 tekrar;
  - 24.358.497 kalan;
  - %13,83 → %17,12;
  - TOTAL_FLOWS_EXP = FLOW_ID (%100);
  - 305.280 akışlık birim testi;
  - 31.433.875 = çift sayım;
  - 17/27 yanlış etiket;
  - one-hot uyumu ≈%28;
  - XAI-IDS metrik cebiri.
- **İlkesel ayrımlar:**
  - rastgele bölme ve dosya/dönem dışı ayrımı;
  - "temporal değil";
  - zaman alanlarının takvim zamanı olarak kullanılmaması (§4.3);
  - sızıntı ve nedensellik iddiası olmaması;
  - SHAP'in nedensel sunulmaması;
  - standart dışı metriklerin ayrı tutulması;
  - başarısız E9 koşusunun dışlandığının belirtilmesi;
  - dört katlama ortalamasının Tablo 3 ve Özet'te açıkça belirtilmesi;
  - "ilk çalışma" türü ifadeler bulunmaması.
- **Kaynakça:** 28 girişin 20'si yerel Crossref kaydıyla birebir uyuşuyor. Metin içi atıflar ile kaynakça eşleşiyor. Sistematik olmayan tarama açıkça belirtiliyor.
- **Türkçe özet:** İngilizce özetle aynı bulguları ve sınırlılıkları içeriyor. Sayılar aynı.

## 2. Düzeltme gerekli: metinsel veya teknik
1. **M1/M2:** E0 protokolünün ve verisinin §4.2 ve §5'te ayrı tanımlanması. Önerilen metin denetim raporunda.
2. **M3:** Özet l.20, Türkçe özet l.426 ve §9 l.327: "the three fields together or FIRST_SWITCHED alone".
3. **§2 madde 9:** l.207 "would raise a KeyError … (static code reading; the script was not executed)".
4. **M5, D21, D22:** l.129, l.135 ve l.327–330'daki zaman penceresi ve minimum farkı ifadeleri.
5. **M4:** l.228 "top-ranked K-best traffic feature".
6. **Tablo 4 başlığı ve Özet l.22:** "four eligible folds".
7. **Sonuç (l.371):** destination port cümlesinin "not a recommendation" ile sınırlanması; sınırlılık cümlesinin eklenmesi.
8. **Özet l.25:** "in the one hold-out fold examined".
9. **Sayısal:** 0,880→0,879 (Özet l.21, Tablo 3 l.238, Tablo 4 l.274, Türkçe özet l.427); "+0.37"→"+0.36" (l.260); "≤0.004"→"<0.005" (l.315).
10. **İfade:** l.300 "median P(Normal)"; l.302 "No training DoS…" cümlesinin KS kanıtına göre yeniden yazılması; l.338 "Normal→DoS"; l.351 sınıf dengesi notu.
11. **Atıf:**
    - l.44 Şekil 4 alıntısının şekil içi metin olduğu;
    - Özet l.13 Komisarek bağlantısının ikincil kaynakla birlikte verilmesi;
    - l.123/l.127 "(ntop, n.d.)" ve erişim tarihi;
    - Cantone, Goldschmidt ve Sarhan için arXiv sürümü notu.
12. **Yapı:** başlık önerilerinden biri; RQ sırasının denetimi öne alacak biçimde düzenlenmesi; §6 başlıklarının düzeltilmesi.
13. **Türkçe terim:** "sınıf öncelikli referans model" → "sınıf önseli (class-prior) referans modeli".

## 3. Yazar doğrulaması gerekli
- Yazar, kurum, iletişim ve hedef dergi bilgileri; dergi biçimi ve sözcük sınırı.
- Depo adresi ve arşiv DOI'si; verilerin ve kodun yayımlanma koşulları. Kaggle verisi CC BY 4.0; ham veri yeniden dağıtılmayacaksa bu belirtilmeli.
- Dergi beyanları: veri/kod erişimi, çıkar çatışması, finansman, CRediT, yapay zekâ kullanımı.
- Bulguların XAI-IDS yazarlarıyla paylaşılması ve son ton.
- Başlık ve RQ sırası seçimi.
- E5 ve E3 raporlarına düzeltme notu eklenip eklenmeyeceği (17 Mart ifadesi; zaman pencereleri).
- %1 örneklem ve ayarlanmamış hiperparametrelerin hedef dergi için yeterli olup olmadığı (danışman kararı; yeni deney bu aşamanın kapsamı dışında).

## 4. Dış kaynak erişimi gerekli
- **D'hooge vd. 2022a (DIMVA) tam metni:** iki doğrudan alıntının ve "%70–100" ifadesinin teyidi. Özet metni yerelde arşivlenmedi.
- **Komisarek vd. 2022 (ARES) tam metni ve künyesi:**
  - DOI, sayfa ve yazar listesi (yerel kayıt yok);
  - veri kümesinin Kaggle dosyalarıyla aynı olduğu;
  - FIRST/LAST_SWITCHED'ın dışa aktarım biçimi;
  - saldırı zamanlaması.
- **Arreche vd. 2026 (TON) yayımlanmış sürümü:** top-feature tabloları.
- **Cantone 2024, Goldschmidt 2025, Sarhan 2021/2022 yayımlanmış sürümleri:** düşük risk.
- **Apruzzese 2023 ve Flood 2024 sayfa numaraları; Arp 2022, Pendlebury 2019 ve Ke 2017 resmî bibtex kayıtları:** düşük risk.
- **nProbe belge sayfası:** erişim tarihi.
- **Sistematik arama:** Scholar, Scopus, WoS, IEEE Xplore. Taslaktaki "in the sources we examined" ifadesi bu sınırı zaten belirtiyor; gönderimden önce yapılması önerilir.

## 5. Bütünlük ve kapsam teyidi
- **Yapılmayanlar:** Yeni deney, model eğitimi, veri toplama veya veri kümesi yeniden oluşturma yapılmadı. E1–E9 yeniden çalıştırılmadı. Sayısal denetim yalnızca kayıtlı sonuç dosyalarını okuyan bir betikle yapıldı (`results/E12/numeric_check.py`).
- **Değiştirilmeyenler:** Mevcut sonuçlar, tablolar, raporlar, E10/E11 dosyaları ve taslak değiştirilmedi. Parmak izi karşılaştırması aşağıda.

| Kontrol | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E12/pre_hashes.sha256` | E12 başındaki 260 dosya | **OK**: 260/260 dosya değişmemiş |
| `sha256sum -c results/E11/pre_hashes.sha256` | E11'de kaydedilen 235 dosya | **OK**: 235/235 dosya değişmemiş |
