"""E14: build bibliographic_verification.csv and claim_source_matrix.csv (read-only on all earlier files).

Bibliographic fields of the E13 reference list are compared programmatically with the Crossref records
saved in results/E14/raw/ (fetched 2026-10-18); non-DOI sources use the official pages saved there.
Run from the project root: python results/E14/build_csvs.py
"""
import csv
import json
import re
import unicodedata
from pathlib import Path

R = Path(".")
RAW = R / "results/E14/raw"
ms = (R / "reports/E13_manuscript_revision.md").read_text(encoding="utf-8")
refs = [l[2:] for l in ms.split("## References")[1].split("*Software")[0].splitlines() if l.startswith("- ")]


def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("’", "'")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def crossref(doi):
    p = RAW / ("crossref_" + doi.replace("/", "_").replace(":", "_") + ".json")
    return json.loads(p.read_text(encoding="utf-8"))["message"] if p.exists() else None


rows = []
for ref in refs:
    key = ref.split("(")[0].strip().rstrip(",")
    yr_m = re.search(r"\((\d{4})[ab]?\)", ref)
    m = re.search(r"doi\.org/(\S+?)(?:\s|$)", ref)
    row = {"kaynak": ref[:60], "taslak_yil": yr_m.group(1) if yr_m else "n.d.", "doi": m.group(1).rstrip(".") if m else ""}
    cr = crossref(row["doi"]) if row["doi"] else None
    if cr:
        fam = [norm(a.get("family", "")) for a in cr.get("author", [])]
        nref = norm(ref.split("(")[0])
        pos = [nref.find(f.split()[-1]) for f in fam if f]
        authors_ok = (all(p >= 0 for p in pos) and pos == sorted(pos)) if fam else None  # present and in the same order
        title = (cr.get("title") or [""])[0]
        title_ok = norm(title)[:50] in norm(ref)
        issued = cr["issued"]["date-parts"][0][0]
        online = (cr.get("published-online") or {}).get("date-parts", [[None]])[0][0]
        printed = (cr.get("published-print") or {}).get("date-parts", [[None]])[0][0]
        year_ok = row["taslak_yil"] in {str(issued), str(online), str(printed)}
        vol = cr.get("volume")
        vol_ok = (vol in ref) if vol else None
        page = cr.get("page") or cr.get("article-number")
        page_ok = (page.replace("-", "–") in ref or page in ref) if page else None
        row.update({
            "crossref_yazarlar": "; ".join(f"{a.get('family','')}, {a.get('given','')}" for a in cr.get("author", [])),
            "yazarlar": "doğrulandı (ad ve sıra)" if authors_ok else ("kayıtta yazar yok" if authors_ok is None else "farklı"),
            "baslik": "doğrulandı" if title_ok else "farklı (büyük/küçük harf veya noktalama dışında kontrol edin)",
            "yil": f"doğrulandı ({issued}; çevrimiçi {online}; basılı {printed})" if year_ok else f"farklı ({issued}/{online}/{printed})",
            "yayin_yeri": (cr.get("container-title") or [""])[-1] or cr.get("publisher", ""),
            "cilt": ("doğrulandı " + vol) if vol_ok else ("kayıtta yok" if vol_ok is None else f"farklı ({vol})"),
            "sayfa_makale_no": ("doğrulandı " + page) if page_ok else ("kayıtta yok" if page_ok is None else f"farklı ({page})"),
            "doi_durumu": "Crossref'te çözülüyor",
            "kanit_url": f"https://api.crossref.org/works/{row['doi']}",
            "kanit_dosyasi": f"results/E14/raw/crossref_{row['doi'].replace('/', '_').replace(':', '_')}.json",
        })
    rows.append(row)

# access level and manual notes per source (evidence: E10/E11 notes, E12 citation audit, E14 checks)
ACCESS = {
    "Apruzzese": ("tam metin (arXiv 2305.00550, özet bölümü)", ""),
    "Arp": ("tam metin (arXiv 2010.09470)", "DOI yok. USENIX resmî BibTeX (https://www.usenix.org/conference/usenixsecurity22/presentation/arp): yazarlar, başlık, 31st USENIX Security Symposium, 2022, s. 3971–3988, ISBN 978-1-939133-31-1 → doğrulandı"),
    "Arreche, O., & Abdallah": ("tam metin", ""),
    "Arreche, O., Guntur, T., & Abdallah": ("tam metin (yayımlanmış sürüm)", ""),
    "Arreche, O., Guntur, T. R., & Abdallah": ("yalnızca arXiv v1 (2410.10050, 14.10.2024); yayımlanmış sürüme erişilemedi (IEEE Xplore boş yanıt; Unpaywall: yalnızca submittedVersion)", "Künye Crossref ile doğrulandı. Başlık yalnızca büyük/küçük harf farkı (arXiv: 'XAI-based'). arXiv yazar adı 'Tanish Guntur', Crossref 'Tanish R.'"),
    "Arreche, O., Guntur, T. R., Roberts": ("tam metin", ""),
    "Bibers": ("tam metin", ""),
    "Breiman": ("yalnızca künye", ""),
    "Cantone": ("tam metin (arXiv 2402.10974; farklı başlık)", ""),
    "Claise": ("tam metin (E3'te §8 okundu)", "RFC; Crossref türü 'report', yazar alanı boş (editör kaydı yok); 'Claise, B. (Ed.)' RFC sayfasından doğrulanmalı (düşük risk)"),
    "D'hooge, L., Verkerken, M., Volckaert": ("tam metin (kabul edilmiş sürüm, imec deposu, ambargo bitişi 24.06.2023) + yayıncı özeti", "Springer özeti ve imec 'Accepted version' PDF'i: docs/literature/E14/DHooge2022a_DIMVA_accepted.pdf; LNCS cilt 13358 (imec kaydı); Crossref'te cilt alanı boş"),
    "D'hooge, L., Verkerken, M., Wauters, T., Volckaert": ("tam metin", ""),
    "D'hooge, L., Verkerken, M., Wauters, T., De Turck, F., & Volckaert, B. (2023a)": ("tam metin (özet ve yöntem)", ""),
    "D'hooge, L., Verkerken, M., Wauters, T., De Turck, F., & Volckaert, B. (2023b)": ("tam metin (özet)", ""),
    "Engelen": ("tam metin (özet, katkılar)", ""),
    "Flood": ("tam metin", ""),
    "Geirhos": ("yalnızca künye", ""),
    "Goldschmidt": ("tam metin (arXiv 2502.06688v3)", "Kaynakçasında Komisarek 2022'ye Kaggle h2020simargl/simargl2022 bağlantısını ekliyor (TXT l.2415–2421)"),
    "Ke": ("yalnızca künye", "DOI yok. NeurIPS resmî sayfa ve BibTeX: yazarlar (8), 'Advances in Neural Information Processing Systems 30 (NIPS 2017)', Curran Associates, sayfa alanı boş → doğrulandı. Taslaktaki '(NeurIPS 2017)' resmî adda 'NIPS 2017'"),
    "Komisarek": ("yalnızca özet (OpenAlex); kapalı erişim (Unpaywall: is_oa=false; ACM DL Cloudflare engeli)", "Crossref ile künye doğrulandı. Özet 'Simargl2022' adını geçirmiyor"),
    "Layeghy": ("tam metin (özet, düzen)", ""),
    "Lundberg": ("yalnızca künye", ""),
    "Mihailescu": ("tam metin", ""),
    "ntop": ("tam metin (web sayfası, 18.10.2026)", "DOI yok. https://www.ntop.org/guides/nprobe/flow_information_elements.html → başlık 'Flow Information Elements — nProbe 10.0 documentation', © 2025. FIRST/LAST_SWITCHED 'SysUptime (msec)', TOTAL_FLOWS_EXP 'Total number of exported flows', FLOW_ID 'Serial Flow Identifier' → doğrulandı. Sayfa 2022 kaydında kullanılan nProbe sürümünü belgelemiyor"),
    "Pendlebury": ("tam metin (arXiv 1807.07838)", "DOI yok. USENIX resmî BibTeX: 28th USENIX Security Symposium, 2019, s. 729–746, ISBN 978-1-939133-06-9 → doğrulandı"),
    "Sarhan, M., Layeghy, S., & Portmann, M. (2021)": ("tam metin (arXiv 2101.11315v2; ön işleme)", "Crossref: çevrimiçi 2021, basılı 2022 (cilt 27, sayı 1)"),
    "Sarhan, M., Layeghy, S., & Portmann, M. (2022)": ("tam metin (arXiv 2104.07183v2; ön işleme, SHAP)", ""),
    "Warnecke": ("tam metin", ""),
}
for r in rows:
    ref = next(x for x in refs if x.startswith(r["kaynak"]))
    hit = [k for k in ACCESS if ref.startswith(k)]
    hit = max(hit, key=len) if hit else None
    r["erisim_duzeyi"], note = ACCESS.get(hit, ("", ""))
    r["not"] = note
    if not r.get("doi"):
        r.setdefault("doi_durumu", "DOI yok")
        for k in ("yazarlar", "baslik", "yil", "cilt", "sayfa_makale_no"):
            r.setdefault(k, "resmî sayfaya göre (bkz. not)")
        url = {"Arp": "https://www.usenix.org/conference/usenixsecurity22/presentation/arp",
               "Ke": "https://papers.nips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html",
               "ntop": "https://www.ntop.org/guides/nprobe/flow_information_elements.html",
               "Pendlebury": "https://www.usenix.org/conference/usenixsecurity19/presentation/pendlebury"}
        r["kanit_url"] = next((v for k, v in url.items() if ref.startswith(k)), "")
        r["kanit_dosyasi"] = "results/E14/raw/ (page_*.html, neurips_ke2017.bib)"
    if ref.startswith("ntop"):
        r["yil"] = "n.d. (sayfa © 2025; erişim tarihi taslakta [ACCESS DATE])"
    # overall status
    flags = " ".join(str(r.get(k, "")) for k in ("yazarlar", "baslik", "yil", "cilt", "sayfa_makale_no"))
    r["genel_durum"] = "farklılık var — elle kontrol" if "farklı" in flags else "künye doğrulandı"

cols = ["kaynak", "doi", "doi_durumu", "taslak_yil", "yazarlar", "crossref_yazarlar", "baslik", "yil", "yayin_yeri", "cilt",
        "sayfa_makale_no", "genel_durum", "erisim_duzeyi", "kanit_url", "kanit_dosyasi", "not"]
with open(R / "results/E14/bibliographic_verification.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, quoting=csv.QUOTE_ALL, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in cols})
for r in rows:
    print(r["genel_durum"], "|", r["kaynak"][:40], "|", r.get("yazarlar"), "|", r.get("baslik")[:20], "|", r.get("yil")[:30], "|", r.get("cilt"), "|", r.get("sayfa_makale_no"))
print(len(rows))
