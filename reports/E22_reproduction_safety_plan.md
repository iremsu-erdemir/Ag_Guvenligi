# E22 — Güvenli Deney Tekrarı Planı

Tarih: 19 Ekim 2026. **Bu bir plandır; E22'de hiçbir deney çalıştırılmadı.** Uygulanması model eğitimi içerdiği için ayrı onay gerektirir.

## 1. Ayrı çıktı kökü
- Yeni bir kök seçilir, ör. `results/E23_repro/` (yeni ve boş).
  - Boru hatları: `--out results/E23_repro/E1/runs.jsonl` gibi yeni dosyalar.
  - Özetleyiciler: sandbox sürümleriyle `--out-dir results/E23_repro/E1_summary/`.
  - Tekilleştirme: `--idx-dir`, `--dup-dir`, `--audit-dir` ile `data/interim/E23_repro/…` ve `results/E23_repro/data_audit/`.
- `e0_pipeline`, `shap_e3e6`, `shap_e9` ve `error_analysis*` sabit yollara yazdığı için:
  - (a) önce bunlara da dizin seçeneği eklenir (yeni sürüm), **veya**
  - (b) projenin salt okunur bir kopyasında (ayrı çalışma dizini) çalıştırılır.

## 2. Üzerine yazmanın engellenmesi
- Sandbox seçenekleri dolu dizine yazmayı reddeder.
- Boru hatları ekleme modunda çalışır ve farklı config karmasında durur. Yine de **yeni `--out`** zorunlu tutulmalı.
- Özgün özetleyiciler ve özgün `e3_*` betikleri tekrar sırasında **kullanılmamalı**.

## 3. Girdi ve konfigürasyon doğrulaması (çalıştırma öncesi)
1. Ham dosya SHA-256'ları `results/data_audit/file_stats_seed20261018.json` ile aynı olmalı (E21: 19/19).
2. Örneklem: `SeedSequence([20261018, i])` ile U yeniden üretimi (E21: 19/19).
3. Tekilleştirilmiş örneklem = %5 örneklem − işaretli satırlar (E21: 19/19); %1 sayıları 301.472 ve 243.743.
4. Config karmaları kayıtlarla aynı (E21: 6/6).
5. Ortam: Python 3.12.7; `requirements_E22.txt` sürümleri.

## 4. Karmalar
- **Önce:** `results/`, `configs/`, `reports/`, `docs/`, `data/interim/`, `src/`, `tests/`, ayrıca `data/raw/`, `*.npy`, `external/` ve kök dosyalar. Format: E21/E22 `pre_hashes*.sha256`.
- **Sonra:** Aynı listeler `sha256sum -c` ile kontrol edilir. Yalnızca yeni çıktı kökünde yeni dosyalar beklenir; listedeki her fark başarısızlık sayılır.

## 5. Başarı ölçütleri
Bir deney hücresi (ör. E1, RF, ALL26, tohum 0) ancak **hepsi** sağlanırsa "yeniden üretildi" sayılır:
1. Girdi doğrulamaları (§3) geçti.
2. Test kümesi karması (`row_ids_test_sha` / `test_rows_sha`) kayıtla aynı.
3. Karışıklık matrisi kayıtla **birebir** aynı. Aynı kod, sürüm ve tohumla deterministik beklenir; E5 hata analizinde 16/16 birebir gözlenmişti.
4. Metrikler (accuracy, macro-F1, MCC, balanced accuracy, sınıf bazında recall) kayıtla aynı. Karışıklık matrisi birebir ise metrikler de aynı olmalı. Kayan nokta farkı için tolerans 1e-12; daha büyük fark başarısızlık.
5. Önceki dosyaların karmaları değişmedi.
6. Özet tabloları yeni kökte üretilip mevcut tablolarla karşılaştırıldı.

**Kısmi sonuçlar:**
- Kodun hatasız çalışması tek başına yeterli değil.
- Karışıklık matrisi farklıysa sonuç "yeniden üretilemedi" olarak raporlanır ve fark incelenir: kütüphane sürümü, işletim sistemi veya iş parçacığı sayısı (LightGBM).

## 6. Karşılaştırma yöntemi
- Yeni `runs.jsonl` ile kayıtlı `runs.jsonl`, (model, özellik kümesi, tohum[, katlama]) anahtarıyla eşleştirilir.
- Karışıklık matrisleri ve metrikler alan alan karşılaştırılır. Fark tablosu yeni kökte yazılır.
- SHAP için (ayrı onay): model doğrulaması (`model_verified_against_stored_confusion_matrix`) ve özellik düzeyinde paylar karşılaştırılır. Satır bazında SHAP dosyaları paylaşılmaz.

## 7. Önerilen ilk adım (onay sonrası)
- **İlk adım:** En küçük kapsamlı tekrar: E1, RF, ALL26, tohum 0 (tek model). Ardından LightGBM aynı hücre.
- **Sonra:** P2'de bir katlama.
- **Sınır:** Tam tekrar ancak bu adımlar geçerse planlanmalı. Kaynak koruyucu (`run_guarded.py`) kullanılmalı.
