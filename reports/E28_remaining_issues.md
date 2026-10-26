# E28 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

| # | Konu | Durum |
|---|---|---|
| R1 | Eşli M4 referansı (LGBM/M4/03-19/s0) | Yeniden üretilmedi. Tek hücrelik etki karşılaştırması (0.6252 → 0.9938) yalnızca bir kayıt ile bir yeniden üretimin karşılaştırmasıdır. İstenirse ayrı bir onaylı aşama gerekir |
| R2 | E8'in diğer 119 hücresi ve rastgele bölme sonuçları | Yeniden üretilmedi; yalnızca kayıtlarla tutarlı |
| R3 | Kaynak port etkisinin ortalama büyüklüğü (0,498 → 0,908) | Bu aşamada sınanmadı; kayıtlara dayanıyor |
| R4 | LightGBM belirlenimi | Bu ortamda iki hücrede (E25, E28) birebir. Başka iş parçacığı sayısı veya donanımda sınanmadı |
| R5 | Seçim mekanizması sandbox'ta | Özgün `src/` dosyasına aktarılmadı (yazar kararı) |
| R6 | Prova modu `--out` korumalarını atlıyor | Tasarım gereği; yazım yapılmadığı için risk yok. Belgelendi |
| R7 | `guard.jsonl` / `run_stdout.txt` kullanıcı yolu içeriyor | Paylaşılmamalı |
| R8 | Kaynak koruyucu küçük yazımları durduramıyor | Sınır. Sonrasında karma kontrolüyle denetlendi; değişiklik yok |
| R9 | Kaynak kodun E8 anındaki karması | Bilinmiyor (sürüm kontrolü yok) |

**Sonraki aşama (E29: tohum bazında SHAP sıra benzerliği, yalnızca mevcut kayıtlardan)** henüz başlatılmadı. Protokol gereği E28 raporlandıktan sonra durduruldu.

**Diğer konular (değişmedi):**
- E9 başarısız koşu;
- LightGBM M4 tohum 1 farkı;
- Komisarek/TON tam metinleri;
- metin düzeltmeleri (E30).

**Kurumsal kararların hiçbiri verilmedi:** yazarlık, fon ve çıkar çatışması, etik, veri paylaşımı, lisans, depo ve DOI, dergi, dış iletişim, yöntem yeterliliği.
