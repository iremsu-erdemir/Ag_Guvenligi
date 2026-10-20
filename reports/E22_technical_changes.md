# E22 — Teknik Değişiklikler

Tarih: 19 Ekim 2026. **Özgün dosyaların hiçbiri değiştirilmedi.** Tüm değişiklikler yeni kopyalarda:
- `results/E22/sandbox/`;
- `reports/E22_reproduction_guide_revised.md`.

## 1. Değerlendirilen E21 önerileri
| # | Öneri | Karar | Uygulama |
|---|---|---|---|
| 1 | `requirements.txt` yorumundaki kullanıcı yolunu kaldırmak | **Uygulandı (kopyada)** | `results/E22/sandbox/requirements_E22.txt` |
| 2 | `pytest` ve `PyMuPDF` sürümlerini sabitlemek | **Uygulandı (kopyada)** | `pytest==9.0.3`, `PyMuPDF==1.26.0` (E21'de gözlenen sürümler) |
| 3 | Veri alma, tekilleştirme ve özet betiklerine isteğe bağlı çıktı dizini | **Uygulandı (sandbox kopyaları)** | 10 betik; aşağıda |
| 4 | Kılavuza üzerine yazma riskleri ve güvenli yöntem | **Uygulandı (yeni dosya)** | `reports/E22_reproduction_guide_revised.md` (§0 ve "E22 notları") |

Özgün `requirements.txt`, `src/` ve E18 kılavuzu değişmedi (parmak izi kontrolü: `results/E22/integrity_check.md`). Yamaların özgün dosyalara aktarılması yazar kararıdır.

## 2. Çıktı dizini parametreleri (sandbox)
**Konum ve çalıştırma:**
- Konum: `results/E22/sandbox/xai_ids_audit_e22/`.
- Çalıştırma: `PYTHONPATH=src;results/E22/sandbox python -m xai_ids_audit_e22.<betik>`.
- Üreten betik: `results/E22/make_sandbox.py`. Her değişikliğin özgün dosyada tam bir kez bulunması zorunlu.
- Fark dosyaları: `results/E22/sandbox_diffs/*.diff`.

**İlkeler:**
1. **Varsayılan davranış aynı:** Yeni seçenek verilmezse betik özgün konumlara yazar.
2. **Yeni veya boş dizin şartı:** Açıkça verilen çıktı dizini yeni ya da boş olmalı (`_e22_prepare_out_dir`). Değilse betik **hiçbir iş yapmadan** durur.
3. **Üzerine yazma yok:** Açık dizin modunda var olan dosyanın üzerine yazılmaz (`_e22_guard`).
4. **Karışık konum yok:** Birden çok çıktısı olan betiklerde çıktı seçeneklerinin **hepsi birlikte** verilmelidir; böylece yeni ve özgün konumlar karışmaz.
5. **İçe aktarmalar:** Göreli içe aktarmalar özgün pakete (`xai_ids_audit`) yönlendirildi; değişmeyen modüller kopyalanmadı.

| Betik | Mevcut varsayılan davranış | Yeni seçenekler | Risk ve uyumluluk |
|---|---|---|---|
| `e3_row_index` | `data/interim/row_index_v1`, `data/interim/dedup_v1`, `results/data_audit/e3_duplicates.json` yollarına yazar (üzerine yazar) | `--idx-dir --dup-dir --audit-dir` (üçü birlikte) | Varsayılan aynı. `main()` artık `argv` alıyor; argümansız çağrı özgünle aynı |
| `e3_diagnostics` | `…_dedup_v1/` ve `results/data_audit/e3_diagnostics.json` yollarına yazar | Çıktı: `--dst-dir --audit-out` (birlikte). Girdi: `--dup-dir --idx-dir --audit-in` | Varsayılan aynı |
| `ingest_simargl2022` | `data/interim/simargl2022_sample_u…/`, `results/data_audit/file_stats_seed…json`; ham dosya yoksa indirir | `--sample-root --audit-dir` (birlikte); `--no-download` (indirmez ve Kaggle listesini atlar) | Varsayılan aynı. `--no-download` ile `kaggle_listed_bytes` boş kalır |
| `e0_summarize` | `results/E0/summary_long.csv`, `summary_table.md` | `--out-dir` | Girdiler hâlâ özgün konumlardan okunur |
| `e1_summarize` | `results/E1/` altında 5 dosya | `--out-dir` | Aynı |
| `e5_summarize` | `results/E5/` altında 5 dosya | `--out-dir` | Aynı |
| `e7_summarize` | `results/E7/` altında 5 dosya | `--out-dir` | Aynı |
| `e8_summarize` | `results/E8/` altında 5 dosya | `--out-dir` | Aynı. Yerel `guard` değişkeniyle ad çakışması ilk denemede hata verdi; yardımcılar takma adla içe aktarılarak giderildi |
| `shap_e3e6_summarize` | `results/E6/` altında 4 dosya | `--out-dir` | Aynı |
| `e9_summarize` | `results/E9/` altında 6 dosya | `--out-dir` | Aynı |

**Çıktı dizini seçeneği eklenmeyenler:**
- **Boru hatları** (`e1_pipeline`, `e5_pipeline`): Zaten `--out` var ve ekleme modunda.
- **`e0_pipeline`:** `--out` yok, `results/E0/runs.jsonl` dosyasına ekleme yapar. Kod değiştirilmedi; önerildi.
- **`shap_e3e6`, `shap_e9`:** `results/E6` ve `results/E9` altına yazar. `shap_e3e6` yalnızca dosya adı için `--out` sunuyor, dizin için değil. Önerildi.
- **`error_analysis`, `error_analysis_lgbm`:** Sabit yollar. Önerildi.
- **`results/E18/build_shap_summaries.py`, `results/E15/numeric_check_E15.py`:** Önceki aşama dosyalarına yazar. Önerildi; değiştirilmedi.

## 3. Yapılan düşük riskli kontroller
Günlükler `results/E22/logs/`. Kullanıcı yolları maskelendi.

| Kontrol | Sonuç |
|---|---|
| Sözdizimi (12 sandbox dosyası) ve içe aktarma (11 modül) | Hatasız (`01`) |
| `--help` (10 betik) | Hepsi çıkış kodu 0 (`02`) |
| Ret testleri: eksik seçenek kombinasyonu (3) ve dolu hedef dizin (10) | **13/13 reddedildi**, çıkış kodu 1. Hiçbir dizin oluşmadı; veri okunmadan durdu (`03`) |
| Özetleyicilerin geçici bir dizine yazdırılması (proje dışında, oturum geçici klasörü) | 7 betik, **32 dosya, 32'si mevcut dosyalarla bayt düzeyinde aynı** (`04`) |
| Aynı (artık dolu) dizine ikinci çalıştırma | Reddedildi (`05`) |

**Notlar:**
- Özetleyiciler kayıtlı koşu kayıtlarından deterministik tablolar üretir. Bu kontrol yeni metrik üretmedi: çıktılar mevcut dosyalarla aynı ve geçici dizinde kaldı.
- Model eğitimi, SHAP hesabı ve ham veri üzerinde tekilleştirme veya veri alma yapılmadı.
- `e3_row_index`, `e3_diagnostics` ve `ingest_simargl2022` yalnızca `--help` ve ret testleriyle sınandı. Başarılı bir çalıştırmaları sınanmadı, çünkü ham veri okumayı gerektirir.

## 4. Önce/sonra farkları
| Dosya | Eklenen / silinen satır (unified diff) |
|---|---|
| `e3_row_index` | +24 / −6 |
| `e3_diagnostics` | +32 / −5 |
| `ingest_simargl2022` | +23 / −6 |
| `e0_summarize` | +16 / −4 |
| `e1_summarize` | +19 / −7 |
| `e5_summarize` | +19 / −7 |
| `e7_summarize` | +19 / −7 |
| `e8_summarize` | +20 / −8 |
| `shap_e3e6_summarize` | +19 / −7 |
| `e9_summarize` | +21 / −9 |

Tam farklar `results/E22/sandbox_diffs/`.

**`requirements_E22.txt`:**
- İlk üç yorum satırı yeniden yazıldı; yol yok.
- `PyMuPDF` satırı sabitlendi; `pytest` satırı eklendi.
- Satır sonları LF'ye dönüştü; özgün dosyada CRLF.

## 5. Bilinen sınırlar
- Yamalar yazarlar tarafından gözden geçirilmedi.
- Windows dışı ortamda sınanmadı.
- Ayrı paket adı (`xai_ids_audit_e22`) özgün paketle birlikte `PYTHONPATH` gerektiriyor. Kalıcı çözüm, onaydan sonra yamaların `src/` altına yeni bir sürüm olarak aktarılması.
