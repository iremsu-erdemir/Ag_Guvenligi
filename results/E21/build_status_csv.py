"""E21: write results/E21/reproducibility_status.csv (UTF-8 BOM, all fields quoted). Values transcribe the checks
whose logs are in results/E21/logs/ (01–11)."""
import csv

L = "results/E21/logs/"
rows = [
# step_id, stage, command_or_procedure, inputs_available, dependencies_available, overwrite_risk, executed, execution_result, reproduction_status, limitations
("G01", "3 veri hazırlama", "python -m xai_ids_audit.ingest_simargl2022 --store-frac 0.05 --seed 20261018", "evet (19/19 ham dosya; SHA-256 kayıtla eşleşiyor, 06)", "evet", "YÜKSEK: data/interim/simargl2022_sample_u0.05_seed20261018/*.parquet ve results/data_audit/file_stats_seed20261018.json üzerine yazar; ham dosya yoksa internetten indirir", "hayır (yalnızca --help, 05)", "--help çıkış 0. Örnekleme RNG'si ayrıca yeniden üretildi: 19/19 dosyada seçim ve U değerleri birebir (08)", "partially_verified", "Komut çalıştırılmadı; tam dosya istatistikleri yeniden hesaplanmadı. Çıktı dizini parametresi yok"),
("G02", "3 tekilleştirme", "python -m xai_ids_audit.e3_row_index", "evet (ham dosyalar)", "evet", "YÜKSEK: data/interim/dedup_v1/*.dup.npy ve results/data_audit/e3_duplicates.json üzerine yazar; data/interim/row_index_v1 oluşturur (~375 MB). Çıktı dizini seçeneği yok", "hayır", "Mevcut çıktıların iç tutarlılığı doğrulandı: maske uzunluğu ve kopya sayısı 19/19; toplam 30.147.687 / 5.789.190 (07)", "partially_verified", "Karmalar ham veriden yeniden hesaplanmadı; tam veri tekilleştirmesi bu aşamada yasak"),
("G03", "3 tekilleştirilmiş örneklem + tanılar", "python -m xai_ids_audit.e3_diagnostics", "HAYIR: data/interim/row_index_v1 yok (E3 sonrası silindi)", "evet", "YÜKSEK: …_dedup_v1/*.parquet ve results/data_audit/e3_diagnostics.json üzerine yazar", "hayır", "Mevcut tekilleştirilmiş örneklem = %5 örneklem − işaretli satırlar: 19/19 dosyada aynı ROW_IDX dizisi; %1: 301.472 → 243.743 (07)", "blocked", "Önce G02 gerekir; güvenli ayrı çıktı dizini için kod değişikliği gerekir"),
("G04", "4 model eğitimi (E0)", "python -m xai_ids_audit.e0_pipeline", "evet (E0 örneklemi, 06)", "evet (TensorFlow 2.20 dahil)", "Orta: results/E0/runs.jsonl'e ekleme", "hayır (yalnızca --help)", "--help çıkış 0 (05)", "documented_not_executed", "Model eğitimi bu aşamada yasak"),
("G05", "7 rapor/tablo", "python -m xai_ids_audit.e0_summarize", "evet", "evet", "YÜKSEK: results/E0/summary_long.csv, summary_table.md üzerine yazar", "hayır", "—", "documented_not_executed", "Mevcut sonuç dosyalarının üzerine yazacağı için çalıştırılmadı"),
("G06", "4 model eğitimi (E1, P1)", "python -m xai_ids_audit.e1_pipeline --config ../configs/e1.json --models RF LGBM DUMMY", "evet", "evet", "Düşük–orta: append-only; mevcut config dışı koşuda durur", "hayır (yalnızca --help)", "--help çıkış 0 (05). Model eğitmeden veri yükleme ve bölme: 243.743 satır, sınıflar aynı, 5/5 tohumda row_ids_test_sha kayıtla aynı (10). Config karması kayıtla aynı (09)", "partially_verified", "Model eğitimi ve metrikler yeniden üretilmedi"),
("G07", "7 rapor/tablo", "python -m xai_ids_audit.e1_summarize", "evet", "evet", "YÜKSEK: results/E1/per_seed.csv, summary.csv, paired_diffs.csv, integrity.json, summary_tables.md", "hayır", "—", "documented_not_executed", "Üzerine yazma riski"),
("G08", "4 model eğitimi (E5, P2)", "python -m xai_ids_audit.e5_pipeline --config ../configs/e5.json", "evet", "evet", "Düşük–orta: append-only", "hayır (yalnızca --help)", "--help çıkış 0 (05). Katlamalar eğitim yapılmadan yeniden kuruldu: 6/6 test_rows_sha kayıtla aynı (11). Config karması aynı (09)", "partially_verified", "Model eğitimi yapılmadı"),
("G09", "7 rapor/tablo", "python -m xai_ids_audit.e5_summarize", "evet", "evet", "YÜKSEK: results/E5/*.csv ve summary_tables.md", "hayır", "—", "documented_not_executed", "Üzerine yazma riski"),
("G10", "4 model eğitimi (E8, P1)", "python -m xai_ids_audit.e1_pipeline --config ../configs/e8.json --models RF LGBM --out ../results/E8/random/runs.jsonl", "evet", "evet", "Düşük–orta: append-only", "hayır", "Config karması kayıtla aynı (09)", "documented_not_executed", "Model eğitimi yapılmadı"),
("G11", "4 model eğitimi (E8, P2)", "python -m xai_ids_audit.e5_pipeline --config ../configs/e8.json --models RF LGBM --out ../results/E8/fold/runs.jsonl", "evet", "evet", "Düşük–orta: append-only", "hayır", "Config karması kayıtla aynı (09)", "documented_not_executed", "Model eğitimi yapılmadı"),
("G12", "7 rapor/tablo", "python -m xai_ids_audit.e7_summarize", "evet", "evet", "YÜKSEK: results/E7/*", "hayır", "—", "documented_not_executed", "Üzerine yazma riski"),
("G13", "7 rapor/tablo", "python -m xai_ids_audit.e8_summarize", "evet", "evet", "YÜKSEK: results/E8/per_run_*.csv, pairing_check.json …", "hayır", "—", "documented_not_executed", "Üzerine yazma riski"),
("G14", "6 SHAP (modelleri yeniden fit eder)", "python -m xai_ids_audit.shap_e3e6", "evet", "evet", "Orta: results/E6/shap_runs.jsonl'e ekleme, yeni npz", "hayır (yalnızca --help)", "--help çıkış 0 (05)", "documented_not_executed", "Model eğitimi ve SHAP yasak"),
("G15", "7 rapor/tablo", "python -m xai_ids_audit.shap_e3e6_summarize", "evet", "evet", "YÜKSEK: results/E6/stability.csv, rank_similarity.csv, summary_tables.md", "hayır", "—", "documented_not_executed", "Üzerine yazma riski"),
("G16", "6 SHAP (E9)", "python -m xai_ids_audit.shap_e9", "evet", "evet", "Orta: results/E9'a ekleme", "hayır (yalnızca --help)", "--help çıkış 0 (05)", "documented_not_executed", "E9 başarısız koşunun tamamlanması kapsam dışı"),
("G17", "6 SHAP (E9 kurtarma)", "python -m xai_ids_audit.shap_e9 --only fold:RF:2 fold:LGBM:2", "evet", "evet", "Orta", "hayır", "—", "documented_not_executed", "Kapsam dışı"),
("G18", "7 rapor/tablo", "python -m xai_ids_audit.e9_summarize", "evet", "evet", "YÜKSEK: results/E9/*.csv, summary_tables.md, şekil", "hayır", "—", "documented_not_executed", "Üzerine yazma riski"),
("G19", "4/5 model yeniden fit + hata analizi", "python -m xai_ids_audit.error_analysis", "evet", "evet", "YÜKSEK: results/error_analysis/*", "hayır", "—", "documented_not_executed", "Model eğitimi içerir"),
("G20", "4/5 model yeniden fit + hata analizi", "python -m xai_ids_audit.error_analysis_lgbm", "evet", "evet", "YÜKSEK: results/error_analysis/lgbm_followup.json", "hayır", "—", "documented_not_executed", "Model eğitimi içerir"),
("G21", "7 SHAP özetleri", "python results/E18/build_shap_summaries.py", "evet", "evet", "YÜKSEK: results/E18/shap_*.csv üzerine yazar (E18 dosyaları korunmalı)", "hayır (E18'de çalıştırılmıştı)", "—", "documented_not_executed", "E18 dosyalarını değiştireceği için çalıştırılmadı"),
("G22", "7 sayısal kontrol", "python results/E15/numeric_check_E15.py", "evet", "evet", "YÜKSEK: results/E15/numeric_claim_check_E15.csv üzerine yazar", "hayır (E15'te çalıştırılmıştı)", "—", "documented_not_executed", "E15 dosyasını değiştireceği için çalıştırılmadı"),
("G23", "5 sentetik test", "python tests/test_protocol_leakage.py", "evet (sentetik veri)", "evet", "Yok (dosya yazmaz)", "EVET (-B, bayt kodu yazılmadan)", "3/3 ok (04); ayrıca pytest 7/7 geçti (03)", "verified", "Yalnızca sentetik veride protokol değişmezlerini sınar; deneyi yeniden üretmez"),
("G24", "1/2 bütünlük", "sha256sum -c results/E1x/pre_hashes.sha256", "evet", "evet", "Yok", "EVET", "E11–E21 listeleri OK (integrity_check.md)", "verified", "Yalnızca dosyaların değişmediğini gösterir"),
("G25", "—", "python -m xai_ids_audit.<modül> (genel kalıp)", "—", "—", "—", "—", "—", "not_applicable", "Somut komut değil"),
("G26", "—", "check_invariants (boru hattı içi assert)", "—", "—", "—", "dolaylı", "Sentetik testlerle sınandı (03, 04)", "not_applicable", "Ayrı komut değil"),
("V01", "2 ortam", "Python/OS/paket sürümleri (importlib.metadata; kurulum yok)", "—", "evet", "Yok", "EVET", "Python 3.12.7; 11/11 sabitlenmiş paket requirements.txt ile aynı; pytest 9.0.3, PyMuPDF 1.26.0 (sabitlenmemiş) (environment_probe.txt)", "verified", "—"),
("V02", "1 salt okuma", "Bellekte compile() ile sözdizimi (src + tests; .pyc yazılmadan)", "evet", "evet", "Yok", "EVET", "28/28 dosya hatasız (01)", "verified", "Sözdizimi deneyin yeniden üretildiği anlamına gelmez"),
("V03", "2 ortam", "25 modülün içe aktarılması (-B)", "evet", "evet", "Yok (içe aktarma sırasında yan etki yok; kodda kontrol edildi)", "EVET", "25/25 başarılı (02)", "verified", "—"),
("V04", "1 salt okuma", "Konfigürasyon karmalarının kod formülüyle yeniden hesaplanması", "evet", "evet", "Yok", "EVET", "6/6 koşu dosyasındaki config_hash ile aynı (09)", "verified", "—"),
("V05", "1 salt okuma", "Konfigürasyonlardaki veri dizinlerinin varlığı", "evet", "evet", "Yok", "EVET", "e0/e1/e5/e7/e8 dizinleri mevcut; row_index_v1 yok (06)", "verified", "—"),
]
cols = ["step_id", "stage", "command_or_procedure", "inputs_available", "dependencies_available", "overwrite_risk",
        "executed", "execution_result", "reproduction_status", "limitations"]
with open("results/E21/reproducibility_status.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL)
    w.writerow(cols); w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r[8] for r in rows))
