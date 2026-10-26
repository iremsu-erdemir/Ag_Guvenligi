# E29 — Tohum Bazında SHAP Sıra Benzerliği ve Katkı Payı Karşılaştırması

Tarih: 19 Ekim 2026.
- **Ön denetim ve sabitlenen kurallar:** `reports/E29_preflight_audit.md` (hesaplamadan önce yazıldı).
- **Yapılmayanlar:** Model eğitilmedi, SHAP hesaplanmadı, önceki deneyler yeniden çalıştırılmadı.
- **Kullanılan veri:** Yalnızca mevcut 35 SHAP kaydı (E6: 24, E9: 11).
- **E20 taslağı:** Değiştirilmedi.

## 1. Yöntem
| Öğe | Tanım |
|---|---|
| Önem | `global[f] = mean_{satır, sınıf} |SHAP|`. E6/E9 koduyla aynı |
| Birincil metrik | Kendall τ_b (`scipy.stats.kendalltau` varsayılanı). Tüm ortak özellikler, sıfır önemliler dahil; bağlar τ_b formülüyle. E6/E9 ile aynı |
| Eşlik eden | Spearman ρ, top-5 örtüşmesi. 5. sırada hiçbir çiftte bağ yok (bayrak 0/34) |
| S1 | Her iki tohumda da önemi 0 olan özellikler çıkarılarak τ_b. Her kayıtta 4 özellik sıfır; bazı LGBM kayıtlarında 5–6 |
| S2 | Yalnızca random protokol: iki tohumun ortak açıklanan satırları (267 / 272 / 72) üzerinde yeniden toplanan önemlerle τ_b |
| S3 | Aynı tohum, farklı koşul: P1–P2, RF–LGBM, ALL26–M4, M4–M5_SRC |
| Pay | `share = global / Σ global`. Çift bazında toplam varyasyon uzaklığı (TVD), en büyük pay farkı, en yüksek paylı özellik |
| Büyüklük | `Σ global` (RF olasılık, LGBM log-odds). Büyük/küçük oranı; yalnızca model içinde |

**Kodlar:**
- `results/E29/seedwise_e29.py`: hesap.
- `results/E29/claim_values_e29.py`: iddia değerleri.
- `results/E29/inventory_e29.py`: envanter.

**Doğrulama:** `results/E29/verification_vs_stored.csv` — **119/119 PASS** (mutlak fark ≤ 1e-12; top-5 ve çift sayısı birebir). Yeniden elde edilen değerler:
- `results/E6/stability.csv` ve `results/E9/stability.csv` (ortalama, en düşük değer, ρ ortalaması, top-5 en düşük değeri, çift sayısı);
- `results/E6/rank_similarity.csv` ve `results/E9/rank_similarity.csv` (tohum ortalamalı karşılaştırmalar; E20'de aktarılan 0,84–0,89, 0,53–0,62, 0,849→0,912, 0,867→0,922 ve 0,824 dahil);
- `results/E18/shap_feature_importance_per_run.csv`'deki tüm özellik önemleri.

## 2. Koşul içi tohum çiftleri: 34 karşılaştırma
Kaynak: `results/E29/seedwise_similarity.csv` (uzun biçim: analiz, metrik, değer, özellik sayısı, satır sayısı, geçerlilik) ve `results/E29/seedwise_share_comparison.csv`.

| Aşama | Protokol | Model | Küme | Tohum çifti | n özellik | τ_b | ρ | top-5 | τ_b S1 (n) | τ_b S2 | Pay TVD | Büyüklük oranı |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6 | fold | LGBM | ALL26 | 0-1 | 26 | 0.937 | 0.982 | 5/5 | 0.905 (21) | — | 0.053 | 1.01 |
| E6 | fold | LGBM | ALL26 | 0-2 | 26 | 0.949 | 0.992 | 5/5 | 0.924 (21) | — | 0.067 | 1.02 |
| E6 | fold | LGBM | ALL26 | 1-2 | 26 | 0.937 | 0.985 | 5/5 | 0.905 (21) | — | 0.066 | 1.00 |
| E6 | fold | LGBM | M4 | 0-1 | 22 | 0.867 | 0.944 | 4/5 | 0.804 (18) | — | **0.865** | **212.90** |
| E6 | fold | LGBM | M4 | 0-2 | 22 | 0.973 | 0.995 | 4/5 | 0.961 (18) | — | 0.080 | 2.29 |
| E6 | fold | LGBM | M4 | 1-2 | 22 | 0.858 | 0.942 | 4/5 | 0.791 (18) | — | **0.859** | **92.91** |
| E6 | fold | RF | ALL26 | 0-1 | 26 | 0.887 | 0.970 | 5/5 | 0.844 (22) | — | 0.094 | 1.01 |
| E6 | fold | RF | ALL26 | 0-2 | 26 | 0.937 | 0.988 | 5/5 | 0.913 (22) | — | 0.080 | 1.00 |
| E6 | fold | RF | ALL26 | 1-2 | 26 | 0.912 | 0.983 | 5/5 | 0.879 (22) | — | 0.077 | 1.00 |
| E6 | fold | RF | M4 | 0-1 | 22 | 0.902 | 0.977 | 4/5 | 0.856 (18) | — | 0.057 | 1.00 |
| E6 | fold | RF | M4 | 0-2 | 22 | 0.884 | 0.975 | 4/5 | 0.830 (18) | — | 0.086 | 1.01 |
| E6 | fold | RF | M4 | 1-2 | 22 | 0.858 | 0.966 | 5/5 | 0.791 (18) | — | 0.086 | 1.01 |
| E6 | random | LGBM | ALL26 | 0-1 | 26 | 0.902 | 0.973 | 5/5 | 0.867 (21) | 0.909 | 0.060 | 1.01 |
| E6 | random | LGBM | ALL26 | 0-2 | 26 | 0.864 | 0.961 | 5/5 | 0.810 (21) | 0.858 | 0.078 | 1.03 |
| E6 | random | LGBM | ALL26 | 1-2 | 26 | 0.935 | 0.987 | 5/5 | 0.895 (20) | 0.929 | 0.055 | 1.04 |
| E6 | random | LGBM | M4 | 0-1 | 22 | 0.956 | 0.993 | 4/5 | 0.935 (18) | 0.973 | 0.056 | 1.00 |
| E6 | random | LGBM | M4 | 0-2 | 22 | 0.947 | 0.990 | 4/5 | 0.922 (18) | 0.947 | 0.084 | 1.00 |
| E6 | random | LGBM | M4 | 1-2 | 22 | 0.956 | 0.993 | 5/5 | 0.935 (18) | 0.956 | 0.046 | 1.01 |
| E6 | random | RF | ALL26 | 0-1 | 26 | 0.787 | 0.893 | 5/5 | 0.706 (22) | 0.793 | 0.087 | 1.01 |
| E6 | random | RF | ALL26 | 0-2 | 26 | 0.868 | 0.970 | 5/5 | 0.818 (22) | 0.881 | 0.066 | 1.00 |
| E6 | random | RF | ALL26 | 1-2 | 26 | **0.743** | 0.857 | 5/5 | **0.645** (22) | 0.755 | 0.097 | 1.00 |
| E6 | random | RF | M4 | 0-1 | 22 | 0.831 | 0.926 | 5/5 | 0.752 (18) | 0.831 | 0.090 | 1.00 |
| E6 | random | RF | M4 | 0-2 | 22 | 0.938 | 0.988 | 5/5 | 0.908 (18) | 0.938 | 0.074 | 1.00 |
| E6 | random | RF | M4 | 1-2 | 22 | 0.858 | 0.928 | 5/5 | 0.791 (18) | 0.867 | 0.107 | 1.00 |
| E9 | fold | LGBM | M5_SRC | 0-2 | 21 | 0.931 | 0.988 | 5/5 | 0.897 (17) | — | 0.056 | 1.01 |
| E9 | fold | RF | M5_SRC | 0-1 | 21 | 0.971 | 0.996 | 5/5 | 0.956 (17) | — | 0.034 | 1.00 |
| E9 | fold | RF | M5_SRC | 0-2 | 21 | 0.951 | 0.991 | 5/5 | 0.926 (17) | — | 0.050 | 1.01 |
| E9 | fold | RF | M5_SRC | 1-2 | 21 | 0.941 | 0.990 | 5/5 | 0.912 (17) | — | 0.047 | 1.01 |
| E9 | random | LGBM | M5_SRC | 0-1 | 21 | 0.961 | 0.993 | 4/5 | 0.941 (17) | 0.951 | 0.062 | 1.03 |
| E9 | random | LGBM | M5_SRC | 0-2 | 21 | 0.941 | 0.991 | 4/5 | 0.912 (17) | 0.931 | 0.079 | 1.02 |
| E9 | random | LGBM | M5_SRC | 1-2 | 21 | 0.961 | 0.995 | 5/5 | 0.941 (17) | 0.961 | 0.037 | 1.02 |
| E9 | random | RF | M5_SRC | 0-1 | 21 | 0.863 | 0.952 | 5/5 | 0.794 (17) | 0.863 | 0.077 | 1.01 |
| E9 | random | RF | M5_SRC | 0-2 | 21 | 0.922 | 0.984 | 5/5 | 0.882 (17) | 0.931 | 0.050 | 1.02 |
| E9 | random | RF | M5_SRC | 1-2 | 21 | 0.882 | 0.948 | 5/5 | 0.824 (17) | 0.873 | 0.074 | 1.03 |

**Geçerlilik notları:**
- **fold:** Tohumlar aynı 900 satırı açıklıyor; tohum farkı yalnızca model ve aşırı örnekleme rastgeleliği.
- **random:** Her tohumun bölmesi, eğitim kümesi ve açıklanan satırları farklı. "Tohum kararlılığı" burada bunların toplam etkisi. S2 satır farkını giderir, bölme farkını gidermez.
- **E9 fold LGBM:** Yalnızca (0, 2) çifti. Tohum 1 dışlandı (§4).

**Özet:**
- **Birincil τ_b:** 34 çiftte 0,743–0,973.
  - E6 koşul ortalamaları 0,799–0,953 (E20: "mean 0.80–0.95").
  - E9: 0,863–0,971.
- **Top-5 örtüşmesi:** Her çiftte 4/5 veya 5/5.
- **S1 (ortak sıfırlar çıkarıldığında):** Her çiftte τ_b düşüyor (0,645–0,961; düşüş 0,013–0,098, ortalama 0,042).
  - **Neden:** Her kayıtta sıfır olan dört özellik (`MIN_IP_PKT_LEN`, `MAX_IP_PKT_LEN`, `TOTAL_PKTS_EXP`, `TOTAL_BYTES_EXP`), sıfır olmayan her özellikle zorunlu olarak uyumlu çift oluşturuyor ve birincil τ_b'yi yukarı çekiyor.
  - Sıralama yine de rastgeleden çok uzak.
- **S2 (random):** Ortak satırlarla τ_b, birincil değere yakın (fark −0,010 ile +0,018 arası). Satır kümesi farkı random protokoldeki sıra farklarının ana kaynağı görünmüyor.

## 3. Sıra benzerliği ile katkı payı ve büyüklük ayrımı
- **Bir istisna dışında paylar da yakın:** 34 çiftin 31'inde pay TVD 0,034–0,107 ve büyüklük oranı 1,001–1,039.
- **İstisna, LGBM / fold 03-19 / M4:** Tohum 1 içeren iki çift.

| Çift | Σ mean abs SHAP (log-odds) | Oran | Pay TVD | τ_b | En yüksek paylı özellik |
|---|---|---|---|---|---|
| 0-1 | 1194,76 vs 5,61 | 212,9 | 0,865 | 0,867 | FLOW_DURATION (0,831) vs L4_DST_PORT (0,196) |
| 0-2 | 1194,76 vs 521,41 | 2,3 | 0,080 | 0,973 | FLOW_DURATION her ikisinde (0,831 / 0,752) |
| 1-2 | 5,61 vs 521,41 | 92,9 | 0,859 | 0,858 | L4_DST_PORT vs FLOW_DURATION |

- **Sonuç:** Pay dağılımları neredeyse tamamen farklıyken (TVD ≈ 0,86; 1 tamamen ayrık demek) τ_b 0,86–0,87 kalıyor.
  - **Yüksek sıra benzerliği, katkı paylarının benzer olduğu anlamına gelmiyor.**
  - τ_b ölçek değişmezdir. Payların sıralaması korunurken payların büyüklüğü bir veya iki özellikte yoğunlaşabiliyor.
- **Tohum 0 ile 2'de iki özelliğe yoğunlaşma:**
  - Havuzlanmış paylar (tohum 0, 2): FLOW_DURATION **0,807**, L4_SRC_PORT **0,184**; diğerlerinin en büyüğü 0,0043.
  - Üç tohum havuzlanınca: 0,8045 / 0,1834.
- **Tohum 1'de yoğunlaşma yok:** FLOW_DURATION 0,043; L4_DST_PORT 0,196; TCP_WIN_SCALE_IN 0,138; TCP_WIN_MSS_IN 0,129; L4_SRC_PORT 0,085.
- **Mutlak büyüklük:** Tohum 1 ile diğerleri arasında yaklaşık iki büyüklük mertebesi fark var. Diğer tüm koşullarda tohumlar arasında en fazla %4.
- **Kapsam:** Bu fark tek bir koşulda gözleniyor. Nedeni bu kayıtlardan belirlenemez.

## 4. Eksik ve dışlanan koşullar
Kaynak: `results/E29/excluded_or_incomplete_conditions.csv`.

| Koşul | Durum | Gerekçe | Etki |
|---|---|---|---|
| E9 fold / LGBM / M5_SRC / tohum 1 | Dışlandı | Ana SHAP koşusu additivity hatasıyla başarısız; tanı değerleri E9 protokolü gereği dışlanmış (`results/E9/run_status.csv`) | Koşul içi yalnızca 1 çift (0-2). Aynı tohumlu P1–P2, RF–LGBM ve M4–M5_SRC karşılaştırmaları tohum 1 için hesaplanmadı (3 satır, değer boş, `seedmatched_cross_condition.csv`) |
| E9 `diagnostic_only` | Kullanılmadı | Aynı | — |
| E9 kurtarma öncesi ara dosyalar | Kullanılmadı | Yerini nihai kayıtlar aldı | — |
| Tohum 3–4 | Kayıt yok | SHAP yalnızca 0–2 için | Kararlılık 3 tohumla sınırlı |
| M5_DST, M3, M6, diğer katlamalar | Kayıt yok | SHAP hesaplanmadı | SHAP sonuçları tek katlamayı (03-19) kapsıyor |

Hiçbir eksik değer sıfır ya da başka bir değerle doldurulmadı. Tek tohumlu koşul yok. E9 fold LGBM tek çifte dayanıyor ve bu açıkça belirtiliyor.

## 5. Aynı tohum, farklı koşul (S3)
Kaynak: `results/E29/seedmatched_cross_condition.csv`.

| Karşılaştırma | E20 (tohum ortalamalı) | E29 tohum bazında τ_b (birincil) | S1 |
|---|---|---|---|
| P1–P2, E6 (4 koşul × 3 tohum) | 0,84–0,89 | **0,781–0,973** (RF tohum 1: 0,781 / 0,787; LGBM M4 tohum 1: 0,973) | 0,686–0,961 |
| RF–LGBM, E6 (4 × 3) | 0,53–0,62 | **0,477–0,653** | 0,304–0,521 |
| RF M4–M5_SRC (2 protokol × 3 tohum) | 0,93–0,96 | **0,882–0,961** (tohum 1: fold 0,882, random 0,902) | 0,824–0,941 |
| LGBM fold M4–M5_SRC | 0,824 (tohum 0, 2) | tohum 0: 0,843; tohum 2: 0,804 | 0,765 / 0,706 |
| P1–P2, M4 → M5_SRC | RF 0,849→0,912; LGBM 0,867→0,922 | RF: tohum 0 0,876→0,971; tohum 1 0,787→0,863; tohum 2 0,876→0,922. LGBM: tohum 0 0,867→0,931; tohum 2 0,840→0,882 | — |

- **P1–P2, artış yönü:** Tohum bazında da her tohumda artış var (RF 3/3, LGBM 2/2).
- **Aralıklar:** Tohum ortalamalı aralıklar tohum bazında genişliyor. Özellikle RF tohum 1, hem P1–P2 hem M4–M5_SRC karşılaştırmasında belirgin biçimde düşük.

## 6. E20 iddialarının sınıflandırılması
Sayısal dayanak: `results/E29/e20_claim_values.csv`. Kurallar: ön denetim §3.5.

| # | E20 konumu ve iddia | Sınıf | Dayanak |
|---|---|---|---|
| C1 | Özet l.28 ve Türkçe özet l.465: "rankings were stable across seeds and similar across protocols even when performance differed strongly" | **Kısmen destekleniyor** | Koşul ortalamaları ve top-5 (4–5/5) yüksek sıra benzerliğiyle uyumlu. Ancak: (i) çift bazında en düşük τ_b 0,743; (ii) her kayıtta sıfır olan dört özellik τ_b'yi yükseltiyor (S1: 0,645–0,961); (iii) tohum bazında P1–P2 0,78–0,97. "Stable/similar" nicel bir eşik olmadan ve bu kısıtlar belirtilmeden yazılmış |
| C2 | Özet l.28 ve l.465: "attribution shares … differed strongly between seeds for one LightGBM model" | **Destekleniyor** | LGBM fold M4: TVD 0,865 ve 0,859; büyüklük oranı 213 ve 93. Diğer 31 çiftte TVD ≤ 0,107, oran ≤ 1,04 |
| C3 | §5.2 l.208: kararlılık tohum çiftleriyle; karşılaştırmalar tohum ortalamalı; büyük katkılı tohumlar daha çok ağırlık taşır | **Destekleniyor** | Kod okundu. E6/E9 tablolarının çift bazında ve tohum ortalamalı yeniden elde edilmesi 119/119 PASS |
| C4 | §8 l.330: "rankings were stable across seeds (pairwise Kendall τ_b, mean 0.80–0.95)" | **Kısmen destekleniyor** | Sayı doğru: E6 koşul ortalamaları 0,799–0,953. Kısıt: çift bazında aralık 0,743–0,973; S1 ortalamaları 0,723–0,930 (ortak sıfır özellikler etkisi) |
| C5 | §8 l.330: "similar between P1 and P2 (τ_b 0.84–0.89) … computed on seed-averaged importances" | **Kısmen destekleniyor** | Tohum ortalamalı değerler birebir doğrulandı ve cümle hesap türünü belirtiyor. Tohum bazında aralık 0,781–0,973 (RF tohum 1: 0,78–0,79). S1: 0,686–0,961 |
| C6 | §8 l.332: "RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62, on seed-averaged importances)" | **Destekleniyor** | Tohum ortalamalı değerler doğrulandı. Tohum bazında 0,477–0,653; S1'de 0,304–0,521. Uyum yine orta veya daha düşük; iddia uyumu abartmıyor. Tohum bazında aralık biraz daha geniş |
| C7 | §8 l.336: RF (tohum 0–2) M4→M5_SRC, "rankings of the 21 shared features changed little (τ_b 0.93–0.96)" | **Kısmen destekleniyor** | Tohum ortalamalı 0,931 / 0,961 doğrulandı. Tohum bazında 0,882–0,961; tohum 1 daha düşük (fold 0,882, random 0,902). S1: 0,824–0,941 |
| C8 | §8 l.337: LGBM fold M4 tohuma bağlı: tohum 0 ve 2'de 0,807 / 0,184; tohum 1'de 0,043 / 0,196 / 0,138 / 0,129; toplam 5,6 vs 1.195 ve 521; üç tohumda 0,805 / 0,183 | **Destekleniyor** | Tüm değerler kayıtlardan yeniden elde edildi (0,807; 0,1837; 0,0043; 0,8045 / 0,1834; 0,043; 0,196; 0,1379; 0,1294; 5,61 / 1194,76 / 521,41). Başarım cümlesi (macro-F1 0,625–0,626) E29 kapsamı dışında; E19/E20'de E8 kayıtlarıyla denetlenmişti |
| C9 | §8 l.338: P1–P2 uyumu kaynak port çıkarılınca arttı (RF 0,849→0,912; LGBM 0,867→0,922) | **Destekleniyor** | Tohum ortalamalı değerler doğrulandı. Tohum bazında da her mevcut tohumda artış (RF 3/3, LGBM 2/2). LGBM fold'un yalnızca 2 tohuma dayandığı cümlede yazılı |
| C10 | §8 l.339: LGBM fold M4–M5_SRC τ_b = 0,824 (tohum 0, 2), "despite very different shares" | **Destekleniyor** | 0,824 doğrulandı. Tohum bazında 0,843 / 0,804. Paylar: FLOW_DURATION 0,831 → 0,040 (tohum 0) ve 0,752 → 0,050 (tohum 2); M5_SRC'de en yüksek pay TCP_WIN_MSS_IN (0,189 / 0,161) |
| C11 | §8 l.344: 12 planlı M5_SRC SHAP koşusundan 11'i analizde; LGBM fold tohum 1 dışlandı | **Destekleniyor** | `results/E9/shap_runs.jsonl` 11 kayıt; `run_status.csv` |
| C12 | §9 RQ4 l.366: "stable rankings coexisted with seed-dependent attribution shares for one LightGBM model" | **Destekleniyor** | Aynı koşulda τ_b 0,858–0,973, pay TVD'si 0,86'ya kadar (§3) |
| C13 | §9 RQ4 l.366: "global SHAP shares and rank stability did not indicate how much performance would change…" | **Doğrulanamıyor (E29 ile)** | Başarım değişimiyle ilişki E29'un kapsamında değil. E29 yalnızca sıra ve pay benzerliğini inceledi |
| C14 | §10 l.376: "attribution shares of the LightGBM M4 model in fold 19 March differed strongly between seeds" | **Destekleniyor** | C2 ve C8 ile aynı |

**Mevcut kanıtla çelişen iddia: yok.** Tohum ortalamalı hiçbir değer tohum bazında ters yöne dönmedi.

## 7. Sıralama kararlılığı ile katkı payı kararlılığı
- **Sıra:** Tüm koşullarda τ_b ≥ 0,74 ve top-5 en az 4/5. Ortak sıfır özellikler çıkarıldığında değerler düşüyor; en düşük değer 0,65.
- **Pay ve büyüklük:** 34 çiftin 31'inde yakın. LGBM / fold 19 Mart / M4'te tohum 1 ile diğerleri arasında neredeyse tamamen farklı, büyüklükte de yaklaşık 100–200 kat fark var.
- **Yöntemsel sonuç:**
  - Sıra benzerliği (τ_b, ρ, top-5) tek başına "açıklama kararlılığı" için yeterli değil. Pay dağılımı ve büyüklükle birlikte raporlanmalı.
  - τ_b, sürekli sıfır olan özellikler dahil edildiğinde şişebilir. Bu, yöntem bölümünde belirtilebilir veya S1 değerleri eklenebilir. Bu bir yazar kararıdır; E29 taslağı değiştirmedi.

## 8. Sınırlılıklar
- Üç tohum (0–2) ve tek dosya/dönem dışı katlama (03-19); E9 LGBM fold için tek çift.
- Random protokolde tohum farkı; bölme ve açıklanan satır farkıyla iç içe.
- Açıklanan örnek sınıf dengeli (300/sınıf; random tohum 1–2'de 267/272 satır); arka plan 200 satır. Bu seçimler değiştirilmedi.
- SHAP, modelin girdileri nasıl kullandığını tanımlar. Bulgular nedensellik, veri sızıntısı veya başka veri kümelerine genellenebilirlik kanıtı değildir.
- LGBM M4 tohum 1'in neden farklı olduğu bilinmiyor. Yanıt için yeniden eğitim veya yeni SHAP gerekir; ayrı onay ister.
- "Kararlı" için nicel bir eşik tanımlanmadı. Sınıflandırma, iddiaların kendi sayıları ve kapsamıyla yapıldı.

## 9. Bütünlük
Ayrıntı: `reports/E29_integrity_report.md`.
- 792 başlangıç dosyasının hepsi değişmedi. Bunlara E15, E19 ve E20 taslakları ile E6 ve E9 sonuçları dahil.
- Önceki tüm parmak izi listeleri doğrulandı.
