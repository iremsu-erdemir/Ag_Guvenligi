# E21 — Yeniden Üretim Denetimi

Tarih: 19 Ekim 2026 · Kaynak: `reports/E18_reproduction_guide.md` · Tablo: `results/E21/reproducibility_status.csv` · Günlükler: `results/E21/logs/01–11`.

**Yapılmayanlar:** Model eğitimi, tam veri tekilleştirmesi, SHAP hesaplaması, E9 tamamlama ve yeni performans sonucu üretimi yapılmadı. Hiçbir deney yeniden üretilmedi.

## 1. Kılavuzdaki komutların sınıflandırılması
Kılavuzda **24 somut komut** var; 2 atıf daha bulunuyor ama bunlar komut değil (genel `python -m xai_ids_audit.<modül>` kalıbı ve boru hattı içi `check_invariants`).

| Sınıf | Komutlar (ID) | Sayı | Çalıştırıldı mı |
|---|---|---|---|
| 1 Salt okunur inceleme | — | 0 | — |
| 2 Ortam/bağımlılık (bütünlük) | G24 `sha256sum -c` | 1 | **Evet** |
| 3 Veri hazırlama ve tekilleştirme | G01 ingest, G02 e3_row_index, G03 e3_diagnostics | 3 | Hayır (G01 yalnızca `--help`) |
| 4 Model eğitimi | G04 e0, G06 e1 (E1), G08 e5 (E5), G10 e1 (E8), G11 e5 (E8) | 5 | Hayır (G04, G06, G08 yalnızca `--help`) |
| 5 Değerlendirme/metrik (yeniden fit içerir) | G19 error_analysis, G20 error_analysis_lgbm, G23 sentetik test | 3 | **G23 evet**; G19–G20 hayır |
| 6 SHAP | G14 shap_e3e6, G16 shap_e9, G17 shap_e9 --only | 3 | Hayır (G14, G16 yalnızca `--help`) |
| 7 Rapor/tablo | G05, G07, G09, G12, G13, G15, G18 (özetleyiciler), G21 SHAP özetleri, G22 sayısal kontrol | 9 | Hayır |

- **Kılavuzdan çalıştırılan:** 2 komut (G23, G24).
- **Yalnızca `--help`:** 9 betik (argüman ayrıştırma; `main()` içinde `parse_args` başka işten önce geliyor, kodda kontrol edildi). Bunlar komutun çalıştırılması sayılmaz.

## 2. E21'de ek olarak çalıştırılan güvenli kontroller
| ID | Kontrol | Sonuç |
|---|---|---|
| V01 | Python, OS ve paket sürümleri | Gereksinimlerle aynı (11/11) |
| V02 | Bellekte sözdizimi (28 dosya) | Hatasız |
| V03 | 25 modülün içe aktarılması | Hatasız |
| V04 | Config karmaları (6 koşu dosyası) | 6/6 aynı |
| V05 | Veri dizinlerinin varlığı | `row_index_v1` dışında mevcut |
| G01 destek | Örnekleme RNG'sinin yeniden üretimi | 19/19 |
| G02/G03 destek | Tekilleştirme çıktılarının tutarlılığı | 19/19 |
| G06 destek | Veri yükleme + P1 bölmesi (eğitim yok) | 243.743 satır; 5/5 test karması aynı |
| G08 destek | P2 katlamalarının kurulması (eğitim yok) | 6/6 test karması aynı |
| — | pytest (2 test dosyası) | 7/7 geçti |

## 3. Çalıştırılmayan komutlar ve nedenleri
| Neden | Komutlar |
|---|---|
| Model eğitimi (aşama dışı) | G04, G06, G08, G10, G11, G14, G16, G17, G19, G20 |
| Mevcut dosyaların üzerine yazma riski (sabit çıktı yolları) | G01, G02, G03, G05, G07, G09, G12, G13, G15, G18, G21 (E18 dosyaları), G22 (E15 dosyası) |
| Eksik girdi | G03 (`row_index_v1` yok) |
| Eksik bağımlılık | Yok |

## 4. Durum özeti (`reproduction_status`)
| Durum | Sayı | Not |
|---|---|---|
| verified | 7 | G23, G24, V01–V05. Hiçbiri bir deneyin yeniden üretimi değil |
| partially_verified | 4 | G01 (örnekleme), G02 (tekilleştirme çıktıları), G06 (P1 veri ve bölme), G08 (P2 katlamaları). Model eğitimi ve metrikler doğrulanmadı |
| documented_not_executed | 17 | — |
| blocked | 1 | G03 |
| not_applicable | 2 | — |

## 5. Kılavuzla gerçek yapı arasındaki farklar
- **G06:** Kılavuz `--models RF LGBM DUMMY` diyor. Betik varsayılanı `RF LGBM`; `DUMMY` desteği betikte var (`make_model`) ve E1 kayıtlarında DUMMY koşuları bulunuyor (60 satır). Komut tutarlı.
- **Komut dizini:** Komutların `src/` dizininden çalıştırıldığı kayıtlı (guard kayıtları); `--config ../configs/…` buna göre yazılmış. Kılavuz bunu belirtiyor.
- **G21 ve G22:** Proje kökünden çalıştırılır ve önceki aşama dosyalarının üzerine yazar. Kılavuzda bu risk belirtilmemiş.
- **Özetleyiciler:** Sabit yollara yazıyor. Kılavuzda üzerine yazma uyarısı yok. Yeniden üretim için ayrı bir çalışma kopyası veya çıktı dizini parametresi önerilir.
- **Tekilleştirme:** `e3_diagnostics`, `row_index_v1` gerektiriyor; kılavuz bunu doğru belirtiyor. `e3_row_index`'in mevcut maskelerin üzerine yazacağı kılavuzda yok.

## 6. Sonuç
- **Doğrulanan:** Ortam, sözdizimi, içe aktarma, sentetik testler, girdi karmaları, örnekleme, tekilleştirme çıktılarının tutarlılığı, config karmaları, P1 bölmesi ve P2 katlamaları.
- **Doğrulanmayan:** Hiçbir model eğitimi, metrik, SHAP sonucu veya tablo yeniden üretilmedi. "Deneyler yeniden üretildi" denemez.
