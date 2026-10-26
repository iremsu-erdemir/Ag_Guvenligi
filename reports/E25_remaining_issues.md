# E25 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

## 1. Yeniden üretilebilirlik
| # | Konu | Durum |
|---|---|---|
| R1 | E1 / RF / ALL26 / 0 (E24) ve E1 / LGBM / ALL26 / 0 (E25) | Bu ortamda birebir yeniden üretildi |
| R2 | Diğer tohumlar (1–4), diğer özellik kümeleri ve kontroller (M3, M4, THREE, tek alanlar, süre, gürültü, DUMMY) | Yeniden üretilmedi |
| R3 | E5 dosya/dönem dışı (P2): `e5_pipeline` hücre seçimi sunmuyor | Açık; kod sürümü veya tam E5 çalıştırması (≈35 dk eğitim; tahmin) gerekir |
| R4 | E7/E8 port ablasyonları | Açık; E8 tek hücre `e1_pipeline` ile mümkün |
| R5 | SHAP (E6/E9), hata analizi, E0 | Açık; ayrı protokol |
| R6 | Model hiperparametreleri kayıtta değil, kodda | Sınır |
| R7 | Başka donanım, işletim sistemi, kütüphane sürümü veya iş parçacığı sayısı | Sınanmadı |
| R8 | Bellek: kullanılabilir RAM en düşük 0,40 GB (eşik 0,25 GB) | Daha büyük koşular için risk |
| R9 | Kaynak koruyucu küçük beklenmeyen yazımları durduramaz (hacim tabanlı) | Sınır; karma kontrolüyle tespit |
| R10 | `guard.jsonl` / `stdout.txt` kullanıcı yolu içeriyor | Paylaşılmamalı |

## 2. Teknik, bilimsel, kurumsal (değişmedi)
- **Teknik:** sandbox yamalarının aktarılması; `requirements_E22.txt`; kalan çıktı dizini seçenekleri; Windows dışı test.
- **Bilimsel:** tohum bazında sıra benzerlikleri; LightGBM M4 tohum 1 farkı; E9'daki başarısız koşu; SHAP duyarlılığı.
- **Kurumsal (hiçbiri kapatılmadı):** yazarlık, fon ve çıkar çatışması, etik görüşü, veri paylaşımı, satır kimlikleri ve SHAP dosyaları, kod lisansı, depo ve DOI, hedef dergi, dış iletişimler, yöntem yeterliliği, nProbe erişim tarihi.
- **Dış erişim:** Komisarek 2022, TON 2026'nın yayımlanmış sürümü, sistematik tarama.
