# E18 — Depo Dosyaları Envanteri

Tarih: 18 Ekim 2026. **Hiçbir dosya silinmedi, taşınmadı, yeniden adlandırılmadı, paylaşılmadı.** Bu bir envanterdir, paylaşım kararı değildir.

**Kategoriler:**
- `POTENTIALLY SHAREABLE`: karar ve son gözden geçirme sonrası paylaşılabilir.
- `HOLD FOR REVIEW`: insan veya kurum incelemesi gerekli.
- `DO NOT SHARE`: paylaşılmamalı.
- `UNDECIDED`: karar bekliyor.

## İçerik taraması yöntemi
- **Taranan dosyalar:** `src`, `configs`, `tests`, `results`, `reports`, `docs` (literatür PDF/TXT hariç), `README.md`, `requirements.txt` altındaki tüm metin dosyaları (`.py .json .jsonl .md .csv .txt .log .sha256 .xml .html .bib`).
- **Aranan desenler:**
  - IPv4 adresleri;
  - e-posta adresleri;
  - kullanıcı yolu `C:\Users\erdem`;
  - satır ilişkili anahtarlar (`ROW_IDX`, `rows`, `row_ids`, `test_rows`).
- **İkili dosyalar:** Parquet şeması, `.npz` dizi adları ve `.npy` türü/boyutu ayrıca okundu.
- **Sınır:** Tarama desen tabanlıdır. İçeriği okunmayan dosya güvenli kabul edilmedi.

## 1. Kod
| Göreli yol | Tür | İçerik | Risk | Lisans / paylaşım | Kategori | Gerekçe |
|---|---|---|---|---|---|---|
| `src/xai_ids_audit/*.py` (26 dosya) | Python | Veri alma, denetim, E0–E9 boru hatları, özetleyiciler, `run_guarded.py` | IP, e-posta veya kullanıcı yolu bulunmadı. `ROW_IDX` yalnızca değişken adı olarak geçiyor | **Lisans seçilmedi** | UNDECIDED (lisans) → POTENTIALLY SHAREABLE | Kişisel veri yok. Lisans kararı olmadan yayımlanamaz. `paths.py` Kaggle URL'leri içeriyor (kamuya açık) |
| `src/xai_ids_audit/__pycache__/` | Önbellek | Derlenmiş Python | — | — | DO NOT SHARE | Geçici dosya |
| `tests/test_metrics.py`, `tests/test_protocol_leakage.py` | Python | Metrik ve sızıntı testleri (sentetik veri) | Yok | Lisans seçilmedi | UNDECIDED → POTENTIALLY SHAREABLE | Kodla aynı karar |
| `requirements.txt` | Metin | Paket sürümleri | Yorum satırında yerel Python yolu (`C:\Users\erdem\…`) | — | HOLD FOR REVIEW | Kullanıcı adı içeriyor; paylaşılacaksa yorum satırı temizlenmeli (bu aşamada değiştirilmedi) |
| `results/E12/numeric_check.py`, `results/E13/numeric_check_E13.py`, `results/E15/numeric_check_E15.py`, `results/E14/build_*.py`, `results/E15/build_change_matrix.py`, `results/E18/build_shap_summaries.py` | Python | Salt okuma denetim betikleri | Yok | Lisans seçilmedi | UNDECIDED | Kodla aynı karar; denetim aracı olarak ek materyal olabilir |

## 2. Deney yapılandırmaları ve tohumlar
| Göreli yol | İçerik | Risk | Kategori | Gerekçe |
|---|---|---|---|---|
| `configs/e0.json`, `e1.json`, `e5.json`, `e7.json`, `e8.json` | Özellik kümeleri, model ayarları, tohumlar (örnekleme 20261018; model 0–4), örnekleme oranı | Yok (yalnızca göreli veri yolu) | POTENTIALLY SHAREABLE | Yeniden üretim için gerekli; kişisel veri yok. Kodla birlikte paylaşılır |

## 3. Toplulaştırılmış sonuç tabloları
| Göreli yol | İçerik | Risk | Kategori | Gerekçe |
|---|---|---|---|---|
| `results/E1/per_seed.csv`, `summary*.csv`, `paired_diffs.csv`; `results/E5/per_run.csv`, `per_fold_summary.csv`, `per_class_by_fold.csv`, `paired_diffs_by_fold.csv`; `results/E7/*.csv`; `results/E8/per_run_*.csv`, `paired_diffs.csv` | Koşu başına metrikler | Satır düzeyi yok | POTENTIALLY SHAREABLE | Sonuçların denetimi |
| `results/E1/runs.jsonl`, `results/E5/runs.jsonl`, `results/E7/*/runs.jsonl`, `results/E8/*/runs.jsonl`, `results/E0/runs.jsonl` | Metrikler, karışıklık matrisleri, `row_ids_test_sha`/`test_rows_sha` (16 haneli karma) | Satır kimliği listesi yok; yalnızca test kümesinin özet karması | POTENTIALLY SHAREABLE | Karma, satır kimliklerini açığa vurmaz (tek yönlü özet) |
| `results/E5/folds.json`, `results/E7/fold/folds.json`, `results/E8/fold/folds.json` | Katlama dosya listeleri ve sınıf sayıları | Yok | POTENTIALLY SHAREABLE | — |
| `results/*/summary_tables.md`, `results/E8/random_phase_summary.md` | Özet tablolar | Yok | POTENTIALLY SHAREABLE | — |
| `results/error_analysis/*.json`, `*.csv`, `confusion_matrices.md`; `results/E1/error_analysis_FS_seed0.json` | Hata analizi özetleri (medyanlar, KS değerleri, sayılar) | Uzun indeks listesi yok (tarandı). Medyan özellik profilleri içeriyor | HOLD FOR REVIEW | Toplulaştırılmış; ama küçük alt kümelerin (ör. 516 satır) medyan profilleri. Paylaşım öncesi gözden geçirilmeli |
| `results/code_audit/*` | Yazarların kodunun sütun denetimi | Kod alıntıları olabilir | HOLD FOR REVIEW | Üçüncü taraf kod parçaları (lisanssız depo) içerebilir |

## 4. Makale ve rapor taslakları
| Göreli yol | İçerik | Risk | Kategori | Gerekçe |
|---|---|---|---|---|
| `reports/E15_manuscript_revision.md` | Güncel makale taslağı | Yer tutucular | UNDECIDED | Yayın kararına bağlı; ön baskı politikası dergiye bağlı |
| `reports/E0…E17_*.md`, `README.md` | Türkçe çalışma raporları | `E3_data_diagnostics.md` saldırgan/kurban IP adreslerini (10.114.x.x) içeriyor. `E16_publisher_inquiry_draft.md` üçüncü kişi e-postası içeriyor | HOLD FOR REVIEW | İç çalışma kayıtları. Ek materyal yapılacaksa ayıklanmalı. IP içeren rapor paylaşılmamalı veya maskelenmeli |
| `docs/*.md` | Plan ve denetim belgeleri | `docs/code_audit.md` yazarların kodundan alıntılar içerebilir | HOLD FOR REVIEW | — |
| `Yeni_Makale_Calisma_Plani_REVIZE.docx` | Orijinal çalışma planı | İç belge | DO NOT SHARE (öneri) | Kişisel çalışma belgesi |

## 5. Ham veri ve satır düzeyinde veri
| Göreli yol | İçerik | Risk | Kategori | Gerekçe |
|---|---|---|---|---|
| `data/raw/simargl2022/*.csv.zip` (17) ve 2 `.csv` (≈613 MB) | Kaggle ham dosyaları | **IP adresleri dahil tüm alanlar** | DO NOT SHARE | Ham veri yeniden dağıtılmaz (E17 önerisi; karar B2) |
| `data/interim/simargl2022_sample_u0.05_seed20261018/*.parquet` (19) | %5 örneklem | **`IPV4_SRC_ADDR`, `IPV4_DST_ADDR`**, `SOURCE_FILE`, `ROW_IDX`, `SAMPLE_U` (şema okundu) | DO NOT SHARE | Satır düzeyi, IP içeriyor |
| `data/interim/simargl2022_sample_u0.05_seed20261018_dedup_v1/*.parquet` (19) | Tekilleştirilmiş örneklem | Aynı şema (aynı kaynak betik) | DO NOT SHARE | Aynı gerekçe |
| `data/interim/dedup_v1/*.dup.npy` (19) | Satır başına tekilleştirme bayrağı (bool; ör. 51.054 satır) | Orijinal satır sırasına bağlı | HOLD FOR REVIEW | Örneklem kimliği niteliğinde (B2/E17 kararı) |

## 6. IP adresi veya başka tanımlayıcı içeren dosyalar
| Göreli yol | Bulunan | Kategori | Gerekçe |
|---|---|---|---|
| `results/data_audit/e3_diagnostics.json`, `results/logs/e3_diagnostics.log`, `reports/E3_data_diagnostics.md` | Saldırgan ve kurban adresleri, en sık normal adresler (10.114.x.x, 8.8.8.8) | DO NOT SHARE (veya maskelenmiş sürüm, kurum onayıyla) | Veri kümesindeki gerçek ağ adresleri |
| `results/data_audit/e3_attacker_ip_in_normal.json` | Saldırgan IP adresleri | DO NOT SHARE | Aynı |
| `results/E14/raw/*.html`, `results/E16/raw/*.xml` | **Kullanıcının kendi genel IP adresi** (46.196.176.4; bot doğrulama ve Springer sayfalarına gömülü); üçüncü kişilerin e-postaları (USENIX, imec, Springer sayfaları) | **DO NOT SHARE** | Kişisel bilgi; yalnızca iç kanıt kaydı |
| `results/E14/raw/*.json`, `results/E16/raw/*.json` | Crossref, OpenAlex, Kaggle, Semantic Scholar yanıtları; GitHub kaydında e-posta olabilir | HOLD FOR REVIEW | Kamuya açık meta veri; ama ayıklanmadan paylaşılmamalı |
| `reports/E16_publisher_inquiry_draft.md` | Bir makaledeki sorumlu yazar e-postası | DO NOT SHARE | İç taslak |
| `results/E8/guard.jsonl`, `results/E9/guard.jsonl`, `results/logs/e8_*.log`, `results/logs/e9_*.log` | Kullanıcı yolu (`C:/Users/erdem/…`), bellek ve disk ölçümleri | DO NOT SHARE (öneri) | İşletim günlükleri; kullanıcı adı içeriyor; bilimsel değeri yok |

## 7. Örneklem kimliği veya orijinal satır indeksi içeren dosyalar
| Göreli yol | İçerik | Kategori |
|---|---|---|
| `results/E6/shap_*.npz` (24), `results/E9/shap_*.npz` (11), `results/E9/diagnostic_only/*.npz` | `rows` (satır indeksleri; int64, 900), `y`, `pred`, SHAP değerleri | HOLD FOR REVIEW (E9 tanı dosyası: DO NOT SHARE; protokol gereği analiz dışı) |
| `data/interim/*` | `ROW_IDX`, `SOURCE_FILE` | DO NOT SHARE (§5) |
| `results/E9/row_identity_check*.json`, `results/E8/pairing_check.json` | Satır kimliği karşılaştırma özetleri (sayılar ve karmalar) | POTENTIALLY SHAREABLE (içerik: sayılar ve karmalar) |

## 8. Açıklama çıktıları (SHAP)
| Göreli yol | İçerik | Kategori | Gerekçe |
|---|---|---|---|
| `results/E6/*.csv`, `results/E9/*.csv` (stability, rank_similarity, per_run_importance, run_status) | Özellik düzeyinde toplulaştırılmış önem ve sıralama ölçütleri | HOLD FOR REVIEW | Satır düzeyi yok; yine de E18 özetleriyle birlikte kurum incelemesi önerilir |
| `results/E18/shap_*.csv` | E18 toplulaştırılmış özetleri | HOLD FOR REVIEW | `reports/E18_shap_summary_plan.md` |
| `results/E9/fig_feature_share_fold0319_M4_vs_M5SRC.png` | Şekil | POTENTIALLY SHAREABLE | Toplulaştırılmış paylar |
| `results/E6/shap_runs.jsonl`, `results/E9/shap_runs*.jsonl` | Koşu meta verisi (süre, bellek, satır sayısı, `explained_rows_sha`) | POTENTIALLY SHAREABLE | Karma ve sayılar |

LIME çıktısı üretilmedi.

## 9. Geçici dosyalar, günlükler, önbellekler
| Göreli yol | Kategori | Gerekçe |
|---|---|---|
| `results/logs/*.log` (26) | HOLD FOR REVIEW. IP veya kullanıcı yolu içerenler DO NOT SHARE (§6) | Bazıları yalnızca ilerleme çıktısı |
| `results/E1/smoke_*.jsonl`, `results/E6/shap_timing_test.jsonl`, `results/data_audit/memtest.jsonl`, `results/E9/*partial9_incomplete*`, `results/E9/shap_runs_9of12_before_recovery.jsonl` | DO NOT SHARE (öneri) | Duman testi ve ara kayıtlar; ana sonuç değil |
| `results/*/pre_hashes.sha256`, `results/E8/pre_run*_hashes.sha256`, `results/E9/pre_run_hashes.sha256` | POTENTIALLY SHAREABLE | Yalnızca göreli yol ve karma |
| `results/disk_audit_2026-10-18.md`, `results/E8/incident_2026-10-18.md`, `results/E8/pre_run_state.txt` | DO NOT SHARE (öneri) | Makine durumu ve olay kayıtları |
| `experiments/E0/` (boş) | — | — |

## 10. Lisansı veya paylaşım durumu belirsiz üçüncü taraf içerik
| Göreli yol | İçerik | Kategori | Gerekçe |
|---|---|---|---|
| `external/XAI_NIDS/` (85 dosya, ≈16 MB) | Yazarların deposu (commit 2ba38d3) | **DO NOT SHARE** | GitHub `license: null` (`results/E16/raw/github_xai_nids.json`). Yerine commit karması ve bağlantı verilir |
| `docs/literature/**/*.pdf` ve `.txt` | Yayıncı PDF'leri, arXiv sürümleri, kabul edilmiş sürüm ve metin çıkarımları | DO NOT SHARE (öneri) | Telif ve lisans her kaynak için ayrı. Atıf yeterli |

## Özet
| Kategori | Ana gruplar |
|---|---|
| POTENTIALLY SHAREABLE (kararlardan sonra) | Kod ve testler (lisans sonrası), konfigürasyonlar ve tohumlar, koşu başına metrikler, özet tablolar, katlama tanımları, parmak izleri, karma içeren meta veriler, SHAP şekli |
| HOLD FOR REVIEW | Satır indeksli SHAP `.npz` dosyaları, tekilleştirme maskeleri, hata analizi profilleri, SHAP özet CSV'leri, çalışma raporları ve docs, `requirements.txt`, kod denetimi alıntıları, ham meta veri yanıtları |
| DO NOT SHARE | Ham veri, satır düzeyinde parquet örneklemleri, IP içeren tanı dosyaları, kullanıcı IP'si ve e-posta içeren web yanıtları, işletim günlükleri ve guard kayıtları, yazarların deposu, literatür PDF'leri, çalışma planı |
| UNDECIDED | Lisans kararı bekleyen kod; makale taslağının ön baskı olarak paylaşımı |
