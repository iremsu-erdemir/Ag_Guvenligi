# Araştırma Planı Özeti (kaynak: `Yeni_Makale_Calisma_Plani_REVIZE.docx`, 13 Ekim 2026)

Bu dosya Word planının yapılandırılmış özetidir. Orijinal belge değiştirilmemiştir.
Planın doğrulanamayan veya kaynakla çelişen ifadeleri **§5 Plan düzeltmeleri** altında listelenmiştir.

## 1. Amaç
XAI-IDS (Arreche, Guntur, Abdallah, *Applied Sciences* 2024, 14, 4170) çalışmasında
RoEduNet-SIMARGL2021 için öne çıkan `TOTAL_FLOWS_EXP`, `FIRST_SWITCHED`, `LAST_SWITCHED`
alanlarının gerçek saldırı sinyali mi, yoksa veri toplama sürecine özgü bir kestirme
(shortcut) korelasyon mu taşıdığını kontrollü deneylerle sınamak. "Kısayol" etiketi
sonuçtan önce verilmeyecek.

Çalışma başlığı (TR): *RoEduNet-SIMARGL2021 Ağ Saldırısı Tespitinde Veri Toplama Özelliklerinin Etkisi: Kontrollü Özellik Ablasyonu ve Genelleme Denetimi*
Çalışma başlığı (EN): *Auditing Data-Collection Features in RoEduNet-SIMARGL2021 Intrusion Detection: Controlled Feature Ablation and Generalization Evaluation*

## 2. Araştırma soruları
| No | Soru |
|---|---|
| RQ1 | Üç alanın tek tek ve birlikte kullanımı, aynı bölmeler ve model ayarları altında ne düzeyde performans sağlar? |
| RQ2 | Etki modele/sınıfa göre değişiyor mu; SHAP önemleri tek özellikli deneyler ve ablasyonla tutarlı mı? |
| RQ3 | Üç alanı çıkarmak sabit test kümesinde performansı nasıl değiştirir; fark tekrarlı bölmeler ve güven aralıklarıyla anlamlı mı? |
| RQ4 | Rastgele bölme ile doğrulanmış grup-dışı / kronolojik test arasındaki fark nedir? (Zamansal test yalnızca güvenilir sıralama varsa.) |
| RQ5 | Ablasyon sonrası açıklamalar (SHAP/LIME sıralaması, kararlılık, alan bilgisiyle tutarlılık) nasıl değişir? |

## 3. Deneyler
| No | Deney | Yorumlama kuralı | RQ |
|---|---|---|---|
| E0 | Temel sonucu yeniden üretme (RF, LightGBM, DNN; örnekleme stratejisi yazılı ve sabit) | Farkları ve nedenleri raporla; eşleşmeyi varsayma | — |
| E1 | Tek özellikli modeller (her alan ayrı) | Yüksek performans ≠ kısayol kanıtı | RQ1 |
| E2 | Yalnızca üç alan birlikte | Tekli/ortak katkı; sınıf bazlı metrikler | RQ1 |
| E3 | SHAP + veri tanısı (dağılım, etiket ve dosya/yakalama kimliği ilişkisi) | SHAP ≠ nedensellik/sızıntı kanıtı | RQ2 |
| E4 | Kontrollü ablasyon (tam set vs. üç alan çıkarılmış; aynı bölme/parametre; çoklu tohum) | F1/MCC/BAcc farkı + GA; ablasyon diğer sızıntıları gidermez | RQ3 |
| E5 | Bölme duyarlılığı (stratified random; varsa group hold-out; doğrulanmış zaman varsa ileri-zaman) | SysUptime ≠ takvim zamanı; doğrulanamazsa zaman deneyi yok | RQ4 |
| E6 | Açıklama değişimi ve kararlılığı | TCP alanlarının üste çıkması otomatik "daha iyi açıklama" değildir | RQ5 |

Raporlanacak ölçütler: Accuracy, Precision, Recall, F1, MCC (makaleyle aynı) + balanced accuracy,
sınıf bazlı precision/recall, güven aralıkları, her deney için SHAP sıralaması.

## 4. Metodolojik kısıtlar (plan + kullanıcı talimatı)
1. Veri kümesi ve makale kodu incelenmeden varsayımla uygulama geliştirilmez.
2. SysUptime alanları doğrulama olmadan takvim zamanı olarak kullanılmaz.
3. SHAP önemi tek başına nedensellik, sızıntı veya kısayol kanıtı olarak sunulmaz.
4. Sonuçlar elde edilmeden makalenin sonuçlar bölümü doldurulmaz.
5. Mevcut dosyalar silinmez / üzerine yazılmaz.
6. Büyük veri işlemlerinden önce bellek ve süre kontrol edilir.
7. Özgünlük iddiası sınırlıdır: "IDS'de kısayol özelliklerini ilk inceleyen çalışma" iddiası yapılmaz (D'hooge vd. 2022).
8. Üç alanı çıkarmak veri kümesini "sızıntısız" yapmaz.
9. E0 doğrulanmadan E1–E6'ya geçilmez.

## 5. Plan düzeltmeleri (kaynaklarla doğrulandı, 18 Ekim 2026)
| Plandaki ifade | Doğrulanan durum | Kanıt |
|---|---|---|
| "Veri bölme %70/%30" | Makale metni %70/30 diyor; **kod** RF için `train_size=0.80`, DNN için `0.60`, LightGBM için `0.70` kullanıyor | Makale s. 7; `RF_final.py`, `DNN_final.py`, `light_final.py` |
| "Şekil 3'teki yerel SHAP örneğinde TOTAL_FLOWS_EXP yüksek katkı yapıyor" | Şekil 3'te (RF, SHAP waterfall) TOTAL_FLOWS_EXP **görünmüyor**. TOTAL_FLOWS_EXP'in en etkili özellik olduğu örnek **Şekil 4**'tür ve bir **LIME** açıklamasıdır | Makale s. 11 ve s. 18 (sayfa görüntüleri incelendi) |
| "YZ modeli önemsiz bir özellikten öğrenmiş (Şekil 4 notu)" | Doğru alıntı, ancak bu yazarların yorumudur; makalede bunu test eden bir ablasyon **raporlanmamıştır** | Makale s. 18; Tablo 6/17 ve Bölüm 6.6 incelendi |
| "Bölüm 6.6: bazı özellikler yanlı olabilir" | 6.6 yalnızca `Destination Port` (CICIDS) ve `TCP_WIN_SCALE_IN` (RoEduNet) için olası yanlılıktan söz ediyor; üç alandan söz etmiyor | Makale s. 30 |
| "Veri: RoEduNet-SIMARGL2021, 31 milyon satır" | Yazarların kodu ve README bağlantısı Kaggle'daki **"Simargl2022"** dosyalarını (Mart 2022 yakalamaları) kullanıyor. Sensors 2021 makalesindeki SIMARGL2021 sürümü 44 özellik, ~12,2 M akış ve 4 sınıf bildiriyor; XAI-IDS ise 29 özellik, 31.433.875 kayıt, 3 sınıf bildiriyor | `docs/data_requirements.md`, `results/data_audit/` |
| "Tablo 16: temel yöntemlerin üst sıraları" | Doğru. Liste, Mihailescu vd. 2021 Şekil 5'teki SelectKBest top-15 sıralamasıyla birebir aynı; bu sıralama **SIMARGL2021** verisinde hesaplanmış | Sensors 2021 s. 14 |
| "Kod: Python, scikit-learn, LightGBM, SHAP, LIME — hepsi depoda" | Depo betikleri depoda **bulunmayan** `utils` modülünü içe aktarıyor; `DNN_final.py` yayımlandığı haliyle `KeyError` vermeli | `docs/code_audit.md` |
