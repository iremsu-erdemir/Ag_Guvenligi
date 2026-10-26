# E30 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

## 1. Bilimsel ve metinsel
| # | Konu | Durum | Gereken / karar veren |
|---|---|---|---|
| R1 | **E29 raporunda ifade tutarsızlığı:** §3 "istisna: tohum 1 içeren iki çift" diyor, ama "34 çiftin 31'inde" aralığı (TVD ≤ 0,107, oran ≤ 1,039) LGBM/fold/M4 koşulunun **üç** çiftini dışlıyor. Tohum 0–2 çiftinde büyüklük oranı 2,29, TVD 0,080 | E29 çıktıları kural gereği değiştirilmedi. E30 taslağı doğru ifadeyi kullanıyor: üç çift ayrı ayrı veriliyor, "the other 31 seed pairs" | E29 raporuna ek not düşülmesi: yazar kararı |
| R2 | RQ4 / özetteki "global shares did not anticipate the effect…" | E29 ile sınanmadı. Tek katlama, tek gözlem (E26: kısmi) | Ek katlamalarda SHAP: yeni deney, ayrı onay |
| R3 | LGBM M4 fold tohum 1'in farklı açıklaması | Nedeni bilinmiyor | Yeniden eğitim: ayrı onay |
| R4 | LGBM M5_SRC fold: iki tohum (başarısız koşu) | Değişmedi | Yeni SHAP: ayrı onay |
| R5 | Sıfır önemli dört özelliğin neden sıfır olduğu | **Araştırılmadı**; taslakta neden önerilmiyor | İstenirse veri sütunlarının sabitliği salt okunur denetlenebilir |
| R6 | "Largely similar" nitel bir ifade; kararlılık eşiği tanımlı değil | Aralıklar her yerde veriliyor | Yazar kararı |
| R7 | E24, E25, E27 ve E28 tek hücre yeniden üretimleri taslakta yok | E30 talimatı yalnızca E29'u kapsıyor | Yöntem veya tekrarlanabilirlik bölümüne eklenmesi: yazar kararı |
| R8 | E26 T5 önerisi ("tohum bazında sıra benzerliklerinin hesaplanmadığı yazılabilir") | Artık geçersiz: hesaplandı ve taslağa eklendi | — |
| R9 | Özetin uzunluğu | "Explanations" paragrafı uzadı; dergi sınırı bilinmiyor | Hedef dergi kararıyla birlikte |
| R10 | E20 sayısal kontrol betiği (`results/E20/numeric_check_E20.py`) E30'da çalıştırılmadı | Betik E20 yollarına ve klasörüne yazıyor. Yerine E30'a özel kontrol (28/28) ve diff denetimi yapıldı: SHAP dışı satırlar E20 ile aynı | — |

## 2. Kaynakça
- Yeni kaynak eklenmedi. Eksik kaynak tespit edilmedi.
- E20'den kalan açıklar sürüyor:
  - ntop `[ACCESS DATE]`;
  - Komisarek 2022 tam metni (yalnızca özet);
  - TON 2026'nın yayımlanmış sürümü (arXiv okundu);
  - D'hooge 2022a'nın yayıncı sürümü;
  - yazılım atıf biçimi.

## 3. Açık kurumsal kararlar (hiçbiri verilmedi)
- yazarlık, yazar sırası ve katkı beyanı (CRediT);
- fon ve çıkar çatışması beyanları;
- etik kurul veya kurum görüşü gereksinimi;
- veri paylaşım kapsamı (dosyalar IP adresi içeriyor; satır kimlikleri ve SHAP dosyaları dahil);
- kod lisansı;
- depo ve arşiv DOI'si;
- hedef dergi;
- üretken yapay zekâ kullanım beyanı;
- veri yayıncısına ve XAI-IDS yazarlarına yazılması (hiçbir şey gönderilmedi);
- yöntem yeterliliği (danışman);
- yazar doğrulaması gereken nokta: TON 2026 tablolarının yayımlanmış sürümde aynı olduğu.
