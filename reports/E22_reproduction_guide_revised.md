# E18 — Yeniden Üretim Kılavuzu (taslak)

*Sürüm: E22 revizyonu (19 Ekim 2026). Kaynak: `reports/E18_reproduction_guide.md` (değiştirilmedi). E22'de eklenen bölümler: §0 ve sondaki 'E22 notları'. Diğer bölümler E18 metniyle aynıdır.*

Tarih: 18 Ekim 2026.

> **Önemli uyarılar**
> - Bu kılavuzdaki komutlar, projede kayıtlı günlüklerden ve betik başlıklarından derlendi. **E18'de yeniden çalıştırılmadı.** Çalışacakları garanti edilmez; yalnızca kayıtlı kullanımlar belirtilmiştir.
> - Ham veri paylaşımı onaylanmadı. Kılavuz, verinin kullanıcı tarafından Kaggle'dan indirileceğini varsayar ve **veri dağıtımına ilişkin bir taahhüt içermez**.
> - Kod lisansı seçilmedi; kodun hangi koşulla paylaşılacağı açıktır.

## 0. Güvenli çalıştırma (E22 eki)

> Bu bölüm E22'de eklendi. Özgün kılavuz `reports/E18_reproduction_guide.md` değiştirilmedi. Aşağıdaki komutların
> hiçbiri E22'de gerçek veri üzerinde çalıştırılmadı. Sandbox betikleri yalnızca sözdizimi, `--help`, ret testleri ve
> özetleyicilerin geçici dizine yazdırılmasıyla sınandı (`reports/E22_technical_changes.md`).

**Üzerine yazma riskleri (özgün betikler):**

| Betik | Sabit çıktı | Risk |
|---|---|---|
| `ingest_simargl2022` | `data/interim/simargl2022_sample_u…/`, `results/data_audit/file_stats_seed…json` | Örneklem ve istatistik dosyalarının üzerine yazar; ham dosya yoksa indirir |
| `e3_row_index` | `data/interim/row_index_v1/`, `data/interim/dedup_v1/*.dup.npy`, `results/data_audit/e3_duplicates.json` | Tekilleştirme maskelerinin ve sayım dosyasının üzerine yazar |
| `e3_diagnostics` | `data/interim/…_dedup_v1/`, `results/data_audit/e3_diagnostics.json` | Tekilleştirilmiş örneklemin üzerine yazar |
| `e0/e1/e5/e7/e8_summarize`, `shap_e3e6_summarize`, `e9_summarize` | `results/E0`, `E1`, `E5`, `E6`, `E7`, `E8`, `E9` | Özet tabloların üzerine yazar |
| `results/E18/build_shap_summaries.py`, `results/E15/numeric_check_E15.py` | `results/E18/…`, `results/E15/…` | Önceki aşama dosyalarının üzerine yazar |
| `e1_pipeline`, `e5_pipeline`, `shap_e3e6`, `shap_e9` | `--out` veya `results/…` | Ekleme modunda; mevcut koşuları atlar. Yeni tekrar için **yeni `--out`** gerekir |

**Güvenli yöntem:**
1. **Ayrı çıktı kökü:** Yeni bir dizin seçin, ör. `results/E23_repro/` (yeni ve boş olmalı).
2. **Sandbox betikleri** (`results/E22/sandbox/xai_ids_audit_e22/`). Çalıştırma: `PYTHONPATH=src;results/E22/sandbox python -m xai_ids_audit_e22.<betik> …`
   - Özetleyiciler: `--out-dir <yeni_dizin>`
   - `e3_row_index`: `--idx-dir --dup-dir --audit-dir` (üçü birlikte)
   - `e3_diagnostics`: `--dst-dir --audit-out` (birlikte; girdiler `--dup-dir --idx-dir --audit-in`)
   - `ingest_simargl2022`: `--sample-root --audit-dir` (birlikte) ve `--no-download`

   Verilen dizin yeni ya da boş değilse betik çalışmadan durur; var olan hiçbir dosyanın üzerine yazılmaz. Seçenek verilmezse davranış özgün betikle aynıdır, yani **varsayılan hâlâ özgün konumlara yazar**.
3. **Boru hatları:** `--out <yeni_kök>/E1/runs.jsonl` gibi yeni dosya yolları verin.
4. **Karmalar:** Çalıştırmadan önce ve sonra `results/`, `data/`, `reports/` karmaları alınmalı (`reports/E22_reproduction_safety_plan.md`).
5. **Ham veri:** Yalnızca okunur. Ham dosya yoksa indirme yapılmamalı (`--no-download`).

## 1. Yazılım ve ortam
| Öğe | Kayıtlı değer | Kaynak |
|---|---|---|
| Python | 3.12.7 (Windows 11) | `requirements.txt` |
| Paketler | numpy 2.2.2, pandas 2.2.3, pyarrow 19.0.0, scipy 1.15.1, scikit-learn 1.8.0, imbalanced-learn 0.14.1, lightgbm 4.6.0, tensorflow 2.20.0 (yalnızca E0 DNN), shap 0.51.0, matplotlib 3.9.2, psutil 6.0.0 | `requirements.txt` |
| Donanım | 8 GB RAM; disk sınırlı. %1 örneklem bu nedenle seçildi | `docs/data_requirements.md`; E15 §4.2 |
| Çalışma dizini | Komutlar `src/` altından `python -m xai_ids_audit.<modül>` biçiminde çalıştırıldı | `results/E8/guard.jsonl`, `results/E9/guard.jsonl` |
| Kaynak koruyucu | `run_guarded.py`: disk, sayfa dosyası ve RAM eşikleri. Windows'a özgü ölçümler içerir | `src/xai_ids_audit/run_guarded.py` |

## 2. Veri kaynağı ve bilinen belirsizlikler
- **Kaynak:** Kaggle "Simargl2022" (`h2020simargl/simargl2022`; sürüm 1, 13.05.2022; CC BY 4.0). XAI-IDS kodunun okuduğu 19 CSV dosyası kullanıldı; malware dosyası betiklerde yorum satırı olduğu için dışarıda.
- **Belirsizlik 1:** Kaggle sayfası veriyi "44 unique features" olarak tanımlıyor ve Mihailescu 2021'e atıf istiyor. Dosyalarda ise Mart 2022 kayıtları, 3 sınıf ve 31 ortak sütun var. Bir inceleme veriyi Komisarek 2022'ye bağlıyor; bu yayının tam metni okunamadı. Hangi tanımın doğru olduğu bilinmiyor (E15 §4.1).
- **Belirsizlik 2:** FIRST/LAST_SWITCHED belgelerde sysUptime (ms) olarak tanımlı; gözlenen birim saniye. Takvim zamanı olarak doğrulanmadı ve hiçbir yerde takvim zamanı olarak kullanılmadı.
- **Belirsizlik 3:** Kaggle sayfası değişirse veya kaldırılırsa yeniden üretim mümkün olmayabilir. Kaydedilen ZIP SHA-256 değerleri `results/data_audit/file_stats_seed20261018.json` dosyasında.

## 3. Beklenen veri yapısı
- `data/raw/simargl2022/`: 17 `.csv.zip` + 2 `.csv` (yerel durum). Betik CSV'yi diske açmadan okur.
- **Sütunlar:** 29 özellik + `ALERT` + `ANALYSIS_TIMESTAMP`. Altı dosyada ek `ANOMALY` sütunu var. Etiket `ALERT`; ham metindeki `None` etiketi pandas'ta NaN okunur ve yükleyicide "None" olarak geri yüklenir (`reports/E0_report.md` §2).
- **Toplam:** 30.147.687 satır (`results/data_audit/e3_duplicates.json`).

## 4. Veri alma, örnekleme ve tekilleştirme
| Adım | Komut (kayıtlı kullanım) | Çıktı | Not |
|---|---|---|---|
| İndirme + tam dosya istatistikleri + %5 örneklem | `python -m xai_ids_audit.ingest_simargl2022 --store-frac 0.05 --seed 20261018` (betik başlığı) | `data/interim/simargl2022_sample_u0.05_seed20261018/*.parquet`, `results/data_audit/file_stats_seed20261018.json` | Dosya i için `PCG64(SeedSequence([20261018, i]))` ile satır başına U. U < 0,05 saklanır; deneyler U < 0,01 kullanır |
| Satır karmaları ve tekilleştirme | `python -m xai_ids_audit.e3_row_index` (README; ≈6 dk, +375 MB) | `data/interim/row_index_v1/` (**E3 sonrası kullanıcı onayıyla silindi**), `data/interim/dedup_v1/*.dup.npy` | 31 ortak sütunun ham metni 64-bit karma; ilk geçiş korunur |
| Tanılar ve tekilleştirilmiş örneklem | `python -m xai_ids_audit.e3_diagnostics` (README) | `data/interim/…_dedup_v1/`, `results/data_audit/e3_diagnostics.json` | `row_index_v1` gerektirir. Yeniden üretim için önce `e3_row_index` çalıştırılmalı |
| E1–E9 veri kümesi | e1/e5 boru hatları U < 0,01 süzgecini uygular | 243.743 satır (DoS 51.347; Normal 150.758; PortScan 41.638) | `results/logs/e1_runs.log` ilk satırı |

## 5–6. Bölmeler, ölçekleme ve aşırı örnekleme (E1–E9)
- **P1 (rastgele bölme):** Tabakalı 70/30, tohum 0–4; tüm koşullar aynı test satırlarını kullanır (test karması `row_ids_test_sha` kayıtlı).
- **P2 (dosya/dönem dışı):** Dosya adındaki güne göre 6 katlama. Uygun katlamalar 15, 16, 19 ve 20 Mart (her sınıftan ≥100 test satırı). Tanımlar `results/E5/folds.json` dosyasında.
- **Ön işleme:** Önce bölme. Ardından MinMax ölçekleme ve `RandomOverSampler('not majority')` **yalnızca eğitim verisinde**; test kümesi doğal dağılımda.
- **Otomatik kontroller:** `check_invariants`. Sentetik testler: `tests/test_protocol_leakage.py` (E1 raporunda 3/3 geçti).

## 7. E0 protokolünün farkı
- **Amaç:** Yalnızca yayımlanmış sonuçlarla karşılaştırma.
- **Veri:** Tekilleştirilmemiş 301.472 satır.
- **İşlem sırası (betiklerdeki gibi):**
  1. `fillna(0)`;
  2. **tüm örneklemde** x/|max| ölçekleme;
  3. tekilleştirme;
  4. tabakasız bölme (RF 0,80 / LGBM 0,70 / DNN 0,60);
  5. **eğitim ve test kümesinde** oversampling;
  6. birleştirilmiş OvR metrikleri.
- **Kaynaklar:** `configs/e0.json` (`variants.R`), `reports/E0_report.md` §3.
- **Komut:** `python -m xai_ids_audit.e0_pipeline` (seçenekler: `--models`, `--variants`, `--feature-sets`) ve özet için `xai_ids_audit.e0_summarize`.
- **Uyarı:** E0 sonuçları E1–E9 ile karşılaştırılamaz.

## 8. E1 ve E5
| Deney | Komut (kayıtlı) | Çıktı |
|---|---|---|
| E1 (P1) | `python -m xai_ids_audit.e1_pipeline --config ../configs/e1.json --models RF LGBM DUMMY` (varsayılanlar betikte) → `xai_ids_audit.e1_summarize` | `results/E1/runs.jsonl`, `per_seed.csv`, `summary_tables.md` |
| E5 (P2) | `python -m xai_ids_audit.e5_pipeline --config ../configs/e5.json` → `xai_ids_audit.e5_summarize` | `results/E5/runs.jsonl`, `per_run.csv` |
| E7/E8 (port ablasyonu) | `python -m xai_ids_audit.e1_pipeline --config ../configs/e8.json --models RF LGBM --out ../results/E8/random/runs.jsonl`; `python -m xai_ids_audit.e5_pipeline --config ../configs/e8.json --models RF LGBM --out ../results/E8/fold/runs.jsonl` (guard kayıtlarından) → `e7_summarize`, `e8_summarize` | `results/E7`, `results/E8` |

**Konfigürasyon karması:** Her koşu `config_hash` taşıyor (ör. E1 `1f23d5bd5579b962`, E5 `cc734bc824f9569a`; günlüklerin ilk satırı).

## 9. E6–E9 açıklanabilirlik
| Adım | Komut (kayıtlı) | Not |
|---|---|---|
| E3/E6 SHAP | `python -m xai_ids_audit.shap_e3e6` (seçenekler `--seeds`, `--models`, `--protocols`) → `shap_e3e6_summarize` | TreeExplainer, interventional; 200 arka plan satırı; sınıf başına 300 açıklanan satır; fold 19 Mart. Modeller kayıtlı karışıklık matrisleriyle doğrulanır |
| E9 SHAP (M5_SRC) | `python -m xai_ids_audit.shap_e9`; kurtarma: `--only fold:RF:2 fold:LGBM:2` → `e9_summarize` | 11/12 koşu. fold/LGBM/tohum 1 toplamsallık hatası nedeniyle dışarıda; tanı değerleri analiz dışı |
| Hata analizi | `xai_ids_audit.error_analysis`, `error_analysis_lgbm` | 16 yeniden fit, kayıtlı sonuçlarla birebir |
| Toplulaştırılmış SHAP özetleri | `python results/E18/build_shap_summaries.py` (proje kökünden; **E18'de çalıştırıldı**) | Yalnızca kayıtlı `.npz` okunur |

## 10. Raporlar ve tablolar
- **Özet tablolar:** `*_summarize.py` betikleri üretir (`results/*/summary_tables.md`).
- **Makale sayılarının denetimi:** `results/E15/numeric_check_E15.py` (proje kökünden; E15'te çalıştırıldı; 147/151 doğrulandı).

## 11. Doğrulama ve bütünlük
- **ZIP SHA-256:** `results/data_audit/file_stats_seed20261018.json`.
- **Test satırı karmaları:** `row_ids_test_sha` / `test_rows_sha`; koşular arası eşleşme kontrolü `results/E8/pairing_check.json`.
- **SHAP model doğrulaması:** `results/E6/verification.json`, `results/E9/row_identity_check.json`.
- **Dosya bütünlüğü:** `results/E11…E18/pre_hashes.sha256` ile `sha256sum -c`.

## 12. Bilinen sınırlamalar ve çözülemeyen konular
- %1 örneklem; ayarlanmamış hiperparametreler; dört uygun katlama.
- Dosya/dönem dışı test zamansal değil.
- Veri sürümü belirsizliği (§2). Komisarek 2022 ve TON 2026'nın yayımlanmış sürümüne erişilemedi.
- `row_index_v1` silindiği için tekilleştirme adımı yeniden çalıştırılmalı.
- Windows'a özgü kaynak koruyucu.
- Yazarların XAI_NIDS kodu çalıştırılmadı ve lisansı olmadığı için dağıtılmayacak (öneri).
- E9'da bir SHAP koşusu açıklanamayan bir nedenle başarısız oldu.
- **Yeniden üretilemeyenler:** Ham veriye erişim olmadan hiçbir deney adımı yeniden üretilemez. Kaggle erişimi bu kılavuzun ön koşulu.


## E22 notları
- **E21 doğrulamaları:** Ortam (11/11 paket), sözdizimi, içe aktarma, sentetik testler (7/7), ham dosya karmaları (19/19), örnekleme RNG'si (19/19), tekilleştirme çıktılarının tutarlılığı (19/19), config karmaları (6/6), P1 bölmesi (5/5) ve P2 katlamaları (6/6) salt okunur olarak doğrulandı (`reports/E21/`). **Hiçbir model deneyi yeniden üretilmedi.**
- **E22 doğrulaması:** Sandbox özetleyicileri geçici bir dizine yazdırıldı. 7 betiğin ürettiği 32 dosya mevcut özet dosyalarıyla bayt düzeyinde aynı. Bu, özet adımının kayıtlı koşulardan yeniden üretildiğini gösterir; deneylerin yeniden üretildiğini göstermez.
- **Ortam dosyası:** Yol içermeyen ve `pytest==9.0.3`, `PyMuPDF==1.26.0` sabitlenmiş kopya: `results/E22/sandbox/requirements_E22.txt`. Özgün `requirements.txt` değiştirilmedi.
- **Veri dağıtımı:** Bu kılavuz veri dağıtımı taahhüt etmez; veri Kaggle'dan indirilmelidir.
