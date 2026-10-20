# E22 — Güvenli Paylaşım Envanteri

Tarih: 19 Ekim 2026 · Makine okunur tablo: `results/E22/sharing_inventory.csv` (31 satır). **Hiçbir dosya paylaşılmadı veya yüklenmedi.**

> Teknik olarak anonimleştirilmiş veya toplulaştırılmış olmak, otomatik olarak paylaşım izni anlamına gelmez. "A" sınıfı da yalnızca **aday** olduğunu gösterir. Lisans, kurum ve danışman kararları açık (`reports/E22_remaining_issues.md`).

**Dayanaklar:**
- E18 envanteri: içerik taraması (IP, e-posta, kullanıcı yolu, satır anahtarları).
- E21 ortam denetimi.
- E22 kontrolleri: sandbox kopyaları; kullanıcı yollarının maskelenmesi.

## A. Potansiyel olarak paylaşılabilir (7 grup)
| Grup | Gerekçe | Gereken onay |
|---|---|---|
| `src/xai_ids_audit/*.py` | Kendi kodumuz; kişisel veri yok | **Kod lisansı** |
| `results/E22/sandbox/xai_ids_audit_e22/*.py` | Güvenli çıktı dizini yamaları | Lisans + yazar incelemesi |
| `tests/*.py` | Sentetik veri | Lisans |
| `configs/*.json` | Özellik kümeleri, tohumlar, örnekleme oranı | Kod yayım kararı |
| `results/E22/sandbox/requirements_E22.txt` | Kullanıcı yolu yok; pytest ve PyMuPDF sabit | Yazar onayı |
| Yeniden üretim kılavuzları (E18 ve E22 revize) | Veri içermez | Yazar incelemesi |
| Koşu başına metrik tabloları ve özetler | Toplulaştırılmış | Yazar |

## B. Ayrıntılı inceleme gerektiren (14 grup)
- `runs.jsonl` / `folds.json`: test kümesi karmaları, karışıklık matrisleri.
- Hata analizi: küçük alt grupların medyan profilleri.
- SHAP özetleri (E6/E9/E18/E19): özellik düzeyinde; satır kimliği yok.
- Veri kaynağı belgeleri ve dosya istatistikleri; tekilleştirme sayıları.
- Diğer günlükler; E21/E22 denetim kayıtları (yollar maskelendi).
- Parmak izi listeleri: hassas dosyaların adlarını da içeriyor.
- Çalışma raporları: bazıları IP veya üçüncü kişi e-postası içeriyor.
- Makale taslakları; README; çalışma planı.
- Özgün `requirements.txt`: kullanıcı yolu içeriyor.

## C. Varsayılan olarak paylaşılmaması gereken (10 grup)
- Ham veri; satır düzeyinde parquet örneklemleri (IP sütunları, `ROW_IDX`, `SOURCE_FILE`).
- Tekilleştirme maskeleri: satır eşleme dosyası.
- Satır bazında SHAP `.npz` dosyaları (satır indeksi, etiket, tahmin).
- Veri kümesi IP adreslerini içeren tanı dosyaları.
- E14/E16 ham web yanıtları: **kullanıcının kendi genel IP adresi** ve üçüncü kişi e-postaları.
- Makine durumu ve kullanıcı yolu içeren günlükler.
- Literatür PDF'leri.
- `external/XAI_NIDS/`: lisans yok.
- `__pycache__`.

## Notlar
- **Yeniden eşleştirme riski:** IP sütunları silinse bile portlar, zaman alanları ve sayaçlar birlikte kamuya açık orijinal veriyle satır eşlemeye izin verebilir. Bu yüzden satır düzeyindeki hiçbir türetilmiş dosya "A" sınıfına alınmadı.
- **Test kümesi karmaları** (16 haneli) tek yönlü özetlerdir. Ama kod ve veriyle birlikte test kümesini tam olarak tanımlar; bu nedenle "B" sınıfında.
- **Maskeleme:** E22 günlük dosyalarında kullanıcı yolları `<PROJECT>`, `<USERHOME>` ve `<SESSION_SCRATCHPAD>` ile maskelendi. Bu işlem yalnızca E22'nin kendi oluşturduğu dosyalara uygulandı.
