# E20 — Kalan Sorunlar

Tarih: 18 Ekim 2026.

## 1. SHAP ile ilgili açık konular
| # | Konu | Neden açık | Ne gerektirir | Karar veren |
|---|---|---|---|---|
| S-a | Tohum bazında P1–P2 ve RF–LGBM sıra benzerlikleri (tohum ortalaması yerine) | E20'de yeniden hesaplama yasaktı. Taslak artık ortalamanın baskın tohumlarını belirtiyor | Mevcut `.npz` sonuçlarından yeniden özetleme. Model eğitimi gerekmez, ama ayrı bir aşamada ve onayla yapılmalı | Yazar / danışman |
| S-b | LightGBM M4 tohum 1 modelinin neden farklı açıklama ve çok küçük SHAP büyüklükleri ürettiği | Model nesneleri saklanmadı | Yeniden fit (model eğitimi) → **yeni deney niteliğinde; ayrı onay** | Danışman |
| S-c | E9 fold LightGBM sonuçlarının yalnızca 2 tohuma dayanması (başarısız koşu) | Kurtarma protokolü gereği; tanı değerleri analiz dışı | Yeni SHAP koşusu ayrı onay gerektirir | Danışman |
| S-d | Açıklama örneklemi sınıf dengeli; arka plan 200 satır; tek katlama | Tasarım kararı; sınırlılık olarak raporlanıyor | Duyarlılık analizi yeni deneydir | Danışman |

## 2. Dosya adı tutarsızlığı
E20 talimatında istenen `results/E19/numeric_check_E19.csv` mevcut değil. E19'un oluşturduğu dosya `results/E19/numeric_claim_check_E19.csv`. Bu dosya kullanıldı. E19 dosyaları değiştirilmedi.

## 3. Yeniden üretilebilirlik (değişmedi)
- E18 kılavuzundaki komutlar çalıştırılarak doğrulanmadı.
- Tekilleştirme adımı (`e3_row_index`) yeniden çalıştırılmalı.
- Veri dağıtımı veya paylaşımı için taahhüt yok.

## 4. Açık kararlar (hiçbiri kapatılmadı)
- yazarlık ve katkı sırası;
- fon ve çıkar çatışması;
- etik kurul / kurum görüşü;
- veri paylaşım kapsamı;
- satır kimlikleri ve SHAP dosyalarının paylaşımı;
- kod lisansı;
- depo ve arşiv DOI'si;
- hedef dergi;
- veri yayıncısına ve XAI-IDS yazarlarına yazılması (taslak **gönderilmedi**);
- yöntem yeterliliği: S-a ile S-d bu değerlendirmeye girdi;
- nProbe erişim tarihi.

## 5. Dış erişim (değişmedi)
- Komisarek 2022 tam metni ve makale numarası.
- TON 2026'nın yayımlanmış sürümü.
- Sistematik tarama.
