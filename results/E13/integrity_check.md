# E13 — Bütünlük ve Son Kalite Kontrolü

Tarih: 18 Ekim 2026.

## 1. Parmak izi kontrolü
E13 başında `results`, `configs`, `reports`, `docs`, `data/interim`, `src` ve `tests` altındaki 295 dosyanın SHA-256 değerleri `results/E13/pre_hashes.sha256` dosyasına yazıldı (`results/E13/*`, `*.npy` ve `__pycache__` hariç). Bu kapsam şunları içerir:
- E1–E9 sonuç ve raporları;
- E10/E11 taslakları;
- E12 raporları;
- konfigürasyonlar, deney kodları ve ara veri listeleri.

Tüm E13 dosyaları yazıldıktan sonra yapılan kontroller:

| Komut | Kapsam | Sonuç |
|---|---|---|
| `sha256sum -c results/E13/pre_hashes.sha256` | E13 başındaki 295 dosya | **OK**: değişen dosya yok |
| `sha256sum -c results/E12/pre_hashes.sha256` | E12 başındaki 260 dosya | **OK** |
| `sha256sum -c results/E11/pre_hashes.sha256` | E11'de kaydedilen 235 dosya | **OK** |
| `find … -newer results/E13/pre_hashes.sha256` | Başlangıçtan sonra değişen/oluşan dosyalar | Yalnızca yeni E13 dosyaları (aşağıda) |

**E13'ün oluşturduğu dosyalar:**
- `reports/E13_manuscript_revision.md`
- `reports/E13_change_log.md`
- `reports/E13_remaining_issues.md`
- `results/E13/integrity_check.md` (bu dosya)
- `results/E13/pre_hashes.sha256`
- `results/E13/numeric_check_E13.py`: E12 betiğinin E13 taslağını okuyan kopyası; düzeltilen üç değerin beklentisi ve değişen ifade parçaları güncellendi.
- `results/E13/numeric_claim_check_E13.csv`

Taslağı üreten betik proje dışında, oturumun geçici klasöründe tutuldu. Betik E11 taslağını yalnızca okur ve var olan bir E13 dosyasının üzerine yazmayı reddeder.

**Yapılmayanlar:** Yeni deney, model eğitimi, veri toplama veya model seçimi yapılmadı. E1–E9 yeniden çalıştırılmadı.

## 2. Sayısal kontrol (E13 taslağına karşı)
`results/E13/numeric_check_E13.py`, E12'deki 151 iddiayı E13 taslağı üzerinde yeniden hesapladı. Model eğitmez; yalnızca kayıtlı sonuç dosyalarını okur.

| Durum | Sayı | Açıklama |
|---|---|---|
| doğrulandı | 147 | Tablo 2, 3 ve 4'ün tüm hücreleri dahil. Düzeltilen 0.879, +0.36 ve <0.005 değerleri artık kaynakla uyumlu |
| "tutarsız" (sabit kodlu) | 3 | E0h, D21, D22. Bunlar E12'de sabit "tutarsız" olarak kodlanan **eski** ifadeler. Üçü de E13 taslağında **bulunamadı** ("snippet not found"), yani kaldırıldı. Yerlerine gelen ifadeler §3'te elle doğrulandı |
| "doğrulanamadı" (sabit kodlu) | 1 | X13 ("No training DoS has this profile"). Eski ifade taslakta yok; yerine KS = 1,0 kanıtına dayalı cümle geldi |

## 3. Elle yapılan kalite kontrolleri
| Kontrol | Sonuç |
|---|---|
| Yeni sayılar | Şu değerler kaynakla birebir uyumlu: 301.472 satır ve sınıf dağılımı (`reports/E0_report.md` §2); 86.399–86.401 s ve 76.668 s; günlük saat aralıkları (`e3_diagnostics.json`); P2 Normal→DoS 73→2.180 ve 103→2.238 (E12N `P2dst`); 73.123 test satırı (`reports/E1_report.md` l.19) |
| Türkçe ve İngilizce özet | Sayı kümeleri karşılaştırıldı; tek fark ondalık ve binlik ayırıcı biçimi. Aynı bulgular ve sınırlılıklar: E0 maddesi, M3 düzeltmesi, dört katlama ortalaması, tek katlama SHAP kapsamı, kapsam paragrafı |
| Tablolar | Tablo 2–4 değerleri `results/E1/per_seed.csv`, `results/E5/per_run.csv`, `results/E8/per_run_fold.csv` ve `results/E8/per_run_random.csv` dosyalarından yeniden hesaplandı ve eşleşti |
| RQ–yöntem–bulgu–sonuç tutarlılığı | RQ1 (denetim) → §5.1, §6.1, §9 RQ1. RQ2 → §5.2, §6.2–6.3, §9 RQ2. RQ3 → §6.4, §9 RQ3. RQ4 → §8, §9 RQ4. Katkı eşlemesi (A→RQ1; B→RQ2, RQ3; C→RQ2, RQ4) bölüm başlıklarıyla aynı. Sonuç önce denetimi, sonra deneyleri ve sınırlılıkları veriyor |
| Takvimsel zaman | "temporal" yalnızca olumsuzlama bağlamında geçiyor (Özet, §5.2, §10, §11; "future work" maddesi koşullu). Saat aralıkları "unvalidated epoch reading" koşuluyla ve "not validated capture times" notuyla veriliyor |
| Portlar | Hedef port için "within-dataset" ve "not a recommendation" (§6.4, §9 RQ3, §11); evrensel veya nedensel ifade yok. Kaynak port için "is associated with" ve "consistent with" kullanılıyor |
| E0 ve E1–E9 ayrımı | Ayrı yerlerde anlatılıyor: §4.2 (iki veri tanımı), §5.1 ve §5.2 (iki protokol), §6.1 (protokol hatırlatması ve karşılaştırılamazlık), §10 (iç geçerlilik). E0'daki tüm örneklemde ölçekleme ve test oversampling açıkça yazılıyor |
| Sızıntı ve nedensellik | "leak…" yalnızca kaynak özeti (Flood), "do not establish leakage", "no result establishes leakage" ve "Scope of claims" bağlamlarında geçiyor. İlk E13 sürümündeki "leakage-free protocol" ifadesi kanıtsız etiket olmaması için "the controlled protocol avoids (…)" olarak değiştirildi |
| Özgünlük ifadeleri | "first study", "ilk çalışma", "never been" vb. ifadeler bulunmadı |
| Yer tutucular | Yazar, kurum, e-posta, hedef dergi, depo, arşiv DOI'si, erişim tarihi, beyanlar, yazar kararı ve doğrulama işaretleri korunuyor; uydurma bilgi eklenmedi |
| Kaynakça ve metin içi atıflar | Yeni metin içi atıf (ntop, n.d.) kaynakçadaki girişle eşleşiyor. Yeni kaynak eklenmedi |
