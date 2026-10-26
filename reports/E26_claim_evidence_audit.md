# E26 — İddia–Kanıt Denetimi

Tarih: 19 Ekim 2026. **Salt okuma denetimi:** yeni deney, model eğitimi, SHAP veya metrik hesabı yapılmadı; taslak değiştirilmedi.

Makine okunur matris: `results/E26/claim_evidence_matrix.csv` (41 iddia).

## 1. Güncel taslak
Taslakların başlık notlarına göre zincir şöyle; her yeni taslak bir öncekinin yerini alıyor ve öncekini değiştirmeden bırakıyor:

| Taslak | Değişiklik |
|---|---|
| E10 | İlk taslak |
| E11 | — |
| E13 | E0 ve E1–E9 protokollerinin ayrılması |
| E15 | D1/D3/D4: veri sürümü ve D'hooge erişimi |
| E19 | SHAP tohum kapsamı (§8 LGBM M4) |
| **E20** | SHAP sıra karşılaştırmalarının tohum kapsamı ve özetleme biçimi |

- **Güncel taslak:** `reports/E20_manuscript_revision.md`. E20'den sonra yeni taslak yok; E21–E25 yalnızca teknik ve yeniden üretim aşamalarıydı.
- **Satır numaraları:** Bu raporda E20'ye göre verilmiştir.

## 2. Sınıflandırma kuralı (tutucu)
| Düzey | Tanım |
|---|---|
| **güçlü** | Doğrudan doğrulanabilir olgu (veri/kod denetimi, metrik cebiri, tasarım beyanı) **veya** yeniden çalıştırılıp birebir eşleşen deneysel değer (E24/E25) |
| **kısmi** | Kayıtlı koşu kayıtlarına sadık deneysel değer: sayılar E12–E20 sayısal kontrolleriyle kayıtlardan yeniden hesaplandı, ama deney yeniden çalıştırılmadı. Ya da kapsamla sınırlı bir iddia (katlama ve tohum sayısı, tek veri kümesi, özet düzeyinde kaynak) |
| **zayıf** | Kanıtın ayırt etmediği bir yorum. Taslakta "uyumlu ama kanıtlanmadı" diye yazılmış |
| **desteklenmiyor** | Mevcut kanıtla karşılanmayan beyan |

## 3. Özet sayım
| Düzey | Sayı | İddialar |
|---|---|---|
| Güçlü | 16 | C01–C03, C05, C07–C10, C13, C19, C23, C33, C35, C36, C39, C40 |
| Kısmi | 22 | C04, C06, C11, C12, C14–C18, C20–C22, C24, C26, C28–C32, C34, C37, C38 |
| Zayıf | 2 | C25 (LightGBM PortScan başarısızlığının mekanizması), C27 (tamamlanmış TCP oturumları yorumu) |
| Desteklenmiyor | 1 | C41: "configurations, per-run results and SHA-256 integrity records are to be archived at [REPOSITORY URL]". Depo yok; paylaşım ve lisans kararı verilmedi |

**Notlar:**
- **Zayıf iddialar yanlış değil:** İkisi de taslakta temkinli yazılmış ("consistent with, but do not demonstrate"; "compatible with …; we did not verify this further"). Yeni düzeltme gerekmiyor; zayıf sınıfı, kanıtın bu yorumları **ayırt etmediğini** kaydediyor.
- **Çelişki yok:** Kayıtlı kanıtla çelişen bir bilimsel iddia bulunmadı. E12–E20 sayısal kontrolleri 151 sayıyı kayıtlardan doğrulamıştı; kalan 8 kayıt yeniden ifade edilmiş veya kaldırılmış eski ifadelere ait.

## 4. İstenen 12 başlık
| # | Konu | İddialar | Düzey | Kısa değerlendirme |
|---|---|---|---|---|
| 1 | E1 rastgele bölme | C12–C16 | C13 güçlü; diğerleri kısmi | Tohum 0 / ALL26 RF ve LGBM birebir yeniden üretildi. Tablo 2'nin diğer hücreleri ve 5 tohum ortalaması yalnızca kayıtlara dayanıyor |
| 2 | E5 dosya/dönem dışı | C17, C18 | kısmi | 4 uygun katlama; üç hücrede büyük tohum değişkenliği; katlamalar arası GA yok; hiçbir P2 hücresi yeniden üretilmedi |
| 3 | Dört alanın çıkarılması | C15, C18 | kısmi | P1'de ≈0 etki, P2'de büyük etki; ikisi de yeniden üretilmedi |
| 4 | Kaynak ve hedef port | C20–C23 | kısmi (C23 güçlü) | Veri kümesi içi; taslak öneri olmadığını ve aktarılabilirlik iddia etmediğini söylüyor |
| 5 | SHAP payları ve sıra benzerlikleri | C28–C30, C32, C34 | kısmi | Tek katlama; tohum ortalamalı karşılaştırmalar; tohum bazında sıra benzerliği hesaplanmadı |
| 6 | LGBM M4 tohum 1 | C31 | kısmi | Gözlem doğrulandı (E19); neden bilinmiyor |
| 7 | RF'nin DoS'u kaçırması | C26 (gözlem), C27 (yorum) | kısmi / zayıf | Gözlem kayıtlı; TCP oturumu yorumu doğrulanmadı |
| 8 | LightGBM'in PortScan'i kaçırması | C24 (gözlem), C25 (mekanizma) | kısmi / zayıf | Gözlem yeniden fit ile kayıtla eşleşmişti; mekanizma test edilmedi |
| 9 | Yayımlanmış kod ve yöntem uyumsuzlukları | C07–C11 | güçlü (C11 kısmi) | Statik okuma ve simülasyon; hangi kod sürümünün yayımlanmış sonucu ürettiği bilinmiyor |
| 10 | Veri kökeni ve zaman alanları | C03–C06 | C03, C05 güçlü; C04, C06 kısmi | Komisarek tam metni yok; epoch yorumu doğrulanmamış (taslak bunu söylüyor) |
| 11 | Özgünlük | C38, C39 | C38 kısmi; C39 güçlü | Sistematik olmayan tarama; taslak "in the sources we examined" ile sınırlıyor |
| 12 | E24/E25 yeniden üretilebilirlik | C13, C40 | güçlü | Yalnızca iki hücre, bu ortam |

## 5. E24/E25'in doğruladıkları
**Doğrulanan:**
- E1, rastgele bölme, ALL26, tohum 0 için RF ve LightGBM kayıtları birebir: karışıklık matrisi, accuracy, macro-F1, MCC, AUC, sınıf bazında değerler, test bölmesi ve konfigürasyon karması.
- Bu iki hücre için veri yükleme, bölme, ölçekleme, aşırı örnekleme ve değerlendirme kodu bu ortamda deterministik çalışıyor.

**Doğrulanmayan:**
- E1'in diğer tohumları (1–4) ve diğer özellik kümeleri (M3, M4, THREE, tek alanlar, kontroller).
- Tablo 2'deki 5 tohum ortalamaları ve GA'lar.
- E5 dosya/dönem dışı sonuçları (Tablo 3) ve E7/E8 port ablasyonları (Tablo 4).
- Hata analizleri, E6/E9 SHAP sonuçları, E0 yeniden üretimi.
- Başka makine, işletim sistemi veya kütüphane sürümünde sonuçlar.

## 6. Önerilen metin düzeltmeleri (taslağa uygulanmadı)
| # | Konum | Öneri | Gerekçe |
|---|---|---|---|
| T1 | §5 Reproducibility (l.211) | Depo kararı verilene kadar arşivleme cümlesi koşullu kalmalı ("will be made available … [subject to approval]") ya da kaldırılmalı | C41: desteklenmiyor |
| T2 | §5 veya ek materyal | E24/E25 bulgusu eklenebilir: "Two cells (RF and LightGBM, ALL26, seed 0) were re-executed and matched the stored records exactly on the same machine." Diğer sonuçların yeniden çalıştırılmadığı belirtilmeli | Yeniden üretilebilirlik kanıtı, kapsamıyla |
| T3 | §5.2 Models | Hiperparametrelerin koddan geldiği ve koşu kayıtlarına yazılmadığı belirtilmeli (RF: 50 ağaç, derinlik 10; LightGBM 4.6.0 varsayılanları, `random_state=seed`, `n_jobs=-1`) | Kayıt eksikliği |
| T4 | §10 Conclusion validity | "Only two cells were re-executed (Section 5); other results rest on stored per-run records" | Kapsam |
| T5 | §10 / §8 | Tohum bazında sıra benzerliklerinin hesaplanmadığı açıkça yazılabilir | C30 |
