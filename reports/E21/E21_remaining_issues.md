# E21 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

## 1. Yeniden üretilebilirlik
| # | Sorun | Önerilen işlem | Onay |
|---|---|---|---|
| R1 | Hiçbir deney (eğitim, metrik, SHAP, tablo) yeniden üretilmedi | Ayrı bir aşamada, ayrı bir çalışma kopyasında veya yeni `--out` yollarıyla en az bir E1 hücresinin yeniden eğitilip kayıtlı metriklerle karşılaştırılması (ör. RF ALL26, tohum 0) | **Model eğitimi; ayrı onay** |
| R2 | Tekilleştirme hesaplaması ham veriden yeniden yapılmadı; `row_index_v1` yok | `E21_deduplication_review.md` §5: ayrı çıktı dizinleri, maske karşılaştırması | Tam veri hesaplaması; ayrı onay |
| R3 | `e3_row_index`, `e3_diagnostics`, `ingest_simargl2022` ve özetleyiciler sabit yollara yazıyor | Çıktı dizini parametreleri (kod değişikliği; yeni sürüm) | Yazar |
| R4 | E18 kılavuzu üzerine yazma risklerini belirtmiyor | Kılavuzun yeni sürümünde uyarı ve güvenli çalıştırma sırası | Yazar |
| R5 | `hash_pandas_object` karmalarının pandas sürümleri arasında kararlılığı test edilmedi | Gerekirse sürüm sabit tutulmalı (pandas 2.2.3) | — |
| R6 | Ortam Windows'a özgü (`run_guarded.py`); sanal ortam veya kilit dosyası yok | `requirements.txt` yorumundaki kullanıcı yolu kaldırılmalı; `pytest` ve `PyMuPDF` sürümleri eklenmeli; isteğe bağlı ortam dosyası | Yazar |

## 2. Bilimsel (E20'den; değişmedi)
- Tohum bazında sıra benzerlikleri: mevcut sonuçlardan yeniden özetleme gerekiyor.
- LightGBM M4 tohum 1 farkının nedeni: yeniden eğitim gerekiyor.
- E9 başarısız koşu.
- SHAP arka plan ve örneklem duyarlılığı.

Hepsi ayrı onaya bağlı.

## 3. Açık kararlar (hiçbiri kapatılmadı)
Yazarlık ve katkı sırası; fon ve çıkar çatışması; etik görüşü; veri paylaşım kapsamı; satır kimlikleri ve SHAP dosyaları; kod lisansı; depo ve arşiv DOI'si; hedef dergi; veri yayıncısına ve XAI-IDS yazarlarına iletişim (taslak gönderilmedi); yöntem yeterliliği; nProbe erişim tarihi.

## 4. Dış erişim (değişmedi)
- Komisarek 2022 tam metni.
- TON 2026'nın yayımlanmış sürümü.
- Sistematik tarama.
