# Itegeko Nshingiro rya Repuburika y'Uburundi ryo ku wa 7 Ruheshi 2018 (Kirundi)

Language: Kirundi (rn). The Kirundi column of the promulgated text of the Constitution of the Republic of Burundi (referendum of 17 May 2018, promulgated 7 June 2018, in force from promulgation, Article 292), the same text as the French version in the parent folder (`constitution/`).

Source: promulgated bilingual scan (59 pages, French left column, Kirundi right column) published by the Presidency of the Republic, <https://www.presidence.gov.bi/wp-content/uploads/2018/07/constitution-promulguee-le-7-juin-2018.pdf>, retrieved 2026-12-11, sha256 `d47a7b4e0c18f3e67f814ede8688cd5a2d6fc11ab57fe2e2c34afa4e673e06f8`. The scan has no text layer; the Kirundi column was read by OCR on this machine (Tesseract with the English and French models, no Kirundi model exists; no language data was installed).

Checked against: the bilingual referendum draft published by the electoral commission (it has a text layer), <https://www.arib.info/ceni_burundi_projet_de_constitution_de_2018.pdf>, sha256 `47efcf8c116c88f8bbe98f90c772b5830b8fe09c1aec828a7db31d4eac4e7eac`, and a second OCR pass of the scan with a different page segmentation.

One file per provision, same numbering as the French version: `preambule.md` (the promulgation visas and the preamble) and `article-001.md` to `article-292.md` (Ingingo ya N). The article set equals the French one: 292 of 292. Headings of titles and chapters are not reproduced (the French version does not hold them either).

How the text was made, and how far it is checked:
- 11,512 words of the OCR text agree with the Kirundi text of the referendum draft after alignment (misreadings such as `1zo`, `rirn`, `tyo` are replaced by the draft's word); 260 of 292 articles are confirmed this way word for word.
- The other 32 articles contain words (169 in all) that the draft does not carry in the same place, mostly because the draft's wording or order differs from the promulgated scan; they are kept as the scan reads them and every such run was found again by the second OCR pass, except stray marks that were removed (`oh`, `db`, `hb`, `ve`, `rise`). The articles are 10, 12, 18, 72, 84, 86, 96, 112, 116, 121, 145, 154, 161, 164, 168, 169, 193, 196, 199, 208, 213, 214, 220, 232, 243, 247, 272, 275, 279, 280, 281 and 292.
- In Article 247 and Article 275 the scan reads `abenegihugu` where the draft has `abanyagihugu`; the scan's reading is kept. In Article 121 the order of some words differs from the draft; the scan's order is kept.
- Words the OCR read as one (`ruh` and `onyanganda` in Article 280) were put together by hand.
- The signature block of the scan (place, date, signatories) after Article 292 is not reproduced; its date could not be read with confidence.
- Paragraph breaks follow the vertical gaps and list markers of the scan; where several list items are set on consecutive lines of the scan they may share one paragraph.
- Some OCR spacing and apostrophe forms (for example `y’ Ubucamanza`) follow the scan where the draft could not be aligned.

Reproduce: `python -X utf8 tools/constitution/append_rn.py` (needs `pypdf`, `pdftotext` and Tesseract with the `eng` and `fra` models).
