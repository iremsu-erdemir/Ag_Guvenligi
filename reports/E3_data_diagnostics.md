# E3 (Veri İnceleme Kısmı) — Veri Tanısı Raporu

Tarih: 18 Ekim 2026 · Kapsam: E3'ün veri tanısı bölümü (SHAP kısmı **yapılmadı**) · Model deneyi: **yok** (yalnızca kaynak ölçümü)

Kanıt dosyaları (`results/data_audit/`): `e3_duplicates.json`, `e3_diagnostics.json`, `e3_attacker_ip_in_normal.json`, `file_stats_seed20261018.json`, `memtest.jsonl`; günlükler `results/logs/e3_*.log`.
Kod: `src/xai_ids_audit/e3_row_index.py`, `e3_diagnostics.py`, `memtest.py`. Ham zip dosyaları yalnızca okundu, değiştirilmedi.

> **Önemli not:** Bu projede yazarların betikleri hiçbir aşamada çalıştırılmadı. E0 ve bu rapordaki tüm sayılar benim yeniden uygulamamdan ve doğrudan veri okumasından geliyor.

---

## 1. Özet
| # | Bulgu | Durum | Araştırmaya etkisi |
|---|---|---|---|
| 1 | 5.789.190 satır birebir tekrar: 5.789.184'ü 17 Mart dosyalarının 18 Mart dosyalarında tekrarı, 6'sı bir normal dosyanın kendi içinde. Başka dosya çiftlerinde tekrar yok. | Doğrulandı (tam veri, tüm çiftler) | Tekilleştirilmiş yeni ara veri kümesi oluşturuldu |
| 2 | Tekilleştirme sonrası 24.358.497 satır; sınıf oranları değişiyor (PortScan %13,8 → %17,1) | Doğrulandı | E1 verisi E0'dan farklı; karşılaştırmada belirtilecek |
| 3 | `TOTAL_FLOWS_EXP == FLOW_ID` 30,1 M satırın tamamında; dosya içinde zamanla neredeyse kusursuz monoton (Spearman ρ ≈ 0,999997) | Doğrulandı | Bu alan, dışa aktarma sırası/sayacı olarak hem kimlik benzeri hem zaman benzeri bilgi taşıyor (sızıntı olarak adlandırılmadı) |
| 4 | `FIRST/LAST_SWITCHED` belgelerde "sysUptime, milisaniye" olarak tanımlı; **veri bu tanımla çelişiyor**: birim saniye, değerler Unix epoch saniyesiyle ve dosya adı tarihleriyle tutarlı | **Kritik belirsizlik** (bağımsız kanıt güçlü ama kesin değil) | RQ4/E5 için zaman semantiği kararı gerekiyor |
| 5 | Etiketler dosya düzeyinde ve saldırgan IP'siyle tutarlı. Saldırılar epoch yorumu altında her gün sabit saat pencerelerinde (DoS 09:00–12:00, PortScan ≈08:20–10:55 UTC) | Doğrulandı (betimsel) | Üç alan, veri toplama takvimini kodluyor olabilir; RQ1–RQ4'ün yorumunu doğrudan etkiliyor |

## 2. Birebir tekrarlar (satır düzeyi, tam veri)
**Yöntem.** Her satırın 31 ortak sütunu ham metin olarak okundu (`dtype=str`, `keep_default_na=False`; `None` etiketi korunarak) ve satır başına 64-bit karma (`pandas.util.hash_pandas_object`) hesaplandı. 19–20 Mart dosyalarındaki ek `ANOMALY` sütunu, tüm dosyalar aynı sütunlarla karşılaştırılsın diye karmaya dahil edilmedi. Tekrar tanımı: aynı karma, (dosya sırası, satır sırası) düzeninde daha önce görülmüşse satır tekrardır; **ilk görülen kopya tutulur**. Karşılaştırma tüm 19 dosyanın tüm çiftlerini kapsar (16 karma kovası; kova başına ~1,9 M satır).
- Karma çakışma olasılığı üst sınırı: n²/2⁶⁵ ≈ 2,5·10⁻⁵.
- Kontrol: aynı karmaya sahip satır çiftlerinde FLOW_ID uyuşmazlığı **0** (kova başına ilk 200 bin tekrar kontrol edildi).
- Önceki bağımsız yöntem (ham satır metninin blake2b karması, seçili çiftler) aynı sayıları vermişti.

| İlk görüldüğü dosya | Tekrarlandığı dosya | Satır |
|---|---|---|
| dos-03-17-2022-16-22-53 | dos-03-18-2022-19-27-05 | 1.286.188 (A'nın %100'ü) |
| normal-03-17-2022-16-21-30 | normal-03-18-2022-19-17-31 | 2.137.809 |
| normal-03-17-2022-16-21-30 | normal-03-18-2022-19-25-48 | 2.364.989 (iki dosya birlikte A'nın %100'ü) |
| portscanning-03-17-2022-16-22-53 | portscanning-03-18-2022-19-27-05 | 198 (%100) |
| normal-03-15-2022-15-43-44 | aynı dosya | 6 |
| **Toplam** | | **5.789.190** |

**Neden "ilk kopya tutulur":** 17 Mart dosyalarının tamamı 18 Mart dosyalarının alt kümesi. Tekrarlanan satırların `FIRST_SWITCHED` değerleri 17 Mart tarihine düşüyor, bu yüzden kopyanın 17 Mart dosyasında tutulması zaman/dosya kimliği açısından tutarlı. Bu seçim, dosya adına bakarak satır silmek değildir: yalnızca karma ile doğrulanmış birebir kopyalar elenir. 18 Mart dosyalarının kendi satırları korunur (ör. dos-03-18'de 1.287.786 satır kalır).

**Tekilleştirilmiş ara veri kümeleri (yeni; ham veri ve eski örneklem korunuyor):**
- `data/interim/row_index_v1/` — dosya başına satır karmaları ve FLOW_ID (346 MB, yeniden üretilebilir)
- `data/interim/dedup_v1/` — dosya başına satır bazlı tekrar bayrakları (29 MB)
- `data/interim/simargl2022_sample_u0.05_seed20261018_dedup_v1/` — %5 örneklemden tekrar satırları çıkarılmış hali (40 MB). Aynı `SAMPLE_U` değerleri kullanılıyor, dolayısıyla `U < 0,01` alt kümesi **E0 örnekleminin tekrar satırları çıkarılmış hâlidir** (yeni bir örneklem çekilmedi).

## 3. Etiket dağılımı: tekilleştirme öncesi ve sonrası
| Küme | DoS | None (normal) | PortScan | Toplam |
|---|---|---|---|---|
| Tam veri, önce | 6.425.161 (%21,31) | 19.552.134 (%64,86) | 4.170.392 (%13,83) | 30.147.687 |
| Tam veri, sonra | 5.138.973 (%21,10) | 15.049.330 (%61,78) | 4.170.194 (%17,12) | 24.358.497 |
| %1 örneklem (E0), önce | 64.102 (%21,26) | 195.731 (%64,93) | 41.639 (%13,81) | 301.472 |
| %1 örneklem, sonra (**E1 verisi**) | 51.347 (%21,07) | 150.758 (%61,85) | 41.638 (%17,08) | **243.743** |
| %5 örneklem, önce / sonra | 321.153 / 257.176 | 976.336 / 751.845 | 208.525 / 208.518 | 1.506.014 / 1.217.539 |

%1 örneklemden çıkarılan 57.729 satırın dağılımı: normal-03-18-19-25-48'den 23.520, normal-03-18-19-17-31'den 21.453, dos-03-18'den 12.755, portscanning-03-18'den 1. Sonuç olarak E0 örneklemi 17 Mart akışlarını iki kat ağırlıkla içeriyordu. E1 verisinde bu yanlılık giderildi, ancak sınıf oranları değişti. E1 sonuçları E0 ile karşılaştırılırken bu fark belirtilecek.

## 4. `TOTAL_FLOWS_EXP` ve `FLOW_ID`
| Ölçüm | Değer |
|---|---|
| Eşitlik oranı (dosya bazında) | 19/19 dosyada %100,000 (30.147.687 satırın tamamı) |
| Belgelenmiş anlam | `TOTAL_FLOWS_EXP`: "Counter … number of Flows exported" (RFC 3954 §8, IE 42); `FLOW_ID`: "Serial Flow Identifier" (nProbe IE 148) |
| Tekilleştirme sonrası benzersizlik | 24.358.497 satırda 23.917.645 benzersiz değer; 440.852 değer 2 kez görülüyor (en fazla 2). Bunlar birebir aynı olmayan satırlar ve çoğu dosya içinde (ör. normal-03-16: 1.448.637 satır / 1.031.476 benzersiz) |
| %1 E1 verisinde benzersizlik oranı | 0,99982 |
| Dosya içinde `FIRST_SWITCHED` ile Spearman ρ (medyan) | **0,999997** |

**Değerlendirme.** Bu veride iki alan aynı sayıdır: dışa aktarıcının akışları dışa aktardıkça artan bir seri numarası/sayacı. Bu iki tür bilgiyi birlikte taşır:
1. **Kimlik benzeri:** neredeyse her satır için benzersizdir, yani bir satır tanımlayıcısı gibi davranır.
2. **Zaman/oturum benzeri:** zamanla monoton arttığı için yakalama gününü ve gün içindeki konumu kodlar. Her dosya tek sınıf içerdiğinden, bu bilgi sınıfla dolaylı ilişki taşıyabilir.

Bu durum tek başına veri sızıntısı **değildir**: alan, sınıfı doğrudan kodlamıyor. Etkisinin ne ölçüde veri toplama takviminden kaynaklandığı E1 (tek özellik), E4 (ablasyon) ve E5 (grup/zaman dışı test) ile ölçülecek. `FLOW_ID` ve `TOTAL_FLOWS_EXP` birebir aynı olduğu için ikisi birlikte kullanıldığında modele yeni bilgi eklemez. ALL26 iki alanı da içeriyor.

## 5. `FIRST_SWITCHED` ve `LAST_SWITCHED`
| Ölçüm | Değer |
|---|---|
| Belgelenmiş anlam | RFC 3954 §8: "sysUptime in msec at which the first/last packet of this Flow was switched". nProbe: "SysUptime (msec) …" (epoch karşılıkları `FLOW_START_SEC` vb. bu veri kümesinde yok). XAI-IDS Tablo 1: "SysUptime". Sensors 2021 Tablo 6: "Time of appearance of the first flow" |
| CSV veri türü | tamsayı |
| Değer aralığı (tam veri) | FIRST_SWITCHED 1.647.329.727 – 1.647.782.652; LAST_SWITCHED 1.647.329.817 – 1.647.782.681 (dosya bazında: `file_stats` JSON) |
| Milisaniye uptime olsaydı | ≈ 19,06 gün açık kalma süresi |
| Birim testi (süresi ≥ 2 s olan 305.280 akış) | \|FLOW_DURATION_MS − (LAST−FIRST)·1000\| ≤ 1 s: **%100**; \|FLOW_DURATION_MS − (LAST−FIRST)\| ≤ 1 s: **%0** → birim **saniye**, ms değil |
| Günlük artış (DoS dosyaları, dosya başına min değer) | 1647507602 → 1647594001 → 1647680401 → 1647766802: ardışık farklar 86.399–86.401 = **1 gün (saniye)** |
| Epoch tarihi = dosya adındaki tarih | Saldırı dosyalarının tümünde %100. Normal dosyalarda %66–100 (bazı normal dosyalar önceki günden başlıyor) |
| `ANALYSIS_TIMESTAMP − LAST_SWITCHED` | medyan 64 s; %1–%99 aralığı 29–6.678 s; min −2 s → aynı saat ve aynı birim |

**Değerlendirme.**
- Değerler belgelenen anlamla (ms cinsinden sysUptime) **tutarsız**. Birim, süre alanına göre bağımsız olarak saniye çıkıyor.
- Değerler Unix epoch saniyesi olarak okunduğunda iki bağımsız meta veriyle tutarlı: dosya adlarındaki tarihler ve gün geçişlerindeki 86.400 s artış. Bu, alanların bu veri kümesinde dışa aktarılırken epoch saniyesine çevrilmiş olabileceğine dair **güçlü bir kanıt**.
- Kesin olmayan noktalar şunlar: mutlak saat doğruluğu, saat dilimi ve dışa aktarma ayarı belgelenmemiş. Bu yüzden kural gereği bu alanlar **henüz takvim zamanı olarak kullanılmadı**. E1 bunları makaledeki gibi yalnızca sayısal özellik olarak kullanır. E5'te zamansal bölme için kararınız gerekiyor (§7).

## 6. Veri üretim mekanizması (betimsel; nedensel iddia yok)
- **Dosya = tek sınıf.** 19 dosyanın her biri tek bir `ALERT` değeri içeriyor.
- **Saldırgan IP'leri:** DoS satırlarının %100'ü 10.114.241.191 → 10.114.224.73; PortScan satırlarının %100'ü 10.114.241.166 kaynaklı. Normal trafikte bu üç adresi içeren satır oranı %0,21 (751.845 satırda 1.593). Etiketler Sensors 2021'de anlatılan "saldırgan IP + saldırı zamanı" yöntemiyle tutarlı. `ANOMALY` alanının `ALERT` ile uyumsuzluğu (port tarama dosyalarında %62–81 `ANOMALY=1`) bu nedenle etiket hatasından çok ayrı bir dedektör çıktısı gibi görünüyor; anlamı belgelenmemiş.
- **Zaman pencereleri** (epoch-UTC yorumu altında; yalnızca betimleme):

| Sınıf | Saat aralığı (%1–%99, UTC) |
|---|---|
| DoS (15–20 Mart) | 9,0–12,0 (15 ve 16 Mart'ta kısa pencereler) |
| PortScan | 8,0–10,9 |
| Normal | dosyaya göre 0,2–23,8 |

  Normal satırların %26,4'ü 08:20–12:00 penceresine düşüyor; yani saat bilgisi sınıfları tek başına ayırmıyor. Ancak gün + saat birlikte veri toplama takvimini kodluyor. `TOTAL_FLOWS_EXP`/`FLOW_ID` zamanla monoton olduğu için aynı bilgiyi taşıyor.

## 7. Kritik belirsizlikler ve karar gerektiren noktalar
1. **Zaman semantiği (RQ4/E5).** Verideki değerler belgelenen tanıma uymuyor. Epoch saniyesi yorumu güçlü biçimde destekleniyor ama kesin değil. Karar seçenekleri: (a) E5'te yalnızca **dosya/gün bazlı group hold-out** (zaman semantiğine dayanmaz; önerilen birincil yöntem); (b) epoch yorumunu "doğrulanmış varsayım" olarak açıkça belirterek ileri-zaman testi eklemek.
2. **Yorum çerçevesi (RQ1–RQ3).** Saldırılar sabit günlük pencerelerde ve sabit IP'lerden üretildiği için zaman ve sayaç alanları sınıfı veri toplama takvimi üzerinden tahmin edebilir. E1'de yüksek tek-özellik başarımı bu mekanizmayla uyumlu olur, ama bu tek başına kısayol kanıtı değildir. Ayırt edici test E5'tir: başka bir günde/dosyada genelleşme olup olmadığı.
3. **Disk:** C: sürücüsünde **253 MB** boş alan kaldı. E1 %1'de ek veri yazmaz (yalnızca küçük JSON'lar), ama sonraki aşamalar için alan gerekiyor. Yeniden üretilebilir `data/interim/row_index_v1/` (346 MB) silinebilir; talimat gereği silinmedi.

## 8. Protokol doğrulaması (bilgi sızıntısı)
- **Tekilleştirme** bölmeden önce, etiketten bağımsız biçimde tam kayıt kimliği üzerinden yapılıyor (etiket yalnızca kaydın bir sütunu olarak karmaya giriyor). **Örnekleme** satıra atanmış ve etiketten bağımsız `U` değeriyle yapılıyor. İkisi de test kümesine özgü bilgi kullanmıyor.
- **E1 protokolü (C-rec):** tabakalı 70/30 bölme; ölçekleyici yalnızca eğitimde fit; oversampling yalnızca eğitimde; test doğal dağılımda. `check_invariants` bunları her koşuda `assert` ile denetliyor: kesişim yok, ölçekleyici min/max eğitimle eşit, test dağılımı değişmemiş. Sentetik veriyle test edildi: `tests/test_protocol_leakage.py` (3/3 geçti).
- **E0-C'ye göre bilinçli fark:** E0-C tekilleştirmeyi seçilen özellik alt kümesinde yapıyordu. Bu, tek özellikli modellerde veri kümesini koşula göre değiştirir (E0'da F12 listesinde PortScan 41.639 → 27 satır). C-rec'te tüm özellik kümeleri aynı satırları ve aynı bölmeyi kullanır. Aynı özellik vektörünün eğitimde de bulunduğu test satırı oranı her koşuda tanı olarak raporlanacak.

## 9. Kaynak ölçümü (model metriği hesaplanmadı)
| Örneklem | Satır | Yapılandırma | Tepe RSS | Eğitim süresi |
|---|---|---|---|---|
| %0,2 | 48.788 | RF, ALL26 | 583 MB | 0,7 s |
| %1 | 243.743 | RF, ALL26 | 994 MB | 6,8 s |
| %1 | 243.743 | LGBM, ALL26 | 970 MB | 3,7 s |
| **%5 (tahmin)** | 1.217.539 | RF, ALL26 | **≈ 3,0 GB** (doğrusal: ~480 MB + 2,1 KB/satır) | ≈ 35–40 s |

Ölçüm sırasında boşta 1,8–2,0 GB RAM vardı. Dolayısıyla %5 bu makinede sayfalamaya düşer; ek disk alanı da gerekmez ama sayfa dosyası büyüyebilir (şu an 253 MB boş). **Öneri:** E1'i %1'de çalıştırmak. %5 yalnızca daha fazla RAM bulunan bir ortamda (ör. Colab) ya da float32'ye geçiş ve oversampling yerine sınıf ağırlıkları gibi bir bellek optimizasyonundan sonra ele alınmalı.

## 10. Araştırma sorularına etkisi
- **RQ1 (tek/ortak özellik başarımı):** Ölçüm anlamlı, ancak yorum §6 mekanizmasına bağlı. `TOTAL_FLOWS_EXP` için `FLOW_ID` birebir aynı bilgi. Kontrol olarak rastgele gürültü ve gerçek bir trafik özelliği (`FLOW_DURATION_MILLISECONDS`) eklendi.
- **RQ2 (SHAP tutarlılığı):** SHAP sıralamaları, zaman/sayaç alanlarının birbirinin yerine geçebildiği (ρ ≈ 1) gözetilerek yorumlanmalı. İlişkili özellikler arasında SHAP önemi bölünebilir.
- **RQ3 (ablasyon):** Üç alan çıkarıldığında `FLOW_ID` hâlâ ALL26'da kalırsa aynı bilgi korunur. E4'e "ALL26 − {3 alan, FLOW_ID}" koşulu eklenmeli (planda vardı).
- **RQ4 (genelleme):** En kritik soru bu hale geldi. Dosya/gün bazlı group hold-out, zaman semantiğinden bağımsız olarak uygulanabilir. 17/18 Mart kopyaları elendiği için gruplar artık örtüşmüyor.
- **RQ5:** Etkilenmedi.

## 11. Sonraki adım
1. Kararınız: (i) §7.1 zaman semantiği seçeneği, (ii) `row_index_v1` silinsin mi, (iii) E1'in %1'de çalıştırılmasının onayı.
2. Onaydan sonra E1: `python -m xai_ids_audit.e1_pipeline --models RF LGBM` (tasarım: `docs/E1_design.md`; tahmini süre ~15–20 dk).
