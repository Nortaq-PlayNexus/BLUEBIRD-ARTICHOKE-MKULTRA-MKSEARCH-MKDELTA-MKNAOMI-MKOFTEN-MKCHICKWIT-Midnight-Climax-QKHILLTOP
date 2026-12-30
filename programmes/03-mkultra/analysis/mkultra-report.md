# MKULTRA archival research — first report

## Scope and conclusion

This pass establishes a citation chain from the 1977 Senate hearing, through
NARA's Church Committee testimony and ARRB research files, to official CIA
Reading Room records. It does **not** treat every NARA search hit as an
MKULTRA document, and it does not infer contents from a title.

The strongest accessible primary public source is the CIA-hosted copy of the
3 August 1977 Senate hearing:

* [Project MKULTRA, The CIA's Program of Research in Behavioral
  Modification (PDF)](https://www.cia.gov/library/abbottabad-compound/9D/9D9A27BD7241E2074EAF81C7FC2C86CF_MK.Ultra_Senate.Hearings.pdf)

In its prepared statement and testimony, CIA Director Stansfield Turner
describes MKULTRA as an umbrella project conducted from 1953–1964, reports
seven recovered boxes, distinguishes 149 numbered subprojects from 33
additional subprojects, and says the recovered folders were principally
finance records rather than operational/status files. The same record states
that many files had been destroyed in 1973 and that detailed planning and
approval records were not routinely maintained. These are statements in a
1977 hearing, not a claim that the surviving collection is complete.

## 1. NARA exact-query counts

Counts below are NARA portal result counts for the quoted query shown. They
are **record-result counts**, not counts of program documents or clean
full-text hits.

| Exact query | NARA results |
|---|---:|
| `"MKULTRA"` | 55 |
| `"PROJECT MKULTRA"` | 6 |
| `"MK-ULTRA"` | 17 |
| `"PROJECT ARTICHOKE"` | 6 |
| `"PROJECT BLUEBIRD"` | 7 |
| `"MKDELTA"` | 7 |
| `"MKNAOMI"` | 7 |
| `"MKSEARCH"` | 4 |
| `"MKOFTEN"` | 0 |
| `"MKCHICKWIT"` | 0 |
| `"PROJECT CHATTER"` | 6 |

`"PROJECT CHATTER"` is polluted: the returned titles include county/number
records whose OCR contains ordinary “chatter.” It is not evidence of six
CHATTER program records. Unquoted/hyphenated searches produce severe
false-hit inflation and are not used as program counts.

The complete page-enumerated title dump, including NAID, title, description
level, access/use flags, and digital-object count, is:

* [`nara-exact-title-dump.txt`](nara-exact-title-dump.txt)

## 2. NARA structure and restriction status

The Church Committee material is in RG 46, not a CIA archival series:

* [NAID 472752610 — Church Committee series](https://catalog.archives.gov/id/472752610)
* [NAID 375 — Records of the U.S. Senate](https://catalog.archives.gov/id/375)

The series description is `Restricted - Possibly` for access and use. Its
digitized child file units below each report `useRestriction: Unrestricted`
and `accessRestriction: Unrestricted` in the NARA catalogue. The child
objects are testimony scans and associated identification sheets; they are
not automatically the CIA's surviving MKULTRA project files.

| File unit | NAID | Digital objects | Direct catalogue |
|---|---:|---:|---|
| F1 Church Committee Testimony | 609242837 | 345 | [catalogue](https://catalog.archives.gov/id/609242837) |
| F2 Church Committee Testimony | 609243183 | 137 | [catalogue](https://catalog.archives.gov/id/609243183) |
| F3 Church Committee Testimony | 609243321 | 201 | [catalogue](https://catalog.archives.gov/id/609243321) |
| F4 Church Committee Testimony | 609243523 | 255 | [catalogue](https://catalog.archives.gov/id/609243523) |
| F5 Church Committee Testimony | 609243779 | 179 | [catalogue](https://catalog.archives.gov/id/609243779) |
| F6 Church Committee Testimony | 609243959 | 389 | [catalogue](https://catalog.archives.gov/id/609243959) |
| F7 Church Committee Testimony | 609244349 | 109 | [catalogue](https://catalog.archives.gov/id/609244349) |

### F3/F4/F6 testimony PDFs

These are the underlying digitized testimony files, not just the first-page
identification forms:

* [F3 PDF catalogue object 609243522](https://catalog.archives.gov/id/609243522) /
  [direct PDF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03.pdf)
* [F4 PDF catalogue object 609243778](https://catalog.archives.gov/id/609243778) /
  [direct PDF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04.pdf)
* [F6 PDF catalogue object 609244348](https://catalog.archives.gov/id/609244348) /
  [direct PDF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06.pdf)

## 3. Register/identification forms versus testimony

The first frame in each of F3, F4, and F6 is a separate `JFK ASSASSINATION
SYSTEM IDENTIFICATION FORM`. It identifies the testimony and gives its
release history; it is not the testimony itself.

| File | Register object | Register data transcribed from OCR | Direct image |
|---|---:|---|---|
| F3 | 609243322 | `REPORT: TESTIMONY OF SIDNEY GOTTLIEB`; 10/15/75; 98 pages; `TOP SECRET`; restrictions `1A, 1B`; `RELEASED WITH DELETIONS`; last review 09/15/99; comment `JFK-R-07:F3` | [catalogue object](https://catalog.archives.gov/id/609243322) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0001.tif) |
| F4 | 609243524 | `REPORT: TESTIMONY OF SIDNEY GOTTLIEB`; 10/16/75; 126 pages; `TOP SECRET`; restrictions `1A, 1B`; `RELEASED WITH DELETIONS`; last review 09/15/99; comment `JFK-R-07:F4` | [catalogue object](https://catalog.archives.gov/id/609243524) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04_0001.tif) |
| F6 | 609243960 | `REPORT: TESTIMONY OF SIDNEY GOTTLIEB`; 10/18/75; 194 pages; `TOP SECRET`; restrictions `1A, 1B`; `RELEASED WITH DELETIONS`; last review 09/15/99; comment `JFK-R-07:F6` | [catalogue object](https://catalog.archives.gov/id/609243960) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0001.tif) |

Thus, “NARA use unrestricted” and “released with deletions” describe
different layers: the current catalogue use flag versus the historical
identification/release record. The register fields should not be silently
converted into a claim that every underlying page is unredacted.

## 4. Frame-level testimony citations

The quotations below are OCR transcriptions from individual TIFF frames.
OCR has obvious errors in places; the linked image is the authority. The
speaker and evidentiary status matter: several lines are a staff question,
a quotation from another document, or a witness's recollection rather than
an independent CIA project file.

| Evidence | What the frame says | Qualification |
|---|---|---|
| F3, frame 67, object 609243388 | “The dominant CIA program began, to the best of my knowledge, under Project BLUEBIRD, and it changed names to Project ARTICHOKE.” [catalogue](https://catalog.archives.gov/id/609243388) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0067.tif) | Opening testimony/examination language; “to the best of my knowledge” is part of the record. |
| F3, frame 75, object 609243396 | Maxwell explains the distinction as whether the material was prior to fall 1951 and says it was renamed because fewer people knew the BLUEBIRD cryptonym. [catalogue](https://catalog.archives.gov/id/609243396) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0075.tif) | Testimony, not an independent contemporaneous program file. |
| F3, frame 107, object 609243428 | A CSI issuance is described as referring to “MKDELTA materials” and “certain chemical and biological materials (including K and L tablets) capable of producing human behavior or physiological changes.” [catalogue](https://catalog.archives.gov/id/609243428) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0107.tif) | The frame records a staff member's description of a cited issuance; locate the issuance itself before treating it as primary evidence. |
| F3, frame 155, object 609243476 | Gottlieb refers to vulnerability studies received from DOD/SOD and “a file labeled MKNAOMI,” while saying CIA was a recipient of the work. [catalogue](https://catalog.archives.gov/id/609243476) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0155.tif) | Witness testimony about the relationship; not a MKNAOMI project file. |
| F4, frame 57, object 609243580 | The question asks about research “under either MKULTRA or any other TSS research program,” in a discussion of contracted and operational testing. [catalogue](https://catalog.archives.gov/id/609243580) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04_0057.tif) | The frame contains a question and answer; it does not by itself establish a particular operation. |
| F4, frame 213, object 609243736 | Maxwell refers to a memorandum describing three sets of MKDELTA interrogations in the Philippines, including one in 1953. [catalogue](https://catalog.archives.gov/id/609243736) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04_0213.tif) | This is a reference to a memorandum during questioning; the memorandum itself still needs to be cited. |
| F6, frame 139, object 609244098 | Gottlieb says his remarks include both the “MKNAOMI series” and work funded through MKULTRA. [catalogue](https://catalog.archives.gov/id/609244098) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0139.tif) | Testimony; the wording does not make every MKNAOMI activity an MKULTRA subproject. |
| F6, frame 157, object 609244116 | The testimony discusses a cable with the routing designation MKDELTA and whether “technical interrogation” could refer to an ARTICHOKE interrogation. [catalogue](https://catalog.archives.gov/id/609244116) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0157.tif) | A witness's interpretation of a cable; cite the cable separately. |
| F6, frame 165, object 609244124 | The record reads into evidence a Manila dispatch describing a completed MKDELTA operation involving an unwitting psychiatrist. [catalogue](https://catalog.archives.gov/id/609244124) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0165.tif) | This is a quotation from a dispatch read during testimony, not the dispatch's scan. |
| F6, frame 231, object 609244190 | Maxwell says the evidence indicated annual DCI/DDP briefings on MKULTRA; Gottlieb says he does not specifically recall organizing them. [catalogue](https://catalog.archives.gov/id/609244190) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0231.tif) | Mixed staff assertion and witness response. |
| F6, frame 375, object 609244334 | Gottlieb states that the Bureau of Narcotics project was submitted through the DDP chain for annual approval of project MKULTRA. [catalogue](https://catalog.archives.gov/id/609244334) · [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0375.tif) | Testimony; the referenced approval record is not in this citation. |

The complete machine-generated index of every matching TIFF frame, with
per-frame term counts, OCR context, catalogue link, and direct media URL is:

* [`nara-ocr-hit-index.tsv`](nara-ocr-hit-index.tsv)

The index contains 103 matching TIFF frames: F3 30, F4 22, F6 42, and the
ARRB Research Projects file 9. The three NARA PDFs were excluded from those
counts because their OCR duplicates the TIFF-frame text.

### OCR-bearing frame counts

The notation `occurrences / frames` counts exact case-insensitive term
matches in TIFF OCR, excluding the three duplicate PDFs.

| NARA file | TIFFs | null OCR | MKULTRA | ARTICHOKE | BLUEBIRD | MKDELTA | MKNAOMI |
|---|---:|---:|---:|---:|---:|---:|---:|
| F3, NAID 609243321 | 200 | 46 | 2 / 2 | 55 / 26 | 7 / 3 | 1 / 1 | 2 / 2 |
| F4, NAID 609243523 | 254 | 50 | 1 / 1 | 49 / 21 | 0 / 0 | 2 / 1 | 0 / 0 |
| F6, NAID 609243959 | 388 | 113 | 27 / 21 | 16 / 12 | 0 / 0 | 19 / 9 | 4 / 3 |
| ARRB Research Projects, NAID 669706668 | 162 | 73 | 45 / 9 | 3 / 1 | 7 / 2 | 1 / 1 | 1 / 1 |
| **Total** | **1,004** | **282** | **75 / 33** | **123 / 60** | **14 / 5** | **23 / 12** | **7 / 6** |

`MK-ULTRA`, `MKOFTEN`, `MKCHICKWIT`, `MKSEARCH`, and `CHATTER` produced no
matches in these four OCR batches. That result is a coverage statement, not
a claim that the programs or terms do not occur elsewhere in NARA.

## 5. ARRB material: related research/finding-aid records

These records are in RG 541, the Assassination Records Review Board, and
should not be represented as the CIA's original MKULTRA files.

### Research Projects

* [NAID 669706668 — Central Intelligence Agency, Research Projects](https://catalog.archives.gov/id/669706668)
  * 162 digitized TIFF objects
  * access: `Restricted - Partly`
  * specific access restriction: FOIA (b)(6) personal information
  * use: `Unrestricted`
  * parent series: files of Mary S. McAuliffe

The representative material is an ARRB staff memorandum dated 26 October
1995 from Manuel E. Legaspi and Robert J. Skwirot to Jeremy Gunn, subject
“MKULTRA.” Its history section says that MKULTRA grew from BLUEBIRD, later
ARTICHOKE, and that a 1953 proposal led to MKULTRA. The next page discusses
MKDELTA as a procedure associated with use of MKULTRA experiments abroad.
Those statements are useful leads and a finding-aid/research synthesis, not
the original 1953 CIA proposal.

Direct frames:

* [object 669706817, frame 149](https://catalog.archives.gov/id/669706817) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0149.tif)
* [object 669706819, frame 151](https://catalog.archives.gov/id/669706819) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0151.tif)
* [object 669706821, frame 153](https://catalog.archives.gov/id/669706821) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0153.tif)
* [object 669706827, frame 159](https://catalog.archives.gov/id/669706827) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0159.tif)

The last frame is especially important methodologically: the ARRB memo says
the record is fragmentary after destruction and that possible assassination
links cannot be established with certainty. It is a caution against turning
an ARRB lead into a factual finding.

### Records Search

* [NAID 669706324 — Central Intelligence Agency, Records Search](https://catalog.archives.gov/id/669706324)
  * 318 digitized objects
  * access: `Restricted - Partly` (FOIA (b)(6) personal information)
  * use: `Unrestricted`

This is a search/research file, not automatically an original CIA project
record. It was identified but not included in the 1,007-object OCR batch for
this report.

## 6. Catalogue-only NARA MKULTRA entries

These are file-unit descriptions with no digital objects in the NARA record.
Their `useRestriction` is `Unrestricted`, but their access status is
`Restricted - Possibly`; the catalogue alone does not provide the underlying
papers.

| NAID | Title | Context | Direct record | NARA folder-title list |
|---:|---|---|---|---|
| 835400 | MKULTRA | Files of Robert J. (Bob) Skwirot | [record](https://catalog.archives.gov/id/835400) | [Skwirot files](https://www.archives.gov/research/jfk/review-board/skwirot-files.html) |
| 835723 | MKULTRA | Files of T. Jeremy Gunn | [record](https://catalog.archives.gov/id/835723) | [Gunn files](https://www.archives.gov/research/jfk/review-board/gunn-files.html) |
| 833702 | MKULTRA | Memorandums, correspondence, reports, and notes of Manuel Legaspi | [record](https://catalog.archives.gov/id/833702) | [Legaspi files](https://www.archives.gov/research/jfk/review-board/legaspi-files.html) |
| 823421 | MKULTRA | Files of K. Michelle Combs | [record](https://catalog.archives.gov/id/823421) | [Combs files](https://www.archives.gov/research/jfk/review-board/combs-files.html) |

The folder-title lists establish that an MKULTRA-named folder exists in
those staff files; they do not establish what every folder contains.

## 7. CIA Reading Room chain

CIA material should be searched primarily in the CIA Reading Room/CREST
portal. The following official indexed records are useful complements to
the NARA testimony, but their record type must be retained.

| CIA record | Type/status | Link |
|---|---|---|
| `PROJECT MK-ULTRA`, ESDN 06760269 | FOIA; RIPPUB; original classification U; 8 pages; CIA Intellipedia overview rather than a 1950s project file | [record](https://www.cia.gov/readingroom/document/06760269) · [indexed attachment](https://www.cia.gov/readingroom/docs/project%20mk-ultra%5B15545700%5D.pdf) |
| `PROJECT BLUEBIRD/ARTICHOKE`, ESDN 01434879 | FOIA; RIPPUB; original U; 5 pages | [record](https://www.cia.gov/readingroom/document/01434879) |
| `CIA R&D AND TESTING OF BEHAVIORAL DRUGS`, ESDN 01434878 | FOIA; RIPPUB; original U; 12 pages; indexed text includes `MKDELTA/MKULTRA/MKSEARCH` | [record](https://www.cia.gov/readingroom/document/01434878) |
| `DESCRIPTION OF NEWLY DISCOVERED PROJECT ARTICHOKE/BLUEBIRD MATERIALS` | CIA-released descriptive document; says the collection consists of two boxes of personality files, many later of interest to MKULTRA | [official PDF](https://www.cia.gov/readingroom/docs/CIA-RDP81-00261R000300050005-3.pdf) |
| `PROJECT MKULTRA, SUBPROJECT 1` | CREST; RIPPUB; original C; 1 page | [record](https://www.cia.gov/readingroom/document/cia-rdp78-04913a000100030103-8) |
| `MKULTRA SUBPROJECT 47` | Special collection; RIPPUB; original U; 202 pages; title describes 100 documents with publication dates from 1955-03-04 to 1964-03-25 | [record](https://www.cia.gov/readingroom/document/00017445) |

At the time of this pass, several CIA document routes redirected to the
Reading Room home page even though the official indexed pages and attachment
URLs remained available in search results. This is a portal-access issue,
not evidence that the documents are absent or unread.

## 8. 1977 Senate citation chain

The CIA-hosted hearing provides the clearest public baseline:

1. **Programme scope:** Turner calls MKULTRA a closely held CIA project
   conducted from 1953–1964 and an umbrella project for subprojects on drugs
   and behavioral modification (prepared statement, PDF pp. 10–11; testimony,
   PDF pp. 18–19).
2. **Record destruction/limits:** the statement says files were believed
   destroyed in 1973 and quotes the 1963 Inspector General report: “Present
   practice is to maintain no records of the planning and approval of test
   programs” (prepared statement, PDF pp. 10–11).
3. **Recovered material:** the seven boxes were located in retired records
   after the Budget and Fiscal Section's holdings had not been searched in
   1975; the bulk consisted of approvals, vouchers, and accountings, with
   little operational/status material (prepared statement, PDF pp. 11–12;
   testimony, PDF pp. 19–20).
4. **Counts:** the hearing identifies 149 numbered MKULTRA subprojects, two
   boxes of miscellaneous MKULTRA papers, and 33 additional subprojects
   previously funded under MKULTRA but unrelated to behavioral modification,
   drugs, toxins, or closely related matters (prepared statement, PDF
   pp. 12–13; testimony, PDF pp. 20–21).
5. **Associated programs:** the testimony explicitly places MKNAOMI in the
   discussion of Fort Detrick/Army support and identifies 185 non-government
   researchers/assistants and 80 institutions in the recovered material
   (prepared statement, PDF pp. 13–15; testimony, PDF pp. 21–22).

The hearing itself therefore supports a limited, documented conclusion:
surviving records describe a large umbrella program and related activities,
but the recovered boxes are not a complete operational archive.

## 9. OCR coverage and unread/restriction notes

The saved NARA OCR batch contains 1,007 object responses:

* F3: 200 TIFF frames plus one PDF
* F4: 254 TIFF frames plus one PDF
* F6: 388 TIFF frames plus one PDF
* ARRB Research Projects: 162 TIFF frames

All 1,007 requests completed and were saved. NARA returned
`extractedText: null` for 282 TIFF frames (F3 46, F4 50, F6 113, ARRB 73).
A term's absence from the OCR index is therefore not proof that the image
contains no such term. The direct TIFF links remain the verification route.

The OCR aggregation was corrected to treat null extracted text as empty
text; the cached JSON responses were not refetched.

## Working files

* [`fetch_ocr.py`](fetch_ocr.py) — batch retrieval and null-safe aggregation
* [`nara-exact-title-dump.txt`](nara-exact-title-dump.txt) — complete quoted-query title dump
* [`nara-ocr-hit-index.tsv`](nara-ocr-hit-index.tsv) — all matching TIFF frames and contexts
* [`nara-ocr/hits.txt`](nara-ocr/hits.txt) — compact hit/context output
* [`cia-senate-mkultra.txt`](cia-senate-mkultra.txt) — local text extraction of the CIA-hosted hearing
