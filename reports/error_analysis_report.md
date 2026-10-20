# Hata Analizi Raporu (E1/E5 sonrası)

Tarih: 18 Ekim 2026 · Kapsam: yalnızca hata analizi. **Model değiştirilmedi, hiperparametre ayarlanmadı, test verisiyle hiçbir seçim yapılmadı.**
Kod: `src/xai_ids_audit/error_analysis.py`, `error_analysis_lgbm.py`. Çıktılar (`results/error_analysis/`): `confusion_matrices.md`, `error_analysis.json`, `lgbm_followup.json`, `dos_median_profile_by_group.csv`.
E1/E5 sonuç ve konfigürasyon dosyaları değiştirilmedi.

## 0. Yöntem notu: neden yeniden fit edildi?
E5 model nesneleri diske kaydedilmemişti. Tahmin olasılıklarını elde etmek için E5 seed-0 modelleri **aynı kod yolu, aynı satırlar, aynı ön işleme, aynı hiperparametre ve aynı tohumla** yeniden fit edildi (4 uygun katlama × {RF, LGBM} × {ALL26, ALL26_M4} = 16 model). Her biri için karışıklık matrisi `results/E5/runs.jsonl`'deki kayıtla karşılaştırıldı: **16/16 birebir aynı**. Yani incelenen modeller E5 modelleriyle aynıdır. Karışıklık matrislerinin kendisi (§1) yeniden hesaplanmadı; doğrudan kayıtlı sonuçlardan alındı.

## 1. Katlama bazlı karışıklık matrisleri
Tüm E1 (rastgele bölme) ve E5 (6 katlama) karışıklık matrisleri, model × koşul × katlama bazında, tohumlar üzerinden toplanmış ve satır-normalize edilmiş biçimde `confusion_matrices.md` içinde. Öne çıkanlar (5 tohum toplamı, satır oranları; satır = gerçek sınıf):

| Model / koşul | Katlama | DoS → (DoS, Normal, PS) | Normal → | PortScan → |
|---|---|---|---|---|
| LGBM ALL26_M4 | 03-19 | (0,998, 0,002, 0) | (0, 1,000, 0) | (0, **0,999**, 0,001) |
| LGBM ALL26_M4 | 03-20 | (0,999, 0,001, 0) | (0, 1,000, 0) | (0, **0,996**, 0,004) |
| RF ALL26_M4 | 03-15 | (0, **1,000**, 0) | (0, 0,998, 0,001) | (0, 0, 1,000) |
| RF ALL26_M4 | 03-19 | (1,000, 0, 0) | (0, 0,996, 0,004) | (0, **0,489**, 0,511) |
| RF ve LGBM ALL26 | 03-15, 03-16 | tümü → Normal | tümü → Normal | tümü → Normal |

## 2. LightGBM neden PortScan'i çok az tanıyor? (ALL26_M4, tohum 0)
| Katlama | Test PS | Atandığı sınıf (DoS / Normal / PS) | Recall | P(PortScan) medyan [%95'lik] | P(Normal) medyan |
|---|---|---|---|---|---|
| 03-15 | 16.648 | 0 / 16.624 / 24 | 0,001 | 0,004 [0,021] | 0,996 |
| 03-16 | 17.364 | 0 / 17.351 / 13 | 0,001 | 0,001 [0,013] | 0,998 |
| 03-19 | 4.728 | 0 / 4.725 / 3 | 0,001 | 0,001 [0,036] | 0,999 |
| 03-20 | 2.896 | 0 / 2.893 / 3 | 0,001 | 0,020 [0,049] | 0,980 |

Aynı satırlarda RF ALL26_M4 recall değerleri: 1,000 / 1,000 / 0,511 / 1,000.

**Betimsel gözlemler:**
1. **Test PortScan satırları birincil özelliklerde eğitim PortScan'e benziyor, Normal'e benzemiyor.** 03-19 ve 03-20'de medyanlar: TCP_FLAGS 22 (eğitim PS 22, Normal 0); TCP_WIN_MAX_IN 1024 (1024, 0); IN_BYTES 44 (44, 124); süre 0 ms (0, 27). Bu özelliklerde test değerlerinin ≥ %99,9'u eğitim PortScan aralığında.
2. **Model eğitim verisine neredeyse kusursuz uyuyor.** Doğal eğitim satırlarında sınıf bazlı doğruluk ≥ 0,997.
3. **Test PortScan vektörleri eğitimde birebir yok** (katlama başına 0–1 satır). Bu tek satırlar PortScan olarak tahmin ediliyor; dolayısıyla model aynı girdiye tutarlı yanıt veriyor. Fark, tarama akışlarının eşsiz port değerleri taşımasından kaynaklanıyor: L4_DST_PORT taranan port, L4_SRC_PORT tarayıcının kaynak portu.
4. **İterasyona göre davranış** (yalnızca tanı; hiçbir iterasyon sayısı seçilmedi, varsayılan 100 kullanılmaya devam ediyor):

   | Katlama | 1 | 10 | 25 | 50 | 100 |
   |---|---|---|---|---|---|
   | 03-15 | 0,80 | 0,80 | 0,37 | 0,004 | 0,001 |
   | 03-16 | 0,38 | 0,38 | 0,37 | 0,010 | 0,001 |
   | 03-19 | 0,43 | 0,44 | 0,43 | 0,106 | 0,001 |
   | 03-20 | 0,84 | 0,87 | 0,87 | 0,031 | 0,001 |

   Değerler test PortScan recall'u. İlk iterasyonlar PortScan'i kısmen tanıyor; sonraki iterasyonlar bu satırları sistematik olarak Normal'e itiyor.
5. **Uç model değerleri ve kazanç dağılımı.** Ham skorların medyanı ≈ 6–7. 03-19'da en büyük mutlak ham skor 62.187 (aşırı yaprak değeri). 03-19 modelinde split kazancının %60'ı L4_SRC_PORT, %40'ı süre üzerinde. Diğer katlamalarda kazanç IN_BYTES, TCP_WIN_SCALE_IN ve TCP_WIN_MSS_IN arasında (~%28–29'ar).
6. **Eğitim–test farkı.** PortScan sınıfında en çok kayan özellik her katlamada L4_SRC_PORT (KS 0,50–0,58). Diğer özelliklerde PortScan kayması küçük (medyan KS ≈ 0).

**Değerlendirme (nedensel değil):** Gözlemler, varsayılan ayarlarla 100 iterasyon eğitilen ve dengelenmiş, neredeyse ayrılabilir eğitim verisine sahip LightGBM'in, sonraki iterasyonlarda eğitim günlerine özgü ayrıntılara uyduğu ve bu yüzden diğer dönemlerin PortScan akışlarını Normal'e attığı açıklamasıyla **uyumludur**. Port alanlarının oturuma özgü değer aralıkları (L4_SRC_PORT kayması) bu açıklamada aday bir etkendir. Bu kontrollü bir deneyle test edilmedi (ör. port alanlarını çıkarmak veya iterasyon sayısını değiştirmek), çünkü bu aşamada model değiştirmek kapsam dışıydı. RF aynı satırları büyük ölçüde doğru sınıfladığı için bu davranış veriden çok **modele ve varsayılan ayarlara özgüdür**.

## 3. RF neden 15 Mart DoS kayıtlarını tanıyamıyor?
| | 03-15 DoS | 03-16 | 03-19 | 03-20 |
|---|---|---|---|---|
| n (%1 örneklem) | 516 | 217 | 13.094 | 11.799 |
| TCP_FLAGS (medyan) | **31** | 2 | 2 | 2 |
| IN_PKTS / IN_BYTES | 5 / 551 | 2 / 120 | 3 / 180 | 3 / 180 |
| OUT_PKTS / OUT_BYTES | **4 / 192** | 0 / 0 | 0 / 0 | 0 / 0 |
| TCP_WIN_MAX_OUT / SCALE_OUT | **27.960 / 8** | 0 / 0 | 0 / 0 | 0 / 0 |
| FLOW_DURATION_MS | 9 | 1.030 | 3.037 | 3.036 |
| L4_DST_PORT, TCP_WIN_MAX_IN, MSS_IN | 443, 64.240, 1.460 | aynı | aynı | aynı |

- 03-15 DoS ile diğer uygun dönemlerin DoS'u arasında **KS = 1,0** (dağılımlar hiç örtüşmüyor) şu özelliklerde: TCP_WIN_MIN_OUT, TCP_WIN_MAX_OUT, TCP_FLAGS, IN_BYTES, OUT_BYTES, OUT_PKTS. Ayrıca TCP_WIN_SCALE_OUT 0,79 ve IN_PKTS 0,58.
- Betimsel okuma: 15 Mart DoS akışları sunucudan yanıt alan, tamamlanmış TCP oturumları gibi görünüyor (TCP_FLAGS 31 = FIN|SYN|RST|PSH|ACK bitlerinin birikimi; giden paket ve pencere değerleri var). Diğer günlerin DoS akışları ise yanıtsız SYN akışları (TCP_FLAGS 2, giden paket 0). Aynı hedef (443) ve aynı saldırgan IP kullanılıyor.
- RF (ALL26_M4) bu 516 satırın tamamını Normal'e atıyor (P(DoS) medyanı 0,0; P(Normal) medyanı 1,0). Bu vektörlerin hiçbiri eğitimdeki bir Normal vektörüyle birebir aynı değil (%0).
- **Değerlendirme:** Eğitim verisinde bu DoS profili hiç bulunmuyor (diğer beş dönemin DoS'u farklı profilde). Bu katlamadaki DoS hatası, eğitimde temsil edilmeyen bir saldırı varyantıyla **uyumludur**. Neden bu profilin yalnızca 15 Mart'ta (kısa, ≈17 dakikalık bir dosyada) görüldüğü veri kümesi belgelerinde açıklanmıyor. Saldırı aracının veya yapılandırmanın farklı olabileceği bir varsayımdır.

## 4. Eğitim–test dağılım farkları (ALL26_M4 özellikleri, ham değerler, iki örneklem KS)
| Test katlaması | DoS: en çok kayan (KS) / medyan KS | Normal: en çok kayan / medyan KS | PortScan: en çok kayan / medyan KS |
|---|---|---|---|
| 03-15 | 6 özellik KS = 1,0 (yukarıda) / 0,213 | DST_TOS 0,145; süre 0,108 / 0,040 | L4_SRC_PORT 0,499 / 0,000 |
| 03-16 | süre 0,323; IN_BYTES/IN_PKTS 0,309 / 0,002 | L4_SRC_PORT 0,073 / 0,016 | L4_SRC_PORT 0,569 / 0,000 |
| 03-19 | ≤ 0,013 / 0,003 | L4_SRC_PORT 0,113; süre 0,090 / 0,037 | L4_SRC_PORT 0,577 / 0,001 |
| 03-20 | ≤ 0,013 / 0,003 | süre 0,166; L4_SRC_PORT 0,122 / 0,068 | L4_SRC_PORT 0,584 / 0,000 |

KS, eğitim ve test sınıf koşullu marjinal dağılımları arasındaki en büyük kümülatif farktır. Çok değişkenli kaymayı veya modelin hangi farka duyarlı olduğunu göstermez. Dağılım farkları nedensellik kanıtı olarak sunulmamıştır.

## 5. Araştırma sorularına etkisi
- **RQ4 (dosya/dönem dışı):** E5'teki düşük başarımın tamamı dört alana bağlanamaz. En az iki ek etken gözlendi: (i) eğitimde temsil edilmeyen bir DoS varyantı (03-15); (ii) LightGBM'in varsayılan ayarlarla eğitim dönemlerine aşırı uyum göstermesiyle uyumlu bir davranış ve oturuma özgü port alanları. Dört alanın etkisine dair sonuçlar bu nedenle en temiz biçimde **RF** ve DoS 03-15 dışındaki katlama/sınıf hücreleri üzerinden okunmalıdır.
- **Önerilen (onay gerektiren) ek kontroller:** port alanlarını (L4_SRC_PORT, L4_DST_PORT) da çıkaran bir koşul; LightGBM için test kümesine bakmadan, eğitim içi grup doğrulamasıyla seçilecek erken durdurma. İkisi de bu aşamanın kapsamı dışında bırakıldı.
