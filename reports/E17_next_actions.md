# E17 — Sonraki Adımlar

Tarih: 18 Ekim 2026.

## 1. Kararlar gelince yapılacaklar
| Karar geldiğinde | Yapılacak iş |
|---|---|
| A1–A7 (yazar bilgileri) | Yeni taslak (ör. E18): başlık bloğu ve Declarations doldurulur. Yalnızca verilen bilgiler kullanılır |
| B1 (etik) | Etik beyanı, kurumun belgesine dayanılarak yazılır |
| B2 + C2–C4 (paylaşım, lisans, depo) | Depo içeriği hazırlanır; veri/kod beyanı kesinleştirilir. Yükleme yalnızca yazarın açık talimatıyla yapılır |
| B5 (yayıncıya soru) | Yazar e-postayı kendi hesabından gönderir. Yanıt gelirse §4.1 yeniden değerlendirilir |
| B4 (XAI-IDS yazarları) | Tarafsız bildirim taslağı hazırlanır (gönderim yazarda) |
| C1 (dergi) | Kılavuz doğrulanır; şablon, düzyazı, kaynakça stili ve dergiye özgü beyanlar |
| B3 (yöntem yetersiz bulunursa) | Ayrı bir deney aşaması planlanır: kaynak, bellek ve test verisi kuralları önceden belirlenir |

## 2. Kararlardan bağımsız, şimdi yapılabilecek teknik işler
Hiçbiri yayımlama, yükleme veya gönderim içermez.

1. **Depo içerik taslağı (yerel, yayımsız):** dahil ve hariç dosya listesi.
   - Hariç: `data/`, `external/XAI_NIDS`, satır indeksli dosyalar.
   - Kod içinde mutlak yol veya kişisel bilgi taraması.
2. **Örneklem kimliği dosyası tasarımı:** Sütunlar `SOURCE_FILE`, `ROW_IDX`, `SAMPLE_U` ve tekilleştirme bayrağı. Yalnızca tasarım; dosya B2 onayına kadar üretilmez veya paylaşılmaz.
3. **SHAP toplulaştırma:** Mevcut `.npz` dosyalarından satır indeksi içermeyen özellik bazında önem tabloları. Yeni hesaplama değil, mevcut sonuçların özeti; yeni deney sayılmaz.
4. **Yeniden üretim kılavuzu taslağı:** Kaggle'dan indirme, ZIP SHA-256 doğrulaması, ortam sürümleri, komut sırası.
5. **Kaynakça biçim seçenekleri:** Ke "NIPS 2017", Sarhan yılı, LNCS 13358, Komisarek makale numarası. Seçenekler hazırlanır, seçim dergiye kalır.
6. **Düzyazı dönüşümüne hazırlık:** Bölüm başına hedef uzunluk; madde işaretlerinin paragraf yapısı. Dergi seçilene kadar yalnızca plan.

## 3. Dış erişim gerektirenler (kurum kütüphanesi)
- Komisarek 2022 tam metni.
- TON 2026'nın yayımlanmış sürümü.
- Komisarek ACM kaydındaki makale numarası.
- İsteğe bağlı: sistematik tarama protokolü ve uygulaması.

## 4. Önerilen sıra
1. Danışman görüşmesi: `reports/E17_advisor_decision_brief.md`.
2. Yazar bilgileri ve etik görüşü.
3. Paylaşım ve lisans kararı.
4. Dergi seçimi.
5. E18: taslağa kararların işlenmesi ve dergi biçimi.

Gönderim ancak tüm engelleyici maddeler (`reports/E17_remaining_blockers.md`) kapandıktan sonra.
