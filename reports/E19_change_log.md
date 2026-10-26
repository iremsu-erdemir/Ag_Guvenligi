# E19 — Değişiklik Günlüğü

Tarih: 18 Ekim 2026.

**Dosyalar:**
- Yeni taslak: `reports/E19_manuscript_revision.md`.
- Temel alınan taslak: `reports/E15_manuscript_revision.md` (değiştirilmedi; karması başta ve sonda aynı).

**Yöntem:**
- 4 tam metin eşleşmeli değişiklik. Her eski ifadenin E15'te tam olarak bir kez bulunması zorunlu tutuldu. Taslağı üreten betik var olan bir E19 dosyasının üzerine yazmayı reddeder; betik oturumun geçici klasöründe.
- E15 ile farkı: 4 satır değişti (diff'te 8 satır: 4 eski, 4 yeni).
- Yeni deney, model eğitimi, yeni SHAP hesaplaması veya veri toplama yapılmadı.

| # | Bölüm | Önceki ifade (özet) | Yeni ifade (özet) | Gerekçe | Kaynak | Kanıt düzeyi |
|---|---|---|---|---|---|---|
| 1 | Başlık notu | E15 revizyon notu | E19 notu: yalnızca bir SHAP ifadesinin tohum kapsamı ve ona bağlı iki cümle değişti; deney yok; mevcut sayısal sonuç değişmedi | İzlenebilirlik | — | — |
| 2 | §8 LightGBM maddesi | M4 açıklaması iki özellikte toplanmış (0,807 / 0,184; diğerleri <0,005); tohum kapsamı yok | M4 açıklaması tohuma bağlı. Tohum 0 ve 2'de yoğunlaşma (iki tohumun ortalama öneminden 0,807 / 0,184; diğerleri <0,005). Tohum 1'de yoğunlaşma yok (süre 0,043; L4_DST_PORT 0,196, TCP_WIN_SCALE_IN 0,138, TCP_WIN_MSS_IN 0,129). Toplam büyüklük yaklaşık iki büyüklük mertebesi küçük (5,6 ve 1.195/521). Üç tohum havuzlaması 0,805 / 0,183. Başarım üç tohumda aynı (macro-F1 0,625–0,626; PortScan recall ≤0,001). Yoğunlaşma tüm tohumlara genellenemez | E18'de bulunan kapsam sorunu; E19'da tüm sayılar doğrulandı | `results/E19/shap_seed_scope_check.csv`; `results/E18/shap_feature_importance_per_run.csv`; `results/E9/summary_tables.md` l.90, l.93; `results/E8/per_run_fold.csv` | Proje deneysel sonucu (kayıtlı E6 SHAP matrisleri ve E8 metrikleri). Yeni hesap yalnızca toplama ve normalizasyon |
| 3 | §8 Interpretation | "The co-occurrence of concentrated attributions with poor transfer is an association…" | "Where concentrated attributions co-occurred with poor transfer, this is an association…; for LightGBM in fold 19 March, seed 1 transferred equally poorly without this concentration." | Tohum 1, yoğunlaşma olmadan aynı zayıf aktarımı gösteriyor. Eski ifade yoğunlaşmanın zayıf aktarıma eşlik ettiği izlenimini veriyordu | Aynı | Aynı |
| 4 | §10 Internal validity, SHAP | Başarısız koşu ve örneklem notları | Ek: "attribution shares of the LightGBM M4 model in fold 19 March differed strongly between seeds (Section 8)" | Sınırlılığın görünür olması | Aynı | — |

**Önerilen Türkçe cümleden sapma:**
- Kullanıcının önerdiği cümlenin özü korundu: tohum 0 ve 2'de yoğunlaşma, tohum 1'de 0,043, genellenemez.
- Taslak İngilizce olduğu için İngilizce yazıldı.
- Doğrulanmış üç bilgi eklendi:
  - payların hesaplama formülü (iki tohumun ortalama öneminden);
  - büyüklük farkı ve üç tohum havuzlamasının sonucu (aksi hâlde havuzlanmış 0,805 değeri, yoğunlaşmanın üç tohumda da sürdüğü izlenimini verebilirdi);
  - başarımın tohumlar arasında aynı olduğu.
- "Bu farklılık … ortaya koymaktadır" yerine daha dar ifade kullanıldı: "cannot be generalised to all seeds".

**Korunanlar:**
- Özet ve Türkçe özet: sıra kararlılığı iddiası geçerli.
- Tüm tablolar, diğer SHAP iddiaları ve sayısal sonuçlar.
- E0 ve E1–E9 protokol ayrımı, D1/D3/D4 metinleri, tüm yer tutucular.

**Sayısal kontrol** (`results/E19/numeric_check_E19.py`): 151 iddiadan 146'sı doğrulandı.
- **S16 (0,807 / 0,184):** "taslakta bulunamadı" çıktı, çünkü eski cümle parçası değişti. Değerler `shap_seed_scope_check.csv` ve E9 tablosuyla ayrıca doğrulandı.
- **Kalan 4 kayıt:** E13'te kaldırılmış eski ifadelere ait (E13–E15 ile aynı durum).
