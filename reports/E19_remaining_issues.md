# E19 — Kalan Sorunlar

Tarih: 18 Ekim 2026.

## 1. E19'da ortaya çıkan kapsam notları (taslak değiştirilmedi)
| # | Konu | Durum | Önerilen sonraki adım | Karar veren |
|---|---|---|---|---|
| N1 | E6 sıra benzerlikleri (P1–P2 0,84–0,89; RF–LGBM 0,53–0,62) havuzlanmış log-odds önemleriyle hesaplandı. LGBM fold M4'te havuz tohum 0 ve 2 tarafından baskın (toplam büyüklük 1195 / 5,6 / 521) | Kapsam notu; sayısal hata değil | (a) §8'e bir cümleyle not; veya (b) tohum bazında sıra benzerliklerinin mevcut `.npz` sonuçlarından hesaplanıp aralıkların karşılaştırılması. Yeni deney değil, mevcut sonuçların yeniden özetlenmesi; ayrı aşamada yapılmalı | Yazar / danışman |
| N2 | E9 LightGBM fold sıra benzerlikleri (0,867→0,922; 0,824) tohum 0 ve 2'ye dayanıyor. Bu, "Failed run" paragrafında belirtiliyor; madde içinde değil | İsteğe bağlı iyileştirme | İlgili maddeye "(seeds 0 and 2)" eklenmesi | Yazar |
| N3 | Özet ve Türkçe özet yalnızca sıra kararlılığını söylüyor; pay düzeyindeki tohum farkından söz etmiyor | İddia geçerli; eksiklik yorum düzeyinde | Özete kısa bir kayıt eklenip eklenmeyeceği | Yazar |
| N4 | Tohum 1 modelinin neden çok daha küçük SHAP büyüklükleri ve farklı bir açıklama ürettiği belirlenmedi. Tohum-0 modelinde uç yaprak değerleri raporlanmıştı | Açık | Kayıtlı modeller saklanmadığı için yeniden fit gerekir (error_analysis betiklerindeki gibi). Bu, model eğitimi içerir; E19 kapsamı dışında, ayrı onay gerekir | Danışman |

## 2. Yeniden üretilebilirlik (değişmedi)
- E18 kılavuzundaki komutlar **çalıştırılarak doğrulanmadı**.
- `data/interim/row_index_v1` silindiği için tekilleştirme adımının (`e3_row_index`) yeniden çalıştırılması gerekir.
- Ham veri dağıtımı ve veri paylaşımı için **taahhüt yok**. Yeniden üretim kullanıcının Kaggle'dan veri indirmesine bağlı.
- Hash kontrolleri yalnızca dosyaların iki an arasında değişmediğini gösterir; bilimsel doğruluğu veya yeniden üretilebilirliği kanıtlamaz.

## 3. Açık kararlar (hiçbiri kapatılmadı)
| Konu | Kaynak | Durum |
|---|---|---|
| Yazarlık ve katkı sırası | E17 A1–A4 | Açık |
| Fon ve çıkar çatışması beyanları | E17 A5/A6 | Açık |
| Etik kurul / kurum görüşü | E17 B1 | Açık |
| Veri paylaşım kapsamı | E17 B2 | Açık |
| Satır kimlikleri ve SHAP dosyalarının paylaşımı | E17 B2; E18 envanteri | Açık. Satır indeksli `.npz` dosyaları HOLD FOR REVIEW. E19 kanıt dosyası (`shap_seed_scope_check.csv`) satır kimliği içermiyor, ama o da kendiliğinden paylaşılabilir sayılmaz |
| Kod lisansı | E17 C2 | Açık |
| Depo ve arşiv DOI'si | E17 C3–C4 | Açık |
| Hedef dergi | E17 C1 | Açık |
| Veri yayıncısına ve XAI-IDS yazarlarına yazılması | E17 B4–B5 | Açık; taslak e-posta **gönderilmedi** |
| Yöntem yeterliliği | E17 B3 | Açık. N1 ve N4 bu değerlendirmeye girdi olabilir |
| nProbe erişim tarihi | E17 C5 | Açık |

## 4. Dış erişim (değişmedi)
- Komisarek 2022 tam metni ve makale numarası.
- TON 2026'nın yayımlanmış sürümü.
- Sistematik literatür taraması.

## 5. Gizlilik (E18 envanterinden; değişmedi)
`results/E14/raw` ve `results/E16/raw` (kullanıcının genel IP adresi, üçüncü kişi e-postaları), IP içeren tanı dosyaları, günlükler, `external/XAI_NIDS` ve literatür PDF'leri paylaşılmamalı. E19 çıktılarına bunlardan hiçbir içerik aktarılmadı.
