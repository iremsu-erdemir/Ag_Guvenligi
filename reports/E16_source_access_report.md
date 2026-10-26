# E16 — Kaynak Erişim Raporu (Komisarek 2022, TON 2026)

**Erişim tarihi:** 18 Ekim 2026, ≈16:15–16:20 UTC.
**Ham yanıtlar:** `results/E16/raw/` (Semantic Scholar, Unpaywall, IEEE ve DBLP yanıtları, GitHub depo kaydı).
**Kapsam dışı:** Google Scholar, Scopus, Web of Science ve IEEE Xplore'da **arama yapılmadı**. Kurum kimliğiyle (proxy veya VPN) erişim bu ortamda yok.

## 1. Komisarek vd. (2022)
| Kontrol | Sonuç | Kanıt |
|---|---|---|
| Semantic Scholar | `isOpenAccess: false`, `openAccessPdf.status: CLOSED` | `raw/s2_10_1145_3538969_3544486.json` |
| Unpaywall | `is_oa: false`, `oa_status: closed`, açık kopya yok | `raw/unpaywall_10_1145_3538969_3544486.json` |
| E14 kontrolleri | OpenAlex kapalı; ACM DL sayfası Cloudflare doğrulamasında takıldı | `results/E14/raw/` |
| Web araması (genel) | Tam metin veya yasal kurum kopyası bulunamadı. Arama sonucunun özeti DBLP'de "ARES 2022: 43:1–43:8" yazdığını bildiriyor | WebSearch, 18.10.2026 |
| DBLP doğrudan | Bot koruması (Anubis); kayıt okunamadı | `raw/dblp_komisarek2022.xml` |

**Sonuç: `METADATA VERIFIED; FULL TEXT UNAVAILABLE`.** Tam metin için `EXTERNAL ACCESS REQUIRED` (kurum erişimi veya yazarlardan kopya).

**Künye notu:** Crossref sayfayı "1–8" olarak veriyor ve makale numarası alanı yok. Arama özetine göre DBLP "43:1–43:8" (makale 43) diyor; bu bilgi doğrudan doğrulanamadı. ACM bildirileri genellikle makale numarasıyla atıflanır. Kaynakçadaki "pp. 1–8" Crossref ile uyumlu; makale numarasının eklenmesi ACM DL'den doğrulanmalı (OPTIONAL, `EXTERNAL ACCESS REQUIRED`).

**E15 taslağındaki ilgili ifadeler ve kaynak karşılaştırması:**

| E15 ifadesi (konum) | Dayanak | Tam metinsiz korunabilir mi? |
|---|---|---|
| "A dataset survey attributes Simargl2022 … to a later paper (Komisarek et al., 2022; Goldschmidt & Chudá, 2025), which we could not read in full" (Özet; Türkçe özet) | Goldschmidt (ikincil, tam metin) + erişim beyanı | **Evet.** İddia ikincil kaynağa dayandığını ve tam metnin okunmadığını söylüyor |
| "The abstract of Komisarek et al. (2022) presents a refined dataset from an academic network derived from the experience with SIMARGL2021; it does not name 'Simargl2022', and the full text … could not be accessed" (§4.1) | OpenAlex özeti | **Evet.** Özetle birebir uyumlu |
| "Komisarek et al. (2022) could not be read in full. These fields are never used as calendar time" (§4.3) | Erişim beyanı | **Evet** |
| "validating the time-field semantics (e.g., with Komisarek et al., 2022)" (Gelecek çalışma) | Olasılık ifadesi | **Evet.** Bu kaynağın zaman alanlarını açıkladığı iddia edilmiyor; yalnızca olası bir kaynak olarak anılıyor |
| Kaynakça: "(abstract consulted; full text not accessed)" | Erişim beyanı | **Evet** |

Daha ihtiyatlı yazılması gereken bir ifade bulunmadı. E15, bu kaynağa özetin desteklediğinden fazlasını yüklemiyor.

## 2. Arreche vd. (2026), IEEE TON
| Kontrol | Sonuç | Kanıt |
|---|---|---|
| Semantic Scholar | Kayıt arXiv 2410.10050 ve DOI'yi birleştiriyor. `openAccessPdf`: arXiv PDF (GREEN, CC BY) | `raw/s2_10_1109_TON_2026_3731893.json` |
| Unpaywall | Yalnızca arXiv konumları (submittedVersion) | `raw/unpaywall_10_1109_TON_2026_3731893.json` |
| IEEE Xplore belge sayfası ve REST | Yalnızca betik kabuğu; içerik veya özet yok (giriş gerekli) | `raw/ieee_rest.html`; E14 `ieee_ton2026.html` |
| doi.org yönlendirmesi | IEEE sayfasına 202 yanıtı, gövde boş | — |
| arXiv | Yalnızca v1 (14.10.2024); journal-ref yok (E14) | `results/E14/raw/arxiv_2410.10050.xml` |

**Sonuç: `METADATA VERIFIED; FULL TEXT UNAVAILABLE`** (yayımlanmış sürüm için). Özellik seçimi, L4_SRC_PORT ve FLOW_ID tabloları **karşılaştırılamadı**; sürümlerin aynı olduğu yazılmıyor. Semantic Scholar'ın arXiv PDF'ini "open access" olarak göstermesi yayımlanmış sürüme erişim değildir.

**E15 taslağındaki ilgili ifadeler:**
- **§1 ve §9:** "In the arXiv version (arXiv:2410.10050) … we did not read the published version" ve "(Arreche et al., 2026, arXiv version)" → korunabilir.
- **`[AUTHOR VERIFICATION REQUIRED]` işareti:** Korunmalı. Tablolar yalnızca arXiv v1 için doğrulandı.
- **Özgünlük:** Bu kaynağa dayanarak özgünlük iddiası genişletilmedi; kaynak yalnızca motivasyon olarak kullanılıyor.

## 3. Ek bulgu: XAI_NIDS deposunun lisansı
- **Bulgu:** GitHub API kaydında `ogarreche/XAI_NIDS` için `license: null` (`raw/github_xai_nids.json`; son push 30.11.2024). Yerel kopyada (`external/XAI_NIDS`, commit 2ba38d3) LICENSE dosyası yok.
- **Etkisi:** Kodu okumak ve atıf yapmak sorun değil. Ama yazarların kodu kendi depomuzda **yeniden dağıtılırsa** (ör. `external/` klasörü) açık lisans bulunmuyor.
- **Öneri (ihtiyatlı seçenek):** Depoda yalnızca commit karması ve bağlantı verilir; yazarların kodu kopyalanmaz. Karar maddesi: `reports/E16_decision_register.md` N1.

## 4. Çözülemeyen noktalar
1. Komisarek 2022 tam metni: veri kümesi adı ve dosya yapısı, özellik tanımları, zaman alanlarının dışa aktarım biçimi.
2. Komisarek 2022 makale numarası (43?).
3. TON 2026 yayımlanmış sürümünün içeriği.
4. Sistematik tarama.

Hepsi `EXTERNAL ACCESS REQUIRED`.
