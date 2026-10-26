# E22 — Kalan Sorunlar

Tarih: 19 Ekim 2026.

## 1. Teknik
| # | Konu | Durum | Karar veren |
|---|---|---|---|
| T1 | Sandbox yamalarının `src/` altına yeni sürüm olarak aktarılması | Yazar incelemesi bekliyor | Yazar |
| T2 | `requirements_E22.txt`'nin özgün `requirements.txt` yerine kullanılması | Öneri | Yazar |
| T3 | Çıktı dizini seçeneği eklenmeyenler: `e0_pipeline`, `shap_e3e6`, `shap_e9`, `error_analysis*`, E15/E18 yardımcı betikleri | Önerildi; değiştirilmedi | Yazar |
| T4 | Sandbox `e3_*` ve `ingest` betiklerinin başarılı çalıştırması (gerçek veriyle, yeni dizinlere) | Sınanmadı | Ayrı onay (tam veri hesabı) |
| T5 | Hiçbir model deneyi yeniden üretilmedi | `reports/E22_reproduction_safety_plan.md` | Ayrı onay (model eğitimi) |
| T6 | Windows dışı ortamda test yok | Açık | — |
| T7 | `.npy`, ham veri, `external/` ve kök dosyalar E11–E20 parmak izi listelerinde yok | E21 ve E22'de ayrı listeyle aşama içinde doğrulandı; önceki aşamalar için doğrulanamaz | — |

## 2. Bilimsel (E20/E21'den; değişmedi)
- Tohum bazında sıra benzerlikleri.
- LightGBM M4 tohum 1 farkının nedeni (yeniden eğitim).
- E9'daki başarısız koşu.
- SHAP arka plan ve örneklem duyarlılığı.

Hepsi ayrı onaya bağlı.

## 3. Kurumsal ve yayın kararları (hiçbiri kapatılmadı)
- yazarlık ve katkı sırası;
- fon ve çıkar çatışması;
- etik kurul / kurum görüşü;
- veri paylaşım kapsamı (`sharing_inventory.csv` B ve C grupları);
- satır kimlikleri ve SHAP dosyalarının paylaşımı;
- **kod lisansı** (A grubunun paylaşımı buna bağlı);
- depo ve arşiv DOI'si;
- hedef dergi;
- veri yayıncısına ve XAI-IDS yazarlarına iletişim (taslak gönderilmedi);
- yöntem yeterliliği;
- nProbe erişim tarihi.

## 4. Dış erişim (değişmedi)
- Komisarek 2022 tam metni.
- TON 2026'nın yayımlanmış sürümü.
- Sistematik tarama.

## 5. Dosya adı notu
E22 talimatındaki `reports/E21_*.md` yolları mevcut değil. E21 raporları `reports/E21/E21_*.md` konumunda; okunan dosyalar bunlar.
