# Kaynak Kaydı

Durum kodları: **V-TAM** = tam metin okundu ve ilgili iddialar kontrol edildi ·
**V-META** = DOI/künye Crossref ile doğrulandı, tam metin okunmadı ·
**BULUNDU** = arama sonucunda bulundu, içerik doğrulanmadı ·
**DOĞRULANMADI** = plan belgesinde geçiyor, künye henüz bulunamadı/doğrulanmadı.
Son kontrol: 18 Ekim 2026.

## Temel kaynaklar

| # | Kaynak | DOI / URL | Durum | Yerel kopya |
|---|---|---|---|---|
| 1 | Arreche, O.; Guntur, T.; Abdallah, M. (2024). XAI-IDS: Toward Proposing an Explainable Artificial Intelligence Framework for Enhancing Network Intrusion Detection Systems. *Applied Sciences*, 14(10), 4170. | https://doi.org/10.3390/app14104170 | V-TAM | `Arreche2024_XAI-IDS_applsci-14-04170.pdf` (+ `.txt`) |
| 2 | Yazarların kod deposu `ogarreche/XAI_NIDS` (lisans belirtilmemiş) | https://github.com/ogarreche/XAI_NIDS — commit `2ba38d36663a7b35e46b08930323e65620bf66b3` (2024-11-29) | V-TAM (kod okundu, çalıştırılmadı) | `external/XAI_NIDS/` |
| 3 | Mihailescu, M.-E.; Mihai, D.; Carabas, M.; Komisarek, M.; Pawlicki, M.; Hołubowicz, W.; Kozik, R. (2021). The Proposition and Evaluation of the RoEduNet-SIMARGL2021 Network Intrusion Detection Dataset. *Sensors*, 21(13), 4319. | https://doi.org/10.3390/s21134319 | V-TAM (veri, özellik ve özellik seçimi bölümleri) | `Mihailescu2021_RoEduNet-SIMARGL2021_sensors-21-04319.pdf` (+ `.txt`) |
| 4 | D'hooge, L.; Verkerken, M.; Volckaert, B.; Wauters, T.; De Turck, F. (2022). Establishing the Contaminating Effect of Metadata Feature Inclusion in Machine-Learned Network Intrusion Detection Models. DIMVA 2022, LNCS, pp. 23–41. | https://doi.org/10.1007/978-3-031-09484-2_2 | V-META | — |
| 5 | D'Hooge, L.; Verkerken, M.; Wauters, T.; Volckaert, B.; De Turck, F. (2022). Discovering Non-Metadata Contaminant Features in Intrusion Detection Datasets. 19th PST, pp. 1–11. | https://doi.org/10.1109/PST55820.2022.9851974 | V-META | — |
| 6 | Arreche, O.; Abdallah, M. (2025). A comparative analysis of DNN-based white-box explainable AI methods in network security. *EURASIP Journal on Information Security*, 2025, Art. 16. | https://doi.org/10.1186/s13635-025-00201-x | V-META | — |
| 7 | Kurniabudi et al. (2020). CICIDS-2017 Dataset Feature Analysis With Information Gain for Anomaly Detection. *IEEE Access*, 8, 132911–132921. (XAI-IDS ref. [36]) | https://doi.org/10.1109/ACCESS.2020.3009843 | V-META | — |

## Veri kümeleri

| Kaynak | URL | Lisans | Durum |
|---|---|---|---|
| Kaggle "SIMARGL2021" (h2020simargl) — 4 dosya, 10.543.572.201 B, 2021-09-17 | https://www.kaggle.com/datasets/h2020simargl/simargl2021-network-intrusion-detection-dataset | CC BY 4.0 | Meta veri API ile doğrulandı; **indirilmedi** |
| Kaggle "Simargl2022" (h2020simargl) — 20 dosya, 4.786.712.457 B, 2022-05-13. XAI_NIDS README bağlantısı (`.../7f91274f...`) bu sayfaya çözülüyor | https://www.kaggle.com/datasets/h2020simargl/simargl2022 | CC BY 4.0 | İndirildi (19 dosya); SHA-256 `results/data_audit/` |
| nProbe Flow Information Elements (XAI-IDS ref. [63], alan tanımları) | https://www.ntop.org/guides/nprobe/flow_information_elements.html | — | BULUNDU (henüz okunmadı) |

## Aynı gruptan / yakın çalışmalar (arama sonuçları; içerik doğrulanmadı)

| Kaynak | URL | Durum |
|---|---|---|
| XAI-based Feature Selection for Improved Network Intrusion Detection Systems (arXiv 2410.10050); kod: `ogarreche/XAI_Feature_Selection` | https://arxiv.org/abs/2410.10050 | BULUNDU |
| A Comprehensive Comparative Study of Individual ML Models and Ensemble Strategies for NIDS (arXiv 2410.15597) | https://arxiv.org/abs/2410.15597 | BULUNDU |

## Plan belgesinde geçen, henüz doğrulanmamış kaynaklar
Aşağıdakiler planda yalnızca kısa adla geçiyor; künye ve DOI bulunup doğrulanmadan makalede kullanılmayacak.

| Plandaki ad | Durum |
|---|---|
| "SHAP ile seçilen özellikler ve port çıkarma ablasyonu (Atılım Üniversitesi)" | DOĞRULANMADI |
| "NSL-KDD'de dengesizliğin SHAP açıklamalarını yanlılaştırması (Lanfer vd., LCN 2023)" | DOĞRULANMADI |
| "SMOTE'un SHAP/LIME kararlılığına etkisi (Lund Üniversitesi)" | DOĞRULANMADI |
| "Dengesizlik yöntemlerinin SHAP sadakatine etkisi (Research Square)" | DOĞRULANMADI |
| "HiFi-XAI: Dil modeli ile IDS açıklamaları (TrustCom 2025)" | DOĞRULANMADI |
| "Dil modelleri XAI'yi açıklayabilir mi? (SBSeg)" | DOĞRULANMADI |

## Özgünlük değerlendirmesi (ön, kesin değil)
- Genel "IDS'de contaminant/shortcut özellik analizi" fikri yeni değildir (#4, #5).
- XAI-IDS (#1) üç alanı önemli özellikler arasında listeler ve Şekil 4'te TOTAL_FLOWS_EXP için "model önemsiz bir özellikten öğrenmiş" yorumunu yapar, ancak bunu test eden bir ablasyon raporlamaz (tam metin kontrol edildi).
- Bu projede yapılan kod/veri denetimi, plana eklenmesi gereken **somut ve doğrulanabilir** bulgular üretti (ör. `TOTAL_FLOWS_EXP`'in `FLOW_ID` ile özdeşliği, `*_all_final.py`'deki sütun adı kayması, veri sürümü uyuşmazlığı). Bunların daha önce raporlanıp raporlanmadığı #4–#6 ve "BULUNDU" satırlarının tam metinleri okunmadan bilinemez; özgünlük iddiası bu okumadan sonra yazılacaktır.
