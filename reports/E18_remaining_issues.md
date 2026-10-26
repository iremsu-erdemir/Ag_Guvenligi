# E18 — Kalan Sorunlar

Tarih: 18 Ekim 2026.

## 1. Yeni bulunan metin sorunu (yüksek öncelik; taslak değiştirilmedi)
**LightGBM, fold 19 Mart, M4: SHAP yoğunlaşmasının tohum dayanağı belirtilmemiş.**

- **E15 §8 (l.337 civarı), mevcut ifade:** "*LightGBM, fold 19 March:* the M4 explanation was concentrated on two features (flow duration 0.807, L4_SRC_PORT 0.184; all others <0.005)."
- **Kanıt:** `results/E18/shap_feature_importance_per_run.csv` (kayıtlı E6 `.npz` dosyalarından).

  | Tohum | Süre payı | L4_SRC_PORT payı | Değerlendirme |
  |---|---|---|---|
  | 0 | 0,831 | 0,161 | Yoğunlaşmış |
  | 2 | 0,751 | 0,235 | Yoğunlaşmış |
  | 1 | **0,043** | 0,085 | Yaygın: L4_DST_PORT 0,196; TCP_WIN_SCALE_IN 0,138; TCP_WIN_MSS_IN 0,129 |

  Taslaktaki 0,807 / 0,184 değerleri tohum 0 ve 2'nin ortalaması. Bu iki tohum E9 karşılaştırması için kullanılabilen tohumlar (`reports/E9_SHAP_source_port_report.md`).
- **Sorun:** Taslak, yoğunlaşmanın üç tohumun ikisinde gözlendiğini ve değerlerin bu iki tohuma dayandığını belirtmiyor.
- **Önerilen düzeltme (bir sonraki taslak sürümü için; E18'de uygulanmadı):** "*LightGBM, fold 19 March:* in seeds 0 and 2 (the seeds available for the M5_SRC comparison), the M4 explanation was concentrated on two features (flow duration 0.807, L4_SRC_PORT 0.184; all others <0.005). In seed 1, whose M5_SRC run failed, the M4 explanation was not concentrated (flow duration 0.043; largest share L4_DST_PORT 0.196), although rank stability across seeds remained high (Kendall τ_b ≥ 0.85; minimum 0.858)."
- **Etkisi:**
  - §8'deki "rank measures can hide concentration" uyarısı güçlenir; tohuma bağlı bir pay yoğunlaşması da raporlanmış olur.
  - Sayısal sonuçlar ve tablolar değişmez. Yeni deney gerekmez.
  - Özetteki "explanations … stable across seeds" ifadesi sıra kararlılığına dayanıyor ve geçerli kalıyor. Pay düzeyinde tohum farkının bir cümleyle anılması önerilir.
- **Ek kontrol önerisi:** Aynı koşulda tohum 1 için performans ve hata analizi (E5/E8 kayıtları), açıklama farkının model farkını yansıtıp yansıtmadığını gösterebilir. Bu yalnızca kayıtlı sonuçların okunmasıdır; E18'de yapılmadı.

## 2. Envanterde belirlenen paylaşım riskleri
- `results/E14/raw/` ve `results/E16/raw/` web yanıtları **kullanıcının kendi genel IP adresini** ve üçüncü kişilerin e-posta adreslerini içeriyor. Herhangi bir depo veya ek materyal dışında tutulmalı.
- `reports/E3_data_diagnostics.md`, `results/data_audit/e3_diagnostics.json`, `e3_attacker_ip_in_normal.json` ve `results/logs/e3_diagnostics.log` veri kümesindeki gerçek ağ IP adreslerini içeriyor.
- Guard kayıtları, günlükler ve `requirements.txt` yorum satırı kullanıcı adını içeren yerel yol taşıyor.
- `docs/literature/` yayıncı PDF'leri ve `external/XAI_NIDS/` (lisans yok) dağıtılmamalı.

## 3. Danışman ve kurum kararları (değişmedi)
`reports/E18_pending_decisions.md`: yazarlık, etik, paylaşım kapsamı, lisans, depo/DOI, dergi, dış iletişimler, yöntemsel yeterlilik, nProbe tarihi.

## 4. Dış erişim gerektirenler (değişmedi)
- Komisarek 2022 tam metni ve makale numarası.
- TON 2026'nın yayımlanmış sürümü.
- Sistematik tarama.

## 5. Yeniden üretim kılavuzundaki doğrulanmamış adımlar
- Kılavuzdaki komutlar E18'de çalıştırılmadı.
- `row_index_v1` silindiği için tekilleştirme yeniden üretilmeli.
- Ortam Windows'a özgü (kaynak koruyucu).

## Gönderim durumu
**Gönderime hazır değil.** Engelleyici maddeler `reports/E17_remaining_blockers.md` listesindeki gibi duruyor. Bunlara §1'deki metin düzeltmesi eklendi.
