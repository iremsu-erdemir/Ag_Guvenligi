# E18 — Danışman ve Kurum Kararına Bağlı Konular

Tarih: 18 Ekim 2026 · Eşleştirme kaynağı: `reports/E17_remaining_blockers.md` (A, B, C grupları) ve `reports/E16_decision_register.md`.

**Bu belgedeki hiçbir öneri karar değildir.** "Nihai karar" sütunlarının tamamı boştur.

| Konu | E17 kimliği (E16) | Öneri (E17/E18) | E18'de eklenen bilgi | Nihai karar |
|---|---|---|---|---|
| Yazar adları ve sırası | A1 | Yazarlardan bilgi | — | ______ |
| Kurum ve sorumlu yazar | A2, A3 | Yazarlardan bilgi | — | ______ |
| Katkılar, fon, çıkar çatışması | A4, A5/A6 | Yazarlardan bilgi. Yapay zekâ destekli analiz ve yazımın beyanı dergiye göre | — | ______ |
| Etik değerlendirme ve kurum görüşü | B1 (P5) | Kurumun yazılı görüşü | Yerel dosyalarda gerçek ağ IP adresleri doğrulandı (§5–6 envanter) | ______ |
| Ham ve satır düzeyinde veri paylaşımı | B2 (P3) | Paylaşılmasın | Satır düzeyinde parquet örneklemlerinin IP sütunları içerdiği şemadan doğrulandı | ______ |
| Örneklem kimlikleri ve SHAP çıktıları | B2 (P3, P4) | Örneklem kimlikleri ve satır indeksli `.npz`: ayrı onay. Toplulaştırılmış SHAP özetleri (`results/E18/shap_*.csv`): HOLD FOR REVIEW, incelemeden sonra paylaşılabilir aday | E18 özetleri satır kimliği içermiyor (betikte doğrulandı) | ______ |
| Kod lisansı | C2 (N4) | Kurum fikrî mülkiyet kuralına göre seçim; seçilene kadar açık lisans yok | Kod taramasında kişisel veri bulunmadı; `requirements.txt` yorumunda kullanıcı yolu var | ______ |
| XAI_NIDS kodu | C7 (N1) | Kopyalanmasın; commit karması ve bağlantı | — | ______ |
| Depo ve arşiv DOI'si | C3, C4 (P1, P2) | Seçim yazarda. Depo, envanterdeki POTENTIALLY SHAREABLE gruplarıyla sınırlı tutulsun | Envanter hazır (`E18_repository_inventory.md`) | ______ |
| Hedef dergi veya konferans | C1 (A8) | Ölçütlere göre seçim (`E17_journal_selection_requirements.md`) | Dönüşüm planı hazır (`E18_manuscript_conversion_plan.md`) | ______ |
| Veri yayıncısına iletişim | B5 (S3) | Göndermek yararlı; taslak `E16_publisher_inquiry_draft.md` (**gönderilmedi**) | — | ______ |
| XAI-IDS yazarlarına iletişim | B4 (A11) | Gönderimden önce tarafsız bildirim düşünülebilir; taslak yok | — | ______ |
| Yöntemsel yeterlilik | B3 (A13) | Sınırlılık olarak raporlama; dergiye göre yeniden değerlendirme | **Yeni:** LGBM M4 SHAP yoğunlaşması 3 tohumun 2'sinde geçerli (`E18_remaining_issues.md` §1). Metin düzeltmesi gerekiyor; yeni deney gerekmiyor | ______ |
| nProbe erişim tarihi | C5 (F1) | E14 kontrol tarihi (18.10.2026; nProbe 10.0) yazar onayıyla | — | ______ |
