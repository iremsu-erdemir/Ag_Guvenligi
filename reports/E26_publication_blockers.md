# E26 — Yayın Öncesi Önceliklendirme

Tarih: 19 Ekim 2026. Öncelikler, iddiaların geçerliliğine etkiye göre belirlendi; teknik zorluk tek ölçüt değildir.

## P0 — Gönderimden önce mutlaka çözülmeli
| # | Madde | Gerekçe | Tür |
|---|---|---|---|
| P0-1 | Yazar adları ve sırası, kurumlar, sorumlu yazar, katkılar, fon, çıkar çatışması | Gönderim için zorunlu; uydurulamaz | Yazar kararı |
| P0-2 | Etik değerlendirme (kurum görüşü) | Veri gerçek ağ IP adresleri içeriyor; "kamuya açık veri" tek başına gerekçe değil | Kurum |
| P0-3 | Veri ve kod kullanılabilirliği: paylaşım kapsamı, kod lisansı, depo | Taslak arşivleme vaat ediyor (C41, desteklenmiyor). Ya karar verilip depo kurulmalı ya da beyan koşullu hâle getirilmeli | Kurum ve yazar kararı + metin |
| P0-4 | Hedef dergi ve dergiye özgü beyanlar (ör. üretken yapay zekâ kullanımı) | Biçim, beyan ve politika uyumu | Yazar kararı |
| P0-5 | §5'e hiperparametrelerin kaynağı ve yeniden üretim kapsamı (E26 T2–T4) | Yöntem ve kanıt kapsamının doğru bildirilmesi; metin düzeltmesi | Metin (yeni taslak) |

Kayıtla çelişen veya kanıtsız sunulmuş bir **bilimsel** iddia bulunmadı. Bu nedenle P0 listesindeki bilimsel madde yalnızca kapsam bildirimidir (P0-5).

## P1 — Güçlü biçimde önerilir
| # | Madde | Gerekçe | Gereken |
|---|---|---|---|
| P1-1 | En az bir P2 (dosya/dönem dışı) hücresinin yeniden üretimi (ör. RF M4, 19 Mart, tohum 0) | Makalenin merkezî deneysel bulgusu (C18: 0,372 → 0,879) hiç yeniden çalıştırılmadı | `e5_pipeline`'a hücre seçimi (kod sürümü) + model eğitimi; onay |
| P1-2 | E8 kaynak port tek hücre tekrarı (P1 ve mümkünse P2) | C20 merkezî bulgu | Model eğitimi; onay |
| P1-3 | Tohum bazında sıra benzerlikleri | C30'un yorumu tohum ortalamasına dayanıyor | Mevcut `.npz`'den yeniden özetleme; onay |
| P1-4 | Komisarek 2022 tam metni | Veri sürümü iddiasının birincil kaynağı | Kurum erişimi |
| P1-5 | TON 2026'nın yayımlanmış sürümü | Motivasyondaki iddia arXiv ile sınırlı | Kurum erişimi |
| P1-6 | XAI-IDS yazarlarına bildirim ve veri yayıncısına soru | Adil süreç; olası düzeltmeler | Danışman kararı (taslak hazır, gönderilmedi) |
| P1-7 | Yöntem yeterliliği değerlendirmesi (%1 örneklem, varsayılan hiperparametreler, 4 katlama) | Hakem beklentisi | Danışman |
| P1-8 | nProbe erişim tarihinin girilmesi | Kaynakça eksikliği | Yazar |

## P2 — İsteğe bağlı veya sonraki çalışma
| # | Madde | Gerekçe |
|---|---|---|
| P2-1 | LGBM M4 tohum 1 farkının nedeni (yeniden eğitim) | Taslak nedeni iddia etmiyor; bulgu gözlem olarak raporlanıyor |
| P2-2 | E9 başarısız SHAP koşusunun tamamlanması | Sonuçlar 2 tohumla açıkça sınırlı |
| P2-3 | SHAP arka plan ve örneklem duyarlılığı | Sınırlılık olarak raporlanıyor |
| P2-4 | Başka işletim sistemi veya kütüphane sürümünde tekrar | Taşınabilirlik |
| P2-5 | Tekilleştirmenin ham veriden yeniden hesaplanması | Çıktılar E21'de iç tutarlı |
| P2-6 | Tam E1/E5/E8 tekrarı; E0, hata analizi, SHAP tekrarları | Kapsamlı doğrulama |
| P2-7 | Sistematik literatür taraması | Özgünlük ifadesi zaten sınırlı |
| P2-8 | Zamansal ve ağlar arası değerlendirme | Gelecek çalışma |
