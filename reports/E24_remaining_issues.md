# E24 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

## 1. Yeniden üretilebilirlik
| # | Konu | Durum | Sonraki adım (ayrı onay) |
|---|---|---|---|
| R1 | Yalnızca E1 / RF / ALL26 / tohum 0 yeniden üretildi (45/45, Δ=0) | Tamamlandı | — |
| R2 | LightGBM (çok iş parçacığı nedeniyle kayan nokta riski) | Açık | Aynı hücre için LightGBM (E23 C2) |
| R3 | Diğer tohumlar, özellik kümeleri, kontrol koşulları | Açık | Kademeli genişletme |
| R4 | P2 dosya/dönem dışı (E5): `e5_pipeline` hücre seçimi sunmuyor | Açık | Kod sürümü veya tam E5 çalıştırması |
| R5 | E7/E8 port ablasyonları | Açık | E8 tek hücre (E23 C5) |
| R6 | SHAP (E6/E9), hata analizi, E0 | Açık | Ayrı onay ve protokol |
| R7 | Model hiperparametreleri çalıştırma kaydında yok, kodda tanımlı | Sınır | İleride kayda eklenmesi (yeni sürüm) |
| R8 | Başka işletim sistemi, donanım veya kütüphane sürümünde yeniden üretim | Sınanmadı | — |
| R9 | `guard.jsonl` ve `stdout.txt` kullanıcı yolu içeriyor | Paylaşılmamalı | Paylaşım öncesi maskelenmiş kopya |
| R10 | Tekilleştirmenin ham veriden yeniden hesaplanması | Sınanmadı (E21: çıktılar tutarlı) | Sandbox `e3_*` ile yeni dizinlerde (ayrı onay) |

## 2. Teknik (E22'den; değişmedi)
- Sandbox yamalarının özgün kaynaklara aktarılması.
- `requirements_E22.txt` kullanımı.
- Kalan betiklere çıktı dizini seçeneği.
- Windows dışı test.

## 3. Bilimsel (değişmedi)
- Tohum bazında sıra benzerlikleri.
- LightGBM M4 tohum 1 farkı.
- E9'daki başarısız koşu.
- SHAP duyarlılık analizleri.

## 4. Kurumsal ve yayın (hiçbiri kapatılmadı)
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
