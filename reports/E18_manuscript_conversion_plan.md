# E18 — Makale Dönüşüm Planı (Markdown → Word/LaTeX)

Tarih: 18 Ekim 2026 · Kaynak: `reports/E15_manuscript_revision.md` (değiştirilmedi). **Bu aşamada dönüşüm yapılmadı.** Hedef dergi seçilmediği için tek bir derginin biçimi varsayılmadı.

## 1. Başlık, özet, anahtar kelimeler
| Öğe | Mevcut durum | Dönüşümde yapılacak | Dergi sonrası |
|---|---|---|---|
| Başlık | Çalışma başlığı; "nihai değil" işaretli | Başlık alanına taşınır; işaret kaldırılmaz, yorum olarak tutulur | Seçilen başlık ve karakter sınırı |
| Yazar bloğu | Yer tutucular | Şablondaki yazar ve kurum alanlarına yer tutucu olarak | A1–A3 kararları |
| Özet | Madde işaretli; (A) ve (B)/(C) blokları | Düzyazıya çevrilmeli (tek paragraf veya yapılandırılmış özet) | Sözcük sınırı (çoğu dergide 150–300; **doğrulanmalı**) |
| Türkçe özet | Var | Dergi istemiyorsa ek materyale veya ayrı dosyaya | Dergiye bağlı |
| Anahtar kelimeler | 8 adet | Aynen | Sayı sınırı; kontrollü sözlük (ör. ACM CCS / IEEE terimleri) |

## 2. Bölüm hiyerarşisi
Mevcut sıra: 1 Giriş · 2 İlgili çalışmalar · 3 RQ ve katkılar · 4 Veri · 5 Deney tasarımı (5.1 E0, 5.2 E1–E9) · 6 Sonuçlar (6.1–6.4) · 7 Hata analizi · 8 SHAP · 9 Tartışma · 10 Geçerlilik tehditleri · 11 Sonuç · Declarations · Kaynakça · Türkçe özet.

- **Başlık stilleri:** Markdown `#`, `##`, `###` → Word Başlık 1–3 veya LaTeX `\section`, `\subsection`.
- **Madde işaretleri:** Taslakta çok yoğun. Düzyazıya dönüşüm öncesi bölüm başına hedef uzunluk belirlenmeli. "Yöntem" ve "Sonuçlar" bölümlerinde kısa listeler kalabilir.
- **Bölüm 7 ve 8:** Sayfa sınırı varsa ek materyale taşınma adayı (karar yazarda).

## 3. Atıf ve kaynakça
- **Mevcut biçim:** APA benzeri yazar-tarih, 28 giriş. Künyeler E14'te doğrulandı (`results/E14/bibliographic_verification.csv`).
- **Dönüşüm:** Önce bir BibTeX/CSL kaynak dosyası oluşturulmalı. Alanlar E14 tablosundan alınır ve elle kontrol edilir. Ardından dergi stiline göre (sayısal [1] veya yazar-tarih) otomatik biçimleme yapılır.
- **Dikkat edilecekler:**
  - arXiv sürüm notları: TON 2026, Cantone, Goldschmidt, Sarhan.
  - D'hooge 2022a için kabul edilmiş sürüm notu.
  - Komisarek "abstract consulted" notu ve makale numarası belirsizliği.
  - nProbe erişim tarihi (yer tutucu).
  - Ke 2017 adı ("NIPS 2017" ve "NeurIPS 2017").
  - Sarhan 2021 yılı.
- **Doğrudan alıntılar:** "p. 23" sayfa bilgisinin stil gereği korunması.

## 4. Tablolar ve şekiller
| Öğe | Durum | Dönüşüm |
|---|---|---|
| Tablo 1 (özellik koşulları) | Markdown tablo | Basit tablo |
| Tablo 2 (rastgele bölme, macro-F1 ± %95 GA) | Markdown | Ondalık hizalama; GA biçimi tutarlı |
| Tablo 3 (dosya/dönem dışı, katlama başına) | Markdown; † dipnotu | Dipnot tablo altına; "Mean of 4" sütun başlığı korunur |
| Tablo 4 (port koşulları) | Markdown; başlıkta "mean of 4 eligible folds" | Aynı; sütun başlıkları kısaltılabilir, açıklama tablo notuna |
| Şekil | Taslakta şekil yok. Aday: `results/E9/fig_feature_share_fold0319_M4_vs_M5SRC.png` | Kullanılacaksa vektör biçimde yeniden üretim; renk erişilebilirliği kontrolü. Şekil, tohum 0 ve 2 dayanağını belirtmeli (`reports/E18_shap_summary_plan.md` §5) |

## 5. Tablo ve şekil numaralarının çapraz kontrolü
- Metindeki "Table 1–4" göndermeleri ile tablo başlıkları eşleştirilmeli: E15'te Tablo 1–4 sırayla tanımlı.
- "Section x.y" göndermeleri yeniden numaralandırma sonrası kontrol edilmeli: Section 4.3, 5.1, 5.2, 6.1–6.4, 7.
- LaTeX'te `\label`/`\ref`, Word'de çapraz başvuru alanları kullanılmalı.

## 6. Matematiksel gösterim ve metrik tanımları
Formül olarak yazılacaklar:
- XAI-IDS birleştirilmiş metrikleri (Prec = Rec = F1 = mikro doğruluk; "Acc" = 1 − 2(1 − acc)/3).
- macro-F1 (P2'de mevcut sınıflar üzerinden).
- Normal yanlış alarm oranı = 1 − recall(Normal).
- SHAP payı ve grup payı.
- Kendall τ_b.

Semboller tek tabloda tanımlanabilir. Örnekleme tanımı da formülle verilmeli: U ~ PCG64(SeedSequence([20261018, i])), U < 0,01.

## 7. Ek materyal
**Adaylar:**
- Tam sonuç tabloları: E1, E5, E7, E8 koşu başına.
- SHAP özetleri: `results/E18/shap_*.csv`, kurum incelemesi sonrası.
- Yeniden üretim kılavuzu: `reports/E18_reproduction_guide.md`.
- Kod denetimi ayrıntıları.
- Türkçe özet.

**Hariç:** Ham veri, satır düzeyinde dosyalar, IP içeren tanılar (`reports/E18_repository_inventory.md`).

## 8. Veri/kod kullanılabilirliği beyanı
- E15'te yer tutucu var. İhtiyatlı taslak metin `reports/E16_data_sharing_ethics_options.md` §4'te.
- Kesin metin B2 (paylaşım kapsamı), C2 (lisans), C3–C4 (depo, DOI) kararlarından sonra yazılır.

## 9. Etik ve çıkar çatışması beyanları
Yer tutucular korunur. Etik metni kurum görüşüne (B1) dayanır; çıkar çatışması ve fon metni yazarlardan gelir.

## 10. Dergiye özgü biçim (seçim sonrası)
1. Yazar kılavuzunun indirilmesi ve tarihinin kaydedilmesi.
2. Şablon (Word veya LaTeX sınıfı).
3. Sayfa ve sözcük sınırı; özet biçimi.
4. Kaynakça stili.
5. Beyan başlıkları ve sırası; üretken yapay zekâ beyanı.
6. Şekil çözünürlüğü ve biçimi.
7. Ek materyal kuralları.
8. Ön baskı politikası.

## 11. Dönüşümden önce çözülmesi önerilen metin sorunu
`reports/E18_remaining_issues.md` §1'deki LightGBM M4 tohum dayanağı (E15 §8). Bu düzeltme dönüşümden önce yeni bir taslak sürümünde yapılmalı.
