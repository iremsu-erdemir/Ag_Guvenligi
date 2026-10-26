# E11 — Özgünlük Değerlendirmesi (literatür genişletmesi sonrası)

Tarih: 18 Ekim 2026 · Dayanaklar: `results/E10/literature_gap_matrix.md`, `results/E11/literature_extension.md` · Tarama **sistematik değildir**: Scholar, Scopus, WoS ve IEEE Xplore aramaları bu ortamdan yapılamadı. Aşağıdaki değerlendirmeler bu sınırla birlikte okunmalıdır.

## 1. Mevcut literatürde zaten ele alınmış bulgular
| Bulgumuz | Literatürde | Kaynak (erişim düzeyi) |
|---|---|---|
| Tek bir özelliğin çok yüksek ayırt edicilik sağlaması (E1: tek alan macro-F1 ≈ 0,88–0,91) | Evet, genel olarak | D'hooge 2022b (FT), D'hooge 2023a "Castles" (FT), D'hooge 2022a (ABS: hedef port tek başına %70–100) |
| Dar saldırı zaman pencerelerinin bir zaman alanını aşırı güçlü kılması | Evet (CIC-IDS2018, Timestamp) | Flood 2024 (FT) |
| Rastgele bölmenin iyimser olması ve yakın/aynı akışların sızıntı yaratması | Evet | Flood 2024 (FT); Pendlebury 2019 (FT, malware); Arp 2022 (FT) |
| Rastgele bölme performansının başka veri kümelerine aktarılmaması | Evet (veri kümeleri arası) | Layeghy 2023, D'hooge 2023b, Cantone 2024 (FT) |
| Portların, IP'lerin, akış kimliklerinin ve zaman damgalarının kısayol adayı olması ve önceden çıkarılması | Evet, önsel bir uygulama olarak | Sarhan 2021/2022 (FT), Cantone 2024 (FT), D'hooge 2022a (ABS) |
| Açıklama kararlılığının bir değerlendirme ölçütü olması (aynı veri kümesinde dahil) | Evet | Warnecke 2020 (FT), E-XAI / Arreche 2024b (FT) |
| NIDS'de SHAP ile açıklama ve genelleme ilişkisinin incelenmesi | Kısmen | Layeghy 2023 (FT), Sarhan 2022 (FT) |

## 2. Yalnızca bu veri kümesine ve deney protokolüne özgü katkılar
1. **Sayaç ve zaman alanları:** RoEduNet-SIMARGL (Simargl2022 dosyaları) üzerinde sayaç/zaman benzeri dört alanın, aynı veri ve bölmeler altında rastgele bölmede güçlü olduğu ama **dışa aktarma dosyası/dönem dışı** testte referans modelden iyi olmadığı. Bu, bilinen bir olgunun bu veri kümesindeki somut ve nicel kanıtıdır.
2. **Çıkarma etkisinin protokole bağlılığı:** Bu alanları ve kaynak portu çıkarmanın etkisi protokole göre değişiyor. Rastgele bölmede ≈0 veya küçük bir düşüş; dosya dışında RF'de 0,372 → 0,880, LightGBM'de kaynak portla birlikte 0,498 → 0,908.
3. **Veri kümesi denetimi:** dosyalar arası birebir tekrarlar (5.789.190 satır), TOTAL_FLOWS_EXP = FLOW_ID özdeşliği, FIRST/LAST_SWITCHED'ın belgelenmiş "sysUptime (ms)" tanımıyla çelişen saniye birimli değerleri.

Bu bulgular yöntem bakımından yeni değil; **veri kümesine özgü kanıt** niteliğinde.

## 3. Kaynak ve hedef port ayrımı gerçekten farklı bir katkı mı?
- **Fikir yeni değil:**
  - D'hooge 2022a hedef portu açıkça kısayol hedefi olarak tanımlıyor (özet düzeyinde doğrulandı).
  - Cantone 2024 kaynak portu akış tanımlayıcısı olarak çıkarıp hedef portu tutuyor.
  - Yani iki portu farklı ele almak literatürde önsel bir uygulama olarak mevcut.
- **Farklı olan kısım:** İki portun etkisinin **kontrollü ve ampirik** olarak ayrılması. Aynı veri, aynı bölmeler, aynı tohumlar; tek tek ve birlikte çıkarma; iki protokol; hata türü düzeyinde ayrışma (kaynak port → Normal/PortScan karışması; hedef port → Normal/DoS karışması). İncelenen kaynaklarda bunu yapan bir çalışma bulunmadı.
- **Dikkat gerektiren nokta:** Bizim bulgumuz hedef portun dosya/dönem dışı testte yanlış alarmı azalttığını gösteriyor. D'hooge 2022a ise hedef portun "yalnızca veri kümesi içinde anlamlı" olduğunu ve modele dahil edilmemesi gerektiğini savunuyor. Bu iki sonuç çelişmiyor: bizim testimiz de veri kümesi içinde kaldığı için hedef portun **başka ağlara aktarılabileceğini göstermez**.
- **Kategori:** "Bilinen bir yaklaşımın kontrollü ampirik sınaması" (bilinen yöntemlerin bu veri kümesine uygulanması). Ayrık katkı olarak özgünlüğü **kesin değil**.

## 4. Yayımlanmış XAI-IDS kodunun bağımsız denetimi merkezî katkı olabilir mi?
**Evet, en savunulabilir merkezî katkı adayı.** Gerekçeler:
1. **Doğrulanabilirlik:** Denetim bulguları kod satırlarıyla, ham veri sayımlarıyla ve metrik cebiriyle doğrulanabilir. Bunlar yorumdan çok olgudur.
   - pozisyonel sütun yeniden adlandırma: 17/27 yanlış etiket;
   - one-hot hizalama hatası;
   - çalışmayan DNN betiği;
   - teste oversampling uygulanması;
   - toplanmış OvR metrikleri;
   - veri sürümü uyuşmazlığı;
   - Tablo 5'teki kayıt sayısının bir dosyanın çift sayımıyla birebir örtüşmesi.
2. **Doğrudan ilgililik:** Aynı grubun sonraki çalışmaları (Arreche 2025; Ensemble-IDS 2025; Arreche 2026 TON) aynı veri kümesini ve aynı veya benzer alanları kullanıyor. TON 2026'nın (arXiv sürümü) XAI tabanlı özellik seçimi L4_SRC_PORT ve FLOW_ID'yi üst sıralara koyuyor. Bizim ablasyon sonuçlarımız tam olarak bu alanların dosya dışına aktarılmadığını gösteriyor.
3. **Boşluk:** İncelenen kaynaklarda bu iş akışının veya bu veri kümesinin bağımsız bir denetimi bulunmadı.

**Sınırlar:**
- Yazarların betikleri çalıştırılmadı; denetim statik kod okuması ve bağımsız yeniden uygulamaya dayanıyor.
- Hangi kod sürümünün hangi yayımlanmış şekli ürettiği belirlenemiyor.
- LightGBM-top-15 farkı çözülmedi.
- Denetim, yazarların kendi sonuçlarını "yanlış" ilan etmek için değil, yorumlanmasını ve yeniden kullanımını sınırlamak için sunulmalı.
- Yazarlarla iletişime geçilmesi ve bulguların paylaşılması değerlendirilmeli (yazar kararı).

**Önerilen yapı:** Makalenin üç katkısını ayrı başlıklarda sunmak: (A) **denetim**, (B) **kontrollü ablasyon**, (C) **dosya/dönem dışı değerlendirme ve açıklama karşılaştırması**. A merkezî; B ve C, A'dan türeyen testler. Başlık önerisi E10'daki gibi denetimi öne çıkaran sürüm (E11 revizyonunda kullanıldı).

## 5. Daha fazla kanıt gerektiren iddialar
| İddia | Neden daha fazla kanıt gerekiyor | Ne yapılabilir (yeni deney değil, doğrulama) |
|---|---|---|
| "İncelenen kaynaklarda kaynak/hedef port ayrımı yok" | Tarama sistematik değil; Scholar/Scopus/IEEE aranmadı | Kurum erişimiyle hedefli arama |
| D'hooge 2022a'nın içeriği | Yalnızca özet okundu | Tam metin (kurum erişimi) |
| Komisarek 2022'nin veri tanımı (özellikler, zaman alanlarının semantiği) | Yalnızca özet okundu | Tam metin; özellikle FIRST/LAST_SWITCHED'ın nasıl dışa aktarıldığı |
| TON 2026 top-feature tabloları | arXiv sürümü okundu | Yayımlanmış sürümle karşılaştırma |
| Genellenebilirlik | Tek veri kümesi, 4 uygun katlama, %1 örneklem, varsayılan hiperparametreler | Sınırlılık olarak raporlanmalı (yeni deney bu aşamanın kapsamı dışında) |
| SHAP payının çıkarma etkisini "öngörmediği" | Tek katlama; 2–3 tohum; bir koşu başarısız | İfade, gözlem düzeyinde ve kapsamla sınırlı tutulmalı |

## 6. Sonuç
- **Kullanılmayacak ifadeler:** "ilk çalışma", "literatürde hiç yok", "yeni yöntem".
- **Savunulabilir çerçeve:** *"Yayımlanmış bir XAI-NIDS iş akışının ve kullandığı veri kümesinin bağımsız denetimi; bu denetimden türeyen, aynı veri ve bölmeler altında yapılan kontrollü ablasyon ve dışa aktarma dosyası/dönem dışı değerlendirme."*
- **Kaynak/hedef port ayrımı:** yöntemsel yenilik olarak değil, bilinen kısayol adaylarının kontrollü ampirik sınaması olarak sunulmalı.
