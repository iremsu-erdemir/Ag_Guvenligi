# E12 — Atıf ve Kaynakça Doğrulaması

Tarih: 18 Ekim 2026 · Denetlenen: `reports/E11_manuscript_revision.md` (§1, §2, §4, §9 ve Kaynakça) · Yöntem: salt okuma.

**Kullanılan kaynaklar:**
- künye kayıtları: `results/E10/crossref_openalex_batch1.json`, `results/E11/crossref_shortlist.json`, `results/E10/openalex_title_search.json`, `results/E11/openalex_*.json`;
- erişim notları: `results/E10/literature_sources_E10.md`, `results/E10/literature_gap_matrix.md`, `results/E11/literature_extension.md`;
- tam metinler: `docs/literature/`, `docs/literature/E10/`, `docs/literature/E11/` (TXT dosyalarında `grep`; XAI-IDS Şekil 4 için PDF sayfası görüntü olarak incelendi).

**Bu bir sistematik literatür taraması değildir.** Yalnızca taslakta atıf yapılan kaynakların künyesi ve taslakta onlara yüklenen içerik kontrol edildi. Google Scholar, Scopus, Web of Science ve IEEE Xplore bu ortamdan sorgulanamadı.

**Erişim düzeyleri:**
- **TM**: tam metin okundu; ilgili ifade satır numarasıyla bulundu.
- **ÖZ**: yalnızca özet okundu.
- **KÜNYE**: yalnızca künye doğrulandı.
- **YOK**: yerel kayıt yok.

## 1. Künye denetimi (28 giriş)
Kaynakçada **28 giriş** var. `reports/E11_completion_report.md` §4 "27 giriş" diyor; bu küçük bir sayım farkıdır. Rapor değiştirilmedi.

| # | Kaynak | DOI / tanıtıcı | Künye kontrolü | Sonuç |
|---|---|---|---|---|
| 1 | Apruzzese 2023 | 10.1109/EuroSP57164.2023.00042 | Başlık, yıl ve DOI OpenAlex'te (`openalex_title_search.json`). Sayfa (592–614) yerel kayıtta yok | Kısmen doğrulandı; sayfa yazar tarafından kontrol edilmeli |
| 2 | Arp 2022 | DOI yok (USENIX) | arXiv 2010.09470 yerel PDF'te. Sayfa 3971–3988 E11'de USENIX bibtex'inden alındı; bibtex yerelde saklanmadı | Kısmen doğrulandı; sayfa yazar tarafından kontrol edilmeli |
| 3 | Arreche & Abdallah 2025 | 10.1186/s13635-025-00201-x | Crossref: 2025, makale 16 | Doğrulandı |
| 4 | Arreche, Guntur & Abdallah 2024 | 10.3390/app14104170 | Crossref: 2024, 14, 4170 | Doğrulandı |
| 5 | Arreche vd. 2026 (TON) | 10.1109/TON.2026.3731893 | Crossref: 2026, 34, 7047–7062 | Künye doğrulandı. **İçerik arXiv 2410.10050 sürümünden**; yayımlanmış sürüm okunmadı |
| 6 | Arreche vd. 2024b (E-XAI) | 10.1109/ACCESS.2024.3365140 | Crossref: 2024, 12, 23954–23988 | Doğrulandı |
| 7 | Bibers vd. 2025 | 10.3390/app151910579 | Başlık, yıl ve DOI OpenAlex'te. Yazarlar makale PDF'inden. Cilt/sayı/makale no. (15(19), 10579) DOI ile tutarlı | Doğrulandı (yazarlar PDF'ten) |
| 8 | Breiman 2001 | 10.1023/A:1010933404324 | Crossref: 2001, 45, 5–32 | Doğrulandı |
| 9 | Cantone vd. 2024 | 10.1109/ACCESS.2024.3472907 | Crossref: 2024, 12, 144489–144508 | Künye doğrulandı. **Okunan metin arXiv 2402.10974 sürümü; başlığı farklı** ("On the Cross-Dataset Generalization of Machine Learning for Network Intrusion Detection") |
| 10 | Claise 2004 (RFC 3954) | 10.17487/RFC3954 | Crossref: 2004 | Doğrulandı |
| 11 | D'hooge vd. 2022a | 10.1007/978-3-031-09484-2_2 | Crossref: 2022, 23–41 | Künye doğrulandı; **içerik yalnızca özet düzeyinde** |
| 12 | D'hooge vd. 2022b | 10.1109/PST55820.2022.9851974 | Crossref: 2022, 1–11 | Doğrulandı |
| 13 | D'hooge vd. 2023a | 10.5220/0011853300003482 | Crossref: 2023, 61–72 | Doğrulandı |
| 14 | D'hooge vd. 2023b | 10.3390/jcp3020008 | Crossref: 2023, 3, 118–144 | Doğrulandı |
| 15 | Engelen vd. 2021 | 10.1109/SPW53761.2021.00009 | Crossref: 2021, 7–12 | Doğrulandı |
| 16 | Flood vd. 2024 | 10.1109/EuroSP60621.2024.00042 | Başlık, yıl ve DOI OpenAlex'te. Sayfa (658–675) yerel kayıtta yok | Kısmen doğrulandı; sayfa yazar tarafından kontrol edilmeli |
| 17 | Geirhos vd. 2020 | 10.1038/s42256-020-00257-z | Crossref: 2020, 2, 665–673 | Doğrulandı (yalnızca künye) |
| 18 | Goldschmidt & Chudá 2025 | 10.1016/j.cose.2025.104510 | Crossref: 2025, 156, 104510 | Künye doğrulandı; içerik arXiv 2502.06688 sürümünden |
| 19 | Ke vd. 2017 | DOI yok (NeurIPS 30) | Yazar listesi E11'de NeurIPS bibtex'inden alındı; bibtex yerelde saklanmadı | Kısmen doğrulandı |
| 20 | Komisarek vd. 2022 | 10.1145/3538969.3544486 | **Yerel Crossref/OpenAlex kaydı yok.** Künye yalnızca `results/E11/literature_extension.md` notunda; Goldschmidt 2025 bu yayına atıf yapıyor | **Doğrulanamadı (yerel kayıt yok)**; DOI, sayfa (1–8) ve yazar listesi kontrol edilmeli |
| 21 | Layeghy & Portmann 2023 | 10.1016/j.compeleceng.2023.108692 | Crossref: 2023, 108, 108692 | Doğrulandı |
| 22 | Lundberg vd. 2020 | 10.1038/s42256-019-0138-9 | Crossref: 2020, 2, 56–67 | Doğrulandı (yalnızca künye) |
| 23 | Mihailescu vd. 2021 | 10.3390/s21134319 | Crossref: 2021, 21, 4319 | Doğrulandı |
| 24 | ntop (n.d.) | Web sayfası | Erişim tarihi yok (`[ACCESS DATE]`). Metinde yazar-tarih biçiminde atıf yok ("nProbe documentation" olarak geçiyor) | **Düzeltme gerekli** |
| 25 | Pendlebury vd. 2019 | DOI yok (USENIX) | arXiv 1807.07838 yerel PDF'te. Sayfa 729–746 USENIX bibtex'inden alındı; bibtex yerelde saklanmadı | Kısmen doğrulandı |
| 26 | Sarhan vd. 2021 | 10.1007/s11036-021-01843-0 | Crossref: 2021 (çevrimiçi), 27, 357–370 | Doğrulandı. Not: cilt 27 basılı olarak 2022 yılına ait; dergi biçimine göre yıl seçilmeli |
| 27 | Sarhan vd. 2022 | 10.1016/j.bdr.2022.100359 | Crossref: 2022, 30, 100359 | Doğrulandı |
| 28 | Warnecke vd. 2020 | 10.1109/EuroSP48549.2020.00018 | Crossref: 2020, 158–174 | Doğrulandı |

**Özet:**
- 20 giriş, yıl/cilt/sayfa düzeyinde yerel Crossref kaydıyla birebir uyuşuyor.
- 7 giriş kısmen doğrulandı: sayfa veya yazar bilgisi yerel kayıtta yok.
- 1 giriş (Komisarek 2022) için yerel künye kaydı yok.
- 1 girişte düzeltme gerekiyor: ntop'un erişim tarihi ve metin içi atıf biçimi.
- Metin içi atıflar ile kaynakça birebir eşleşiyor: her girişe en az bir atıf var. Tek istisna, ntop'a yazar-tarih biçiminde atıf yapılmaması.

## 2. İçerik denetimi: taslakta kaynaklara yüklenen iddialar
| Taslak (satır) | İddia | Kaynak ve kanıt yeri | Erişim | Sonuç |
|---|---|---|---|---|
| l.35, l.52 | Hedef port tek başına on veri kümesini %70–100 doğrulukla ayırıyor; "a prime target for shortcut learning", "only meaningful within the dataset" | D'hooge 2022a; Springer özeti (E11). **Özet metni yerel olarak arşivlenmedi**; alıntılar yalnızca `results/E11/literature_extension.md` notunda | ÖZ | **Kısmen doğrulanabilir.** Alıntıların birebir doğruluğu yerelde kontrol edilemedi. Özetin kaydedilmesi veya tam metin gerekli |
| l.36, l.53 | Blind generalisation; sığ RF ve lojistik regresyon; altı veri kümesi | `DHooge2022_PST_nonmetadata.txt` özet ("six widely adopted intrusion detection datasets"), l.259, l.429 | TM | Doğrulandı |
| l.36, l.54 | 17 veri kümesi; özellik başına tek karşılaştırma | `DHooge2023_IoTBDS_castles.txt` l.15, l.79, l.293 | TM | Doğrulandı |
| l.37, l.59 | Altı "data design smell", yedi veri kümesi; Timestamp örneği; "highly dependent" | `Flood2024_EuroSP_design_smells.txt` l.17–19, l.54, l.334–359 | TM | Doğrulandı |
| l.38 | Sahte korelasyonlar ve veri gözetleme (data snooping) | `Arp2022_DosDonts_arxiv.txt` l.61–62, l.120, l.177 | TM (arXiv) | Doğrulandı |
| l.40, l.70 | Kararlılık, güvenlikte açıklama yöntemi ölçütü | `Warnecke2020_EuroSP_explanation_eval.txt` l.43, l.495 | TM | Doğrulandı |
| l.42 | XAI-IDS: yedi kara kutu model, SHAP ve LIME, üç veri kümesi | `Arreche2024_XAI-IDS.txt` l.28, l.157 | TM | Doğrulandı |
| l.44 | XAI-IDS üç alanı en önemli temel özellikler arasında sayıyor | `Arreche2024_XAI-IDS.txt` l.1341–1344 (FIRST_SWITCHED, TOTAL_FLOWS_EXP, LAST_SWITCHED) | TM | Doğrulandı |
| l.44 | Şekil 4: model "wrongly learned from an unimportant feature" (TOTAL_FLOWS_EXP) | **Metin katmanında yok.** PDF s. 18'deki Şekil 4 görseli incelendi: "XAI identifies that the AI model wrongly learned from an unimportant feature in this context" (TOTAL_FLOWS_EXP hakkındaki notun içinde) | TM (görsel) | Doğrulandı. Alıntının şekil içindeki açıklama metninden olduğu belirtilmeli |
| l.44, l.334 | TON 2026: birkaç atıf yöntemi L4_SRC_PORT ve FLOW_ID'yi ilk beşe koyuyor | `Arreche2026_TON_..._arXivVersion.txt` l.1722–1741 (SIMARGL tabloları; adlar boşluklu yazılmış: "L4 SRC PORT", "FLOW ID") | TM (yalnızca arXiv) | arXiv sürümünde doğrulandı; yayımlanmış sürümde **doğrulanmadı** |
| l.58 | Engelen: izlerin %20'sinden fazlası yeniden oluşturuldu veya yeniden etiketlendi | `Engelen2021_SPW_CICIDS2017.txt` l.30–31 | TM | Doğrulandı |
| l.60 | Goldschmidt: Simargl2022 nProbe/NetFlow 9 ile akademik ağda toplandı; Komisarek 2022'ye atıf | `Goldschmidt2025_COSE_datasets_survey.txt` l.1095–1098, l.1019 | TM (arXiv) | Doğrulandı |
| l.13, l.102 | Komisarek 2022, Simargl2022'yi SIMARGL2021 deneyiminden türetilmiş "refined" bir veri kümesi olarak tanımlıyor | Başlık ("A novel, refined dataset…") künyede var. Özet alıntısı ("experience gained … with the SIMARGL2021 dataset") yalnızca E11 notunda; **ham özet yerel olarak saklanmadı** | ÖZ | **Kısmen doğrulanabilir.** Kaggle dosyalarının bu yayındaki veri olduğu ikincil kaynağa (Goldschmidt) ve özete dayanıyor |
| l.63 | Sarhan: kimlik alanları, IP'ler, portlar ve zaman damgaları çıkarılıyor | `Sarhan2021_MONET_standard_features.txt` l.542; `Sarhan2022_BDR_….txt` l.308 | TM (arXiv; ön işleme) | Doğrulandı |
| l.63 | Cantone: kaynak port, IP'ler, Flow ID ve Protocol (akış tanımlayıcısı olarak) ile Timestamp çıkarılıyor; hedef port tutuluyor | `Cantone2024_Access_cross_dataset.txt` l.243–245 | TM (arXiv) | Doğrulandı. Hedef port çıkarılanlar listesinde yok; l.654 ve l.1155'te kullanılan özellikler arasında geçiyor. Ayrıca Fwd Header Length de (yinelenen alan olarak) çıkarılıyor; taslakta bu belirtilmiyor (önemsiz) |
| l.64 | Veri kümeleri arası belirgin performans düşüşü (Layeghy, D'hooge 2023b, Cantone) | Layeghy l.68, l.96; D'hooge 2023b l.29 ("0 to 50%"); Cantone özeti l.18–19 ("largely commensurate with random chance") | TM (Cantone: arXiv özeti) | Doğrulandı. Cantone için sonuç bölümü değil özet okundu |
| l.65 | Pendlebury: uzamsal ve zamansal deney yanlılığı | `Pendlebury2019_TESSERACT_arxiv.txt` l.16–18 | TM (arXiv) | Doğrulandı |
| l.66 | Apruzzese: laboratuvar ile operasyonel değer arasındaki boşluk | `Apruzzese2023_EuroSP_SoK_pragmatic.txt` l.8–23 (özet) | TM (özet bölümü) | Doğrulandı |
| l.69 | SHAP; Sarhan 2022 ve Layeghy 2023 | Sarhan 2022 l.83; Layeghy l.27, l.54–56 | TM | Doğrulandı |
| l.71 | E-XAI: RoEduNet-SIMARGL2021 üzerinde SHAP/LIME kararlılığı, tekrarlı denemelerde top-k ortaklığı | `Arreche2024b_Access_EXAI.txt` l.39, l.118–121, l.261 | TM | Doğrulandı |
| l.72 | Arreche & Abdallah 2025: DNN için beyaz kutu atıf yöntemleri, aynı veri | `Arreche2025_EURASIP_whitebox.txt` l.18–20, l.28 | TM | Doğrulandı |
| l.72 | Bibers 2025: IG veya ANOVA ile ilk 10'da IPV4_SRC_ADDR, IPV4_DST_ADDR, FLOW_ID, TOTAL_FLOWS_EXP, ANALYSIS_TIMESTAMP, FIRST_SWITCHED | `EnsembleIDS2025_ApplSci.txt` l.527–541 (Tablo 3) | TM | Doğrulandı. Not: FIRST_SWITCHED metin çıkarımında "FIRST_SWI" olarak kesik |
| l.102 | Mihailescu 2021: 44 özellik, yaklaşık 12,2 milyon akış, dört sınıf | `Mihailescu2021_….txt` l.31 (44 özellik), l.513–519 (6.570.058 normal + 5.637.815 anomali = 12.207.873; SYN Scan, Slowloris, RUDY) | TM | Doğrulandı |
| l.104 | XAI-IDS: 31.433.875 kayıt | `Arreche2024_XAI-IDS.txt` l.753 | TM | Doğrulandı |
| l.144 | XAI-IDS: PROTOCOL_MAP, PROTOCOL'ün eşi | `Arreche2024_XAI-IDS.txt` l.355–357 | TM | Doğrulandı |
| l.194 | XAI-IDS LightGBM satırı: Acc 0,69, F1 0,55, MCC 0,32, AUC 0,51 | `Arreche2024_XAI-IDS.txt` l.855 | TM | Doğrulandı |
| l.123, l.127 | RFC 3954 ve nProbe tanımları (toplam dışa aktarılan akış; sysUptime ms) | `results/data_audit/e3_diagnostics.json` → `switched.documented_meaning` (E3'te okundu) | TM (E3) | Doğrulandı. nProbe erişim tarihi eksik |
| l.55, l.184 | Geirhos 2020; Lundberg 2020 | Yalnızca künye | KÜNYE | Genel kavram atıfları; kabul edilebilir |
| l.159–160 | Breiman 2001; Ke 2017 | Yalnızca künye | KÜNYE | Yazılım/yöntem atıfları; kabul edilebilir |

## 3. Ön baskı ve yayımlanmış sürüm farkları
| Kaynak | Okunan sürüm | Taslaktaki atıf | Gereken |
|---|---|---|---|
| Arreche 2026 (TON) | arXiv 2410.10050 | Yayımlanmış TON künyesi + "(content cited from arXiv:2410.10050)" | Yayımlanmış sürümdeki tabloların aynı olduğunu doğrulamak (yazar işareti mevcut) |
| Cantone 2024 | arXiv 2402.10974 (farklı başlık) | IEEE Access künyesi | Ön işleme listesinin ve özet ifadesinin yayımlanmış sürümde aynı olduğunu kontrol etmek |
| Sarhan 2021, 2022 | arXiv sürümleri | Dergi künyeleri | Ön işleme ifadelerinin yayımlanmış sürümde aynı olduğunu kontrol etmek (düşük risk) |
| Goldschmidt 2025 | arXiv 2502.06688 | Dergi künyesi | Simargl2022 satırının yayımlanmış sürümde aynı olduğunu kontrol etmek |
| Arp 2022, Pendlebury 2019 | arXiv sürümleri | USENIX künyeleri | Düşük risk; genel kavram atıfları |
| Apruzzese 2023 | arXiv 2305.00550 | EuroS&P künyesi | Düşük risk |

## 4. Sonuç
- **Künye düzeyinde ciddi hata bulunmadı.** Yerel kaydı olmayan veya sayfası kontrol edilemeyen girişler `results/E12/unresolved_author_checks.md` listesine alındı.
- **İçerik düzeyinde** taslaktaki kaynak iddialarının tümü okunan metinle uyumlu. İki kritik kaynak yalnızca özet düzeyinde ve **özet metinleri yerelde arşivlenmemiş**: D'hooge 2022a (doğrudan alıntılar içeriyor) ve Komisarek 2022 (veri sürümü iddiasının dayanağı).
- **Taslağa önerilen düzeltmeler** (`reports/E12_final_quality_audit.md` §3):
  1. Şekil 4 alıntısının şekil içi açıklama metninden olduğunun belirtilmesi;
  2. nProbe atıf biçimi ve erişim tarihi;
  3. Cantone, Sarhan ve Goldschmidt için okunan sürümün (arXiv) belirtilmesi;
  4. Komisarek 2022 ile ilgili ifadelerin özet düzeyindeki kanıta göre yumuşatılması.
