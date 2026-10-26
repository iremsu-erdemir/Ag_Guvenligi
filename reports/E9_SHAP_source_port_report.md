# E9 Raporu — Kaynak Port Ablasyonu Sonrası SHAP Açıklamaları (Sınırlı Analiz)

Tarih: 18 Ekim 2026 · Keşifsel ve açıklayıcı bir analiz · Yazarların betikleri **çalıştırılmadı** · Test verisi eğitim, ayar veya seçim için **kullanılmadı** · Dosya/dönem dışı değerlendirme takvim-zamanı genellemesi **değildir** · Sonuçlar nedensellik veya veri sızıntısı kanıtı **değildir**.

Tablolar: `results/E9/summary_tables.md`. Sayısal çıktılar (`results/E9/`):
- `shap_runs.jsonl` (11 ana koşu); `shap_*.npz` (SHAP dizileri)
- `per_run_importance.csv` (koşu ve özellik bazında önem, pay ve sıra)
- `stability.csv`, `rank_similarity.csv`, `row_identity_check.json`, `run_status.csv`
- `fig_feature_share_fold0319_M4_vs_M5SRC.png`, `guard.jsonl`
- Tanı dosyaları ayrı klasörde: `results/E9/diagnostic_only/`

## 1. Amaç ve araştırma soruları
E8'de `L4_SRC_PORT`'un çıkarılması, dosya/dönem dışı değerlendirmede özellikle LightGBM'in başarımını belirgin biçimde artırmıştı (4 katlama ortalaması macro-F1\* 0,498 → 0,908). Bu analizin soruları:
1. Kaynak port çıkarıldığında RF ve LightGBM hangi özelliklere daha fazla SHAP katkısı atıyor?
2. Önem sıralamaları tohumlar arasında ve rastgele bölme ile 19 Mart katlaması arasında ne ölçüde kararlı?
3. E8'deki performans değişimleri SHAP açıklamalarındaki değişimlerle nasıl **ilişkilendirilebilir** (nedensel değil)?

## 2. Veri, özellik koşulu, modeller ve bölmeler
| | |
|---|---|
| Veri | `dedup_v1` örneklemi, `SAMPLE_U < 0,01` (243.743 satır); E1/E5/E7/E8 ile aynı |
| Özellik koşulu | E8 `ALL26_M5_SRC`, 21 özellik: FLOW_DURATION_MILLISECONDS, TCP_WIN_MSS_IN, TCP_WIN_MAX_IN, TCP_WIN_MIN_IN, TCP_WIN_MIN_OUT, PROTOCOL, TCP_WIN_MAX_OUT, TCP_FLAGS, TCP_WIN_SCALE_OUT, TCP_WIN_SCALE_IN, SRC_TOS, DST_TOS, **L4_DST_PORT**, MIN_IP_PKT_LEN, MAX_IP_PKT_LEN, TOTAL_PKTS_EXP, TOTAL_BYTES_EXP, IN_BYTES, IN_PKTS, OUT_BYTES, OUT_PKTS |
| Çıkarılanlar (ALL26'ya göre) | FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID, **L4_SRC_PORT** |
| Referans | E6'daki `ALL26_M4` SHAP sonuçları (M4 = yukarıdaki 21 özellik + L4_SRC_PORT). Kayıtlı dosyalardan okundu, yeniden hesaplanmadı |
| Modeller | RF (50 ağaç, derinlik 10), LightGBM (varsayılan); ayar yapılmadı |
| Protokoller | E1 rastgele 70/30 (tabakalı); E5 dosya/dönem dışı katlama 03-19 |
| Tohumlar | 0, 1, 2 |
| Performans referansları | E8 (`ALL26_M5_SRC`) ve E7 (`ALL26_M4`) kayıtlı sonuçları |

## 3. SHAP yöntemi, arka plan ve açıklanan örnekler
- **Yöntem:** E6 (`shap_e3e6.py`) ile aynı. E6 fonksiyonları ve sabitleri yeni modülde (`shap_e9.py`) içe aktarıldı; E6 kodu değiştirilmedi. `shap.TreeExplainer(model, data=arka plan, feature_perturbation="interventional")`, SHAP 0.51.0, LightGBM 4.6.0; toplamsallık kontrolü açık (varsayılan).
- **Model çıktısı:** RF için sınıf olasılığı, LightGBM için ham margin (log-odds). Bu yüzden büyüklükler modeller arasında karşılaştırılamaz; paylar ve sıralar karşılaştırılabilir.
- **Açıklanan satırlar:** tohum-0 test kümesinden sınıf başına 300 satır (sabit RNG 20261018). Katlamada 900 satır. Rastgele bölmede tohum 1–2 için yalnızca o tohumun test kümesinde de bulunan satırlar açıklandı (267 / 272), böylece hiçbir model kendi eğitim satırını açıklamadı.
- **Arka plan:** ilgili eğitim kümesinin doğal (oversampling yapılmamış) satırlarından 200 satır (RNG 1000 + tohum).
- **Otomatik doğrulamalar:**
  - Arka plan satırları yalnızca eğitimden geliyor ve açıklanan satırlarla kesişmiyor (`assert`).
  - 11 ana koşunun **11'inde** yeniden eğitilen model, E8'deki kayıtlı karışıklık matrisiyle birebir eşleşti.
  - Açıklanan satırlar E6 M4 koşularıyla **satır kimlikleri karşılaştırılarak** aynı (11/11, `row_identity_check.json`).
  - Arka plan satırları tasarım gereği E6 ile aynı (aynı eğitim kümesi ve RNG tohumu); satır karmaları `shap_runs.jsonl` içinde.
- **Önem tanımları:** Genel önem = satırlar ve sınıflar üzerinden ortalama \|SHAP\|. Pay = genel önem / tüm özelliklerin genel önemleri toplamı. Tablolarda paylar tohum ortalaması alınmış önemlerden hesaplandı. Grafikteki paylar ise tohum bazında hesaplanan payların ortalaması olduğu için LightGBM M4'te küçük bir fark görülebilir: süre payı tabloda 0,807, grafikte ≈0,79.
- **Sıralama benzerliği:** Spearman ρ, Kendall τ_b, top-5 kesişimi; E6 ile aynı ölçütler.

## 4. Koşu durumu
| Durum | Koşular |
|---|---|
| **Ana analizde başarılı (11)** | rastgele bölme: RF ve LightGBM, tohum 0–2 (6) · 19 Mart: RF tohum 0–2 (3) · 19 Mart: LightGBM tohum 0 ve 2 (2) |
| **Başarısız (1)** | 19 Mart / LightGBM / tohum 1: SHAP toplamsallık kontrolü hatası (bir örnekte SHAP toplamı −4,06, model çıktısı −3,35). Model E8 kaydıyla eşleşmişti; hata SHAP hesabında oluştu. Bu koşu **ana analize dahil değil** |
| Tanı amaçlı (ana analize dahil değil) | Aynı koşul ayrı süreçte iki kez hesaplandı (`diagnostic_only/`). (a) Kontrol kapalı: 900 satır × 3 sınıf = 2.700 hücrenin **0'ı** toleransı aşıyor; en büyük mutlak fark 2,0·10⁻⁷; LightGBM yerleşik TreeSHAP ile çapraz kontrol farkı 2·10⁻¹⁴; ham skorlar ≤ 8,05 (uç değer yok). (b) Kontrol açık (E6 ile aynı çağrı): **hata yeniden oluşmadı**. Orijinal hata aynı girdilerle tekrarlanamadı; kesin nedeni belirlenemedi. Aday açıklamalar (doğrulanmadı): aynı süreç içinde önceki açıklamalardan kalan bir durum etkisi veya SHAP'ın yerel hesaplamasında belirlenimsiz bir hata. Sürüm ya da çıktı ölçeği uyuşmazlığı bulgularla desteklenmiyor. Protokol gereği tanı değerleri ana analize **eklenmedi** |
| Kurtarma | Kalan iki koşu (19 Mart RF ve LightGBM, tohum 2) ayrı bir çalıştırmayla E6 yöntemiyle hatasız tamamlandı. İlk 9 koşunun kaydı, kurtarma öncesi kopya olarak saklandı (`shap_runs_9of12_before_recovery.jsonl`). Yarım kalmış ilk özet dosyaları silinmedi; `*_partial9_incomplete.*` adıyla işaretlendi |

## 5. Özellik önem sonuçları
**Pay (tohum ortalaması) — M5_SRC ve aynı tohumlarda M4 (E6):**

| Özellik | random RF M5_SRC / M4 | fold RF M5_SRC / M4 | random LGBM M5_SRC / M4 | fold LGBM M5_SRC / M4 |
|---|---|---|---|---|
| TCP_WIN_MSS_IN | 0,228 / 0,225 | 0,247 / 0,222 | 0,157 / 0,132 | 0,175 / **0,001** |
| TCP_WIN_MAX_IN | 0,123 / 0,131 | 0,139 / 0,120 | 0,094 / 0,079 | 0,094 / 0,000 |
| TCP_WIN_MIN_IN | 0,136 / 0,146 | 0,130 / 0,119 | — | — |
| TCP_WIN_SCALE_IN | 0,107 / 0,088 | 0,096 / 0,089 | 0,157 / 0,138 | 0,148 / 0,001 |
| **L4_DST_PORT** | 0,112 / 0,094 | 0,099 / 0,102 | **0,165** / 0,158 | 0,144 / 0,004 |
| IN_BYTES | 0,022 / 0,019 | — | 0,130 / 0,112 | 0,144 / 0,001 |
| FLOW_DURATION_MS | 0,043 / 0,055 | 0,045 / 0,035 | 0,051 / 0,031 | 0,045 / **0,807** |
| L4_SRC_PORT (M5_SRC'de yok) | — / 0,031 | — / 0,097 | — / 0,099 | — / **0,184** |

"—" = o koşulun ilk 10'unda değil; tam değerler `per_run_importance.csv` içinde.

**Gözlemler:**
1. **RF:** Kaynak portun payı (rastgele bölmede 0,031, katlamada 0,097) çıkarıldığında büyük ölçüde zaten öne çıkan TCP pencere alanlarına dağılıyor (katlamada TCP_WIN_MSS_IN 0,222 → 0,247; MAX_IN 0,120 → 0,139). L4_DST_PORT payı ~0,10 düzeyinde ve değişmiyor. M4 ile M5_SRC arasında ortak 21 özelliğin sıralaması çok benzer (τ_b 0,93–0,96).
2. **LightGBM, rastgele bölme:** Kaynak portun payı (0,099) L4_DST_PORT, TCP_WIN_SCALE_IN, TCP_WIN_MSS_IN ve IN_BYTES'a dağılıyor. Sıralama M4 ile benzer (τ_b 0,94).
3. **LightGBM, 19 Mart katlaması:** M4 açıklaması iki özellikte **toplanmış**: süre 0,807 ve L4_SRC_PORT 0,184; diğer tüm özellikler ≤ 0,004. Kaynak port çıkarıldığında (M5_SRC) açıklama TCP pencere alanları, L4_DST_PORT ve IN_BYTES'a yayılıyor ve rastgele bölmedeki örüntüye benziyor. Hata analizinde bu katlamadaki LightGBM M4 modelinde kazancın L4_SRC_PORT (%60) ve sürede (%40) toplandığı ve uç ham skorlar görüldüğü raporlanmıştı. SHAP payları bu gözlemle **tutarlı**.
4. **Sınıf bazlı açıklamalar (M5_SRC):** İki protokolde de benzer.
   - DoS çıktısında L4_DST_PORT ve TCP_WIN_SCALE_IN ilk 2'de.
   - Normal çıktısında TCP_WIN_MSS_IN 1. sırada.
   - PortScan çıktısında RF'de TCP pencere alanları, LightGBM'de IN_BYTES ve TCP_WIN_MAX_IN önde.

   Tam tablo: `summary_tables.md` §2.
5. **Grafik** (`fig_feature_share_fold0319_M4_vs_M5SRC.png`): 19 Mart katlamasında M4 ve M5_SRC paylarını iki model için ayrı panellerde gösteriyor. Paneller kendi ölçeğinde; birimler farklı olduğu için paneller arası büyüklük karşılaştırılmamalı.

## 6. Tohumlar ve protokoller arası kararlılık
| Karşılaştırma | RF (Kendall τ_b / Spearman / top-5) | LightGBM |
|---|---|---|
| Tohumlar arası, rastgele bölme (M5_SRC; 3 çift) | 0,889 (min 0,863) / 0,961 / 5/5 | 0,954 (min 0,941) / 0,993 / 4/5 |
| Tohumlar arası, 19 Mart (M5_SRC) | 0,954 (min 0,941) / 0,992 / 5/5 (3 çift) | 0,931 / 0,988 / 5/5 (**yalnızca 1 çift: tohum 0–2**) |
| Rastgele bölme ↔ 19 Mart (M5_SRC) | **0,912** / 0,978 / 5/5 | **0,922** / 0,983 / 5/5 |
| Rastgele bölme ↔ 19 Mart (M4, E6 referans) | 0,849 / 0,957 / 4/5 | 0,867 / 0,925 / 4/5 |
| M4 ↔ M5_SRC, rastgele bölme (21 ortak özellik) | 0,931 / 0,984 / 5/5 | 0,941 / 0,987 / 4/5 |
| M4 ↔ M5_SRC, 19 Mart (21 ortak özellik) | 0,961 / 0,993 / 5/5 | **0,824** / 0,939 / 4/5 |
| RF ↔ LightGBM (M5_SRC) | rastgele 0,598 / 0,756 / 4/5 · 19 Mart 0,549 / 0,715 / 4/5 | |

- Kaynak port çıkarıldıktan sonra açıklamaların rastgele bölme ile 19 Mart katlaması arasındaki benzerliği, M4'e göre iki modelde de daha yüksek (RF τ_b 0,849 → 0,912; LightGBM 0,867 → 0,922).
- Sıra temelli ölçütler büyüklük yoğunlaşmasını tam yansıtmıyor. LightGBM 19 Mart M4 ↔ M5_SRC karşılaştırmasında τ_b 0,824 görece yüksek, oysa paylar büyük ölçüde farklı (süre 0,807 → 0,045). Bu nedenle sıra benzerliği pay tablolarıyla birlikte okunmalı.
- LightGBM'in 19 Mart katlamasında tohum kararlılığı tek bir tohum çiftine dayanıyor; sınırlı bir bulgu.

## 7. E8 performans bulgularıyla karşılaştırma
| Protokol / model | E8 macro-F1 (tohum 0–2) M4 → M5_SRC | PortScan recall M4 → M5_SRC | Normal yanlış alarm M5_SRC | SHAP gözlemi |
|---|---|---|---|---|
| random / RF | 0,9976–0,9978 → 0,9956–0,9962 | ≈1,000 → ≈1,000 | 0,005–0,006 | L4_SRC_PORT payı 0,031; çıkarılınca TCP pencere alanlarına dağılım |
| random / LGBM | 0,9995–0,9996 → 0,9956–0,9962 | ≈0,999 → ≈1,000 | 0,005–0,006 | L4_SRC_PORT payı 0,099; çıkarılınca L4_DST_PORT, TCP, IN_BYTES'a dağılım |
| 19 Mart / RF | 0,868 → 0,994 | 0,511 → 0,999 | 0,008 | L4_SRC_PORT payı 0,097; çıkarılınca sıralama korunuyor (τ_b 0,96) |
| 19 Mart / LGBM | 0,625 → 0,994 (tohum 0, 2) | 0,001 → 0,999 | 0,008 | M4 açıklaması süre + L4_SRC_PORT'ta yoğun; M5_SRC'de yayılmış ve rastgele bölmeye benzer |

**İlişkilendirme (nedensel değil):**
- En büyük performans değişimi (19 Mart LightGBM), açıklamalardaki en büyük değişimle birlikte görülüyor. M4'te iki özellikte yoğunlaşmış atıf, M5_SRC'de rastgele bölmedekine benzer, yayılmış bir atfa dönüşüyor.
- RF'de 19 Mart'taki PortScan iyileşmesi (0,51 → 0,999), açıklama sıralamasında küçük bir değişiklikle birlikte görülüyor. Kaynak portun payı 0,097'den diğer TCP alanlarına geçiyor.
- Rastgele bölmede açıklamalar ve performans birlikte küçük değişiyor.
- Bir özelliğin SHAP payının artması, performans artışının **nedeni** olarak yorumlanmamalı. SHAP bir modelin girdileri nasıl kullandığını betimler; dağılım farkını veya genellemeyi ölçmez.

## 8. Sınırlılıklar ve alternatif açıklamalar
- **Kapsam:** Tek dosya/dönem dışı katlama (03-19); genel sonuç çıkarılamaz. Bu protokol takvim-zamanı genellemesi değildir.
- **Eksik tohum:** LightGBM 19 Mart'ta 2 tohum (0 ve 2); tohum kararlılığı tek bir çifte dayanıyor. Başarısız koşunun nedeni bilinmiyor.
- **Ölçüm seçimleri:** Açıklama örneklemi sınıf dengeli (300/sınıf), doğal dağılım değil. Arka plan 200 satır; duyarlılığı test edilmedi. Interventional SHAP ilişkili özellikler arasında atfı bölebilir.
- **Birimler ve ölçüt duyarlılığı:** RF olasılık, LightGBM log-odds; büyüklükler modeller arası karşılaştırılamaz. Ortalama \|SHAP\| uç değerlere duyarlı; LightGBM M4 katlama modelindeki 0,807'lik süre payı az sayıda uç katkıdan etkilenmiş olabilir.
- **Alternatif açıklama:** Kaynak port, LightGBM'in varsayılan ayarlarla eğitim dönemlerine aşırı uyum göstermesine aracılık eden alanlardan biri olabilir. Başka ayarlarla (ör. erken durdurma) aynı örüntünün görülüp görülmeyeceği test edilmedi.
- **Yorum sınırı:** Port alanları **veri sızıntısı olarak etiketlenmedi**. L4_DST_PORT hizmet bilgisi taşıyan anlamlı bir özellik ve iki protokolde de önemini koruyor.

## 9. Tekrarlanabilirlik ve dosya bütünlüğü
| Kontrol | Sonuç |
|---|---|
| E1/E5/E6/E7/E8 sonuçları, konfigürasyonlar ve raporlar (83 dosya, `results/E9/pre_run_hashes.sha256`) | Analiz öncesi, tanıdan önce, kurtarmadan önce ve **son kontrolde 83/83 aynı** |
| Model yeniden üretimi | 11/11 ana koşu + 2 tanı koşusu, E8 karışıklık matrisleriyle birebir eşleşti |
| Satır kimliği | Açıklanan satırlar E6 M4 ile 11/11 aynı |
| Kaynaklar (`guard.jsonl`) | 4 çalıştırma (ana 202 s, tanı 40 s ve 35 s, kurtarma 55 s). Koruma hiç devreye girmedi. Disk ~9,70 GB sabit; sayfa dosyası 7.197 MB'ta sabit; en düşük RAM 1,12 GB (ana), 1,71–1,75 GB (diğerleri). Chrome tüm çalıştırmalarda kapalıydı (0 süreç) |
| Değişen kod | Yalnızca yeni E9 modülleri: `shap_e9.py` (kurtarma için koşu seçme seçeneği eklendi; varsayılan davranış aynı), `e9_summarize.py` (eksik koşuları destekleyecek ve durum tablosu üretecek şekilde güncellendi), `e9_diagnose.py` (yalnızca tanı). E6 ve önceki modüller değiştirilmedi |
| Yeniden üretim komutları | `cd src` → `python -m xai_ids_audit.shap_e9` (tamamlanmış koşuları atlar; `--only` ile seçim) → `python -m xai_ids_audit.e9_summarize`. Tanı: `python -m xai_ids_audit.e9_diagnose [--check-additivity]` |

E9 burada sona eriyor; yeni bir deney başlatılmadı. Sonraki aşama: literatür boşluğunun tam metin karşılaştırmasıyla doğrulanması ve makale taslağı.
