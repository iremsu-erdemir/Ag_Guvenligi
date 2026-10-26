# E23 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

## 1. Deney tekrarıyla ilgili
| # | Konu | Durum | Gereken |
|---|---|---|---|
| R1 | C1 (E1, RF, ALL26, tohum 0) çalıştırılmadı | Protokol hazır | **Kullanıcı onayı** (model eğitimi) |
| R2 | C4 (E5 tek hücre) için `e5_pipeline` hücre seçimi sunmuyor | Uygun değil | Kod değişikliği (yeni sürüm) veya tam E5 çalıştırması (≈35 dk fit süresi; tahmin) |
| R3 | C2 (LightGBM) çok iş parçacıklı birikimde kayan nokta farkı riski | İkinci adım | C1 sonrası ayrı onay |
| R4 | Tek koşulun eşleşmesi diğer koşulları doğrulamaz | Sınır | Kademeli plan: C1 → C2 → C5 → P2 |
| R5 | SHAP, hata analizi ve E0 tekrarları | Kapsam dışı | Ayrı onay |

## 2. Teknik (E22'den; değişmedi)
- Sandbox yamalarının özgün kaynaklara aktarılması.
- `requirements_E22.txt` kullanımı.
- `e0_pipeline`, `shap_*`, `error_analysis*` için çıktı dizini seçenekleri.
- Windows dışı test.

## 3. Bilimsel (değişmedi)
- Tohum bazında sıra benzerlikleri.
- LightGBM M4 tohum 1 farkının nedeni.
- E9'daki başarısız koşu.
- SHAP duyarlılık analizleri.

## 4. Kurumsal ve yayın kararları (hiçbiri kapatılmadı)
- yazarlık ve katkı sırası;
- fon ve çıkar çatışması;
- etik görüşü;
- veri paylaşım kapsamı;
- satır kimlikleri ve SHAP dosyaları;
- kod lisansı;
- depo ve arşiv DOI'si;
- hedef dergi;
- dış iletişimler (taslak gönderilmedi);
- yöntem yeterliliği;
- nProbe erişim tarihi.

## 5. Dış erişim (değişmedi)
- Komisarek 2022 tam metni.
- TON 2026'nın yayımlanmış sürümü.
- Sistematik tarama.
