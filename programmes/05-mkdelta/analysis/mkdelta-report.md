# MKDELTA archival research — control system, reported uses, and conflicting statements

## Scope and conclusion

This pass follows the BLUEBIRD/ARTICHOKE and MKULTRA reports. It separates:

1. CIA Reading Room records and their attachments;
2. NARA Church Committee testimony and identification forms;
3. ARRB research material; and
4. NARA catalogue hits that are not, by themselves, MKDELTA documents.

The evidence supports three distinct propositions that should not be collapsed:

* CIA records document a formal MKDELTA control system and a 1960 instruction
  governing defined materials, approvals, returns, and issuance records.
* The 1963 Inspector General report discusses a low rate of reported use and
  summarizes a 1960 Gottlieb report as identifying many harassment-material
  operations and nine operations involving disabling drugs. Those figures are
  summaries in the IG report, not a complete case register.
* A 1975 CIA summary says that the 1952 MKDELTA policy was established in
  anticipation of behavioral drugs but was “never implemented operationally”
  or “never been implemented in fact,” and that no DDO operational records
  existed.

NARA testimony from 1975 reads excerpts from Manila material and discusses
Tokyo and Manila cables, including a quoted “completed MKDELTA operation.”
Those underlying cables and dispatches are not among the source artifacts
retrieved here, and Sidney Gottlieb repeatedly gives limited or no independent
recollection. The testimony is therefore evidence of what was presented to the
committee, not a substitute scan of each cited operational record.

## 1. NARA exact-query count and title dump

The exact quoted NARA search returned:

| Query | Results |
|---|---:|
| `"MKDELTA"` | 7 |

The complete result list, including catalogue access/use fields and digital
object counts, is preserved in
[`mkdelta-nara-title-dump.txt`](mkdelta-nara-title-dump.txt).

The seven catalogue results are:

| NAID | Title | Level | Access | Use | Objects |
|---:|---|---|---|---|---:|
| 609243959 | JFK-R-07-F6 Church Committee Testimony | fileUnit | Unrestricted | Unrestricted | 389 |
| 609243321 | JFK-R-07-F3 Church Committee Testimony | fileUnit | Unrestricted | Unrestricted | 201 |
| 23904151 | Radiation [2] | fileUnit | Restricted - Partly | Restricted - Possibly | 83 |
| 446394277 | CIA-Bad Journalism-Examples of Errors, Falsehoods, etc. [1976-1977] | fileUnit | Restricted - Possibly | Unrestricted | 1 |
| 609243523 | JFK-R-07-F4 Church Committee Testimony | fileUnit | Unrestricted | Unrestricted | 255 |
| 669706668 | Central Intelligence Agency, Research Projects | fileUnit | Restricted - Partly | Unrestricted | 162 |
| 295123624 | Advisory Committee on Human Radiation Experiments: Final Report, October 1995 | item | Unrestricted | Unrestricted | 1 |

Only the F3/F4/F6 testimony and the ARRB Research Projects file are used below
for specific MKDELTA evidence. The other search results are retained as
catalogue leads, not treated as MKDELTA documents merely because the portal
returned them.

## 2. NARA series, catalogue status, and historical release fields

The Church Committee records are in [RG 46, NAID
472752610](https://catalog.archives.gov/id/472752610), not in a CIA archival
series. The child file units currently report `accessRestriction:
Unrestricted` and `useRestriction: Unrestricted`. The identification forms
preserve a different historical layer:

| File | Register object | Testimony identified | Historical fields |
|---|---:|---|---|
| F3 | [609243322](https://catalog.archives.gov/id/609243322) | Sidney Gottlieb testimony, 15 October 1975, 98 pages | `TOP SECRET`; `1A, 1B`; `RELEASED WITH DELETIONS`; last review 15 September 1999 |
| F4 | [609243524](https://catalog.archives.gov/id/609243524) | Sidney Gottlieb testimony, 16 October 1975, 126 pages | `TOP SECRET`; `1A, 1B`; `RELEASED WITH DELETIONS`; last review 15 September 1999 |
| F6 | [609243960](https://catalog.archives.gov/id/609243960) | Sidney Gottlieb testimony, 18 October 1975, 194 pages | `TOP SECRET`; `1A, 1B`; `RELEASED WITH DELETIONS`; last review 15 September 1999 |

Thus, current catalogue use as `Unrestricted` does not mean that the
identification forms describe the historical release as deletion-free.

The underlying testimony PDFs are also catalogued:

* [F3 PDF object 609243522](https://catalog.archives.gov/id/609243522) —
  [direct PDF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03.pdf)
* [F4 PDF object 609243778](https://catalog.archives.gov/id/609243778) —
  [direct PDF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04.pdf)
* [F6 PDF object 609244348](https://catalog.archives.gov/id/609244348) —
  [direct PDF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06.pdf)

## 3. CIA Reading Room records

CIA attachment URLs are retained as the official routes. During this pass the
current attachment routes redirected to the Reading Room home page, so the
local PDFs were downloaded from identified Internet Archive mirrors. Mirror
URLs, local paths, byte counts, and SHA-256 hashes are in
[`source-originals-manifest.tsv`](source-originals-manifest.tsv).

### 3.1 REPORT OF INSPECTION OF MKULTRA — ESDN 06767515

* [CIA record](https://www.cia.gov/readingroom/document/06767515)
* [official indexed attachment](https://www.cia.gov/readingroom/docs/REPORT%20OF%20INSPECTION%20OF%20M%5B15603475%5D.pdf)
* [preserved scan](source-originals/cia/mkdelta/06767515.pdf)

CIA metadata identifies a 46-page `SPECIALCOLLECTION` record in General CIA
Records, `RIPPUB`, original classification `U`, published 26 July 1963 and
released 10 April 2019.

The memorandum defines MKULTRA as the research-and-development phase and
MKDELTA as the DD/P system for controlling the operational employment of the
resulting materials. It says operational use required personal DD/P approval
(PDF p. 1, paragraphs 3–4). This is a CIA inspection report, not a later
secondary description.

The report's later discussion is more nuanced than a simple “used” or “not
used” conclusion:

* It describes delivery of MKULTRA materials into the MKDELTA control system
  and says employment remained an art rather than a scientific procedure
  (PDF p. 15, paragraph 16).
* It says some testing on foreign nationals had been occurring and that
  operational use also served a testing function (PDF p. 17, paragraph 19).
* In summarizing Sidney Gottlieb's 1960 report, it says there had been
  approximately 100 operations over eight years employing harassment
  materials, which were not controlled under the MKDELTA regulation, and nine
  operations employing disabling drugs; two-thirds of the latter involved
  interrogation, and no use of lethal substances was reported (PDF p. 19,
  paragraphs 21–23).
* It says approval of MKDELTA materials was then accomplished within the DD/P
  chain of command (PDF p. 21, paragraph 25).

The “approximately 100” and “nine” figures are the IG's summary of a report
for which the IG says it had no copy in the later 1975 summary. They are not
an accessible list of 109 identified case files.

#### The attached MKDELTA instruction

Appendix material reproduces **Clandestine Services Instruction No. 220-10,
MKDELTA MATERIALS**, dated 22 July 1960. It states that it rescinded the
20 October 1952 instruction/notice (PDF pp. 43–44). The reproduced instruction:

* defines MKDELTA materials as certain chemical and biological materials,
  including K and L tablets, capable of producing behavioral or physiological
  changes;
* excludes materials commonly called harassment materials;
* limits use to official duties that clearly justify it;
* requires written approval of the Deputy Director (Plans) for each issuance;
* requires unused material to be returned to TSD;
* requires a memorandum request routed through TSD to the DD/P; and
* requires the Chief, TSD, to keep issuance records with dates, recipients,
  signatures, and approved requests.

This is direct evidence of a formal control procedure. It does not, by itself,
establish how often the procedure was used in practice.

### 3.2 MKULTRA/MKDELTA — ESDN 00146164

* [CIA record](https://www.cia.gov/readingroom/document/00146164)
* [official indexed attachment](https://www.cia.gov/readingroom/docs/MKULTRA-MKDELTA%5B12885159%5D.pdf)
* [preserved scan](source-originals/cia/mkdelta/00146164.pdf)

This three-page memorandum is headed “Statement from IG Report of 26 July
1963.” It repeats the MKULTRA/MKDELTA distinction, the DD/P approval point,
the statement that MKDELTA was high-risk and low-yield, and the observation
that specific records were scarce (PDF pp. 1–2).

The released three-page scan ends immediately after “below are listed
summaries of actual uses.” It does not enumerate those summaries. The
existence of that sentence is not evidence that every use described elsewhere
has been recovered in this record.

### 3.3 CIA R&D AND TESTING OF BEHAVIORAL DRUGS — ESDN 01434878

* [CIA record](https://www.cia.gov/readingroom/document/01434878)
* [official indexed attachment](https://www.cia.gov/readingroom/docs/cia%20r%26d%20and%20testing%20of%20be%5B15132315%5D.pdf)
* [preserved scan](source-originals/cia/mkdelta/01434878.pdf)
* [high-resolution OCR working pages](ocr-working/01434878/)

CIA metadata identifies a 12-page FOIA record, `RIPPUB`, original
classification `U`, published 5 February 1975 and released 7 August 2017.

The cover memorandum says the ADDO informed the Inspector General that the
DDO instruction on behavioral drugs, MKDELTA, had been established in case
such materials became available but “has never been implemented in fact.” It
also says there were no DDO operational records in that connection (PDF p. 2).
The attached summary repeats the proposition as “never implemented
operationally” after dating the formal policy to 29 October 1952 (PDF p. 4).

The same summary describes ARTICHOKE teams travelling to Europe and East Asia
in the 1950s, but says existing records do not reveal the results (PDF p. 4).
That is a statement about surviving records, not proof that no activity
occurred.

The current indexed body contains a malformed date fragment reading “August
1957.” High-resolution OCR of the scan reads “In August 1951 Project
BLUEBIRD was renamed Project ARTICHOKE” on page 4. This report uses the scan
reading and records the OCR discrepancy rather than treating the search
fragment as authoritative.

### 3.4 (UNTITLED) RE BRIEF DESCRIPTION OF MKDELTA — ESDN 00146152

* [CIA record](https://www.cia.gov/readingroom/document/00146152)
* [official indexed attachment](https://www.cia.gov/readingroom/docs/%28UNTITLED%29%20RE%20%20BRIEF%20DESCRIPTION%20OF%20MKDELTA%5B12884548%5D.pdf)
* [preserved scan](source-originals/cia/mkdelta/00146152.pdf)

The one-page memorandum is dated 17 January 1975. Its scan says that the
cryptonym MKDELTA covered DD/P policy and procedure for the use of
biochemicals in clandestine operations, “being established 20 October 1952,”
and that the portion discussed was funded and handled under MKULTRA.

The same page summarizes the 1963 inspection and later testing history. It is
a retrospective summary, not the 1952 notice or the 1960 CSI itself.

### 3.5 OVERSEAS TESTING AND APPLICATION OF BEHAVIORAL DRUGS WITHOUT ATTACHMENT — ESDN 00146202

* [CIA record](https://www.cia.gov/readingroom/document/00146202)
* [official indexed attachment](https://www.cia.gov/readingroom/docs/OVERSEAS%20TESTING%20AND%20APPL%5B12884614%5D.pdf)
* [preserved scan](source-originals/cia/mkdelta/00146202.pdf)

This one-page memorandum to the Inspector General refers to an Office of
Security memorandum dated 15 September 1975. It says the available file
information reflected only a few specific instances in which drugs were used
overseas, and expressly cautions that those cases did not constitute a full
itemization of all overseas cases. It further says that Medical Services and
Technical Services might hold more detailed information, while Office of
Security files showed little involvement after the early 1950s.

This is important negative evidence about the completeness of the reviewed
Office of Security files, not a claim that no overseas use existed.

### 3.6 Supplemental CIA summary — ESDN 00146197

* [CIA record](https://www.cia.gov/readingroom/document/00146197)
* [official indexed attachment](https://www.cia.gov/readingroom/docs/%28ESTIMATED%20PUB%20DATE%29%20SUMMARY%20OF%20INSPECTOR%20GENERAL%20REPORT%20OF%20INSPECTION%20OF%20MKULTRA%5B12888376%5D.pdf)
* [preserved scan](source-originals/cia/mkdelta/00146197.pdf)

The title identifies this as a summary of the Inspector General report. Its
scan describes harassment agents, disabling agents, and drugs used with
psychological techniques in recruitment, countermeasures, and interrogation,
with the latter categories tightly controlled under CSI No. 220-10. It adds
that operational controls needed strengthening. Because the short scan is a
summary rather than the full IG report, it is used only as corroboration of
the category distinctions.

## 4. NARA testimony: the cited operational leads

The frame-level citations below are direct NARA TIFF objects. The quotations
and paraphrases are based on NARA's extracted text; the linked TIFF is the
authority because the OCR contains transcription errors. The cited cables,
dispatches, and memoranda are underlying records referred to during testimony,
not the TIFFs themselves.

### 4.1 Formal-control references

* [F3 object 609243428, printed testimony p. 50](https://catalog.archives.gov/id/609243428) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0107.tif).
  Maxwell describes CSI 220-10 as referring to MKDELTA materials, including
  K and L tablets, and says it replaced DD/P Notice 220-1 dated 20 October
  1952. He says this suggested that DD/P considered such material available,
  while also qualifying that it did not necessarily show operational use.
  Gottlieb responds that many requests for this sort of capability were
  answered negatively.

* [F6 object 609244116, printed testimony p. 76](https://catalog.archives.gov/id/609244116) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0157.tif).
  The examination discusses a 1962 Manila cable using “technical
  interrogation” and a Tokyo cable dated 18 May with MKDELTA in its routing
  designation. Gottlieb says “technical interrogation” could also refer to
  an ARTICHOKE interrogation and points to the CSI for an accurate definition.

* [F6 object 609244118, printed testimony p. 77](https://catalog.archives.gov/id/609244118) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0159.tif).
  The frame reads the definition of MKDELTA materials and discusses a 25 May
  1962 Manila cable indicating that materials were ordered from Tokyo before a
  departure. Gottlieb says he cannot recollect whether materials would have
  been available outside headquarters.

### 4.2 Philippines and reported operations

* [F4 object 609243736, printed testimony p. 104](https://catalog.archives.gov/id/609243736) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/472752610-058-04_0213.tif).
  Maxwell refers to a 15 November 1962 memorandum for the record that
  allegedly described three sets of MKDELTA interrogations in the
  Philippines, including one in 1953, and asks Gottlieb to recall a 1953
  Manila request. This frame records the question and the beginning of the
  answer; it is not the memorandum itself.

* [F6 object 609244124, printed testimony p. 80](https://catalog.archives.gov/id/609244124) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0165.tif).
  Maxwell reads an excerpt from a dispatch from the Chief of Station, Manila,
  to the Chief, Far East. The excerpt calls an “other completed MKDELTA
  operation” a success because it induced a paranoid reaction in the presence
  of an unwitting psychiatrist, while saying the operation brought existing
  symptoms to the surface rather than causing them. The dispatch itself is
  not in this citation set.

* [F6 object 609244128, printed testimony p. 82](https://catalog.archives.gov/id/609244128) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0169.tif).
  Maxwell reads from a report that distinguished “many” operations using
  harassment materials, which were not controlled under MKDELTA, from only
  “few” operations using disabling drugs, two-thirds of the latter involving
  interrogation, with no use of local substances reported. Gottlieb says he
  cannot recall a specific operation using disabling drugs.

* [F6 object 609244130, printed testimony p. 83](https://catalog.archives.gov/id/609244130) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0171.tif).
  Gottlieb says the terminology is confused and that he would assume
  “MKDELTA interrogation” meant the P-1/A-2 interrogation under discussion. He
  has no independent recollection of other operations and cannot connect
  specific harassment agents to specific cases.

* [F6 object 609244132, printed testimony p. 84](https://catalog.archives.gov/id/609244132) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0173.tif).
  Asked whether material sent to Africa or the Congo might have fit the
  MKDELTA procedures, Gottlieb says he might have considered it but has no
  specific recollection. He cannot recall other preexisting operations that
  fit the disabling-drug category.

* [F6 object 609244138, printed testimony p. 87](https://catalog.archives.gov/id/609244138) —
  [TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0179.tif).
  Gottlieb recalls that an interrogation was considered successful or helpful
  in at least one case, but cannot say whether it involved one or two
  instances, whether TSD participated in the interrogation, or what the
  technical results were.

The frame evidence therefore establishes that the committee examined named
underlying records and that an operational vocabulary was used. It does not
make the quoted cables, dispatch, or memorandum independently retrievable
primary documents in this report.

## 5. ARRB research material

* [NAID 669706668 — Central Intelligence Agency, Research Projects](https://catalog.archives.gov/id/669706668)
* [object 669706819, frame 151](https://catalog.archives.gov/id/669706819)
* [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0151.tif)

The ARRB staff memorandum says that MKDELTA was created to control the use of
MKULTRA experiments abroad. This is a later research synthesis and citation
lead, not the original CIA policy or an operational record. The file unit
currently reports `useRestriction: Unrestricted` but `accessRestriction:
Restricted - Partly` because of FOIA (b)(6) information.

## 6. The date discrepancy and the “never implemented” statement

The records preserve two different dates:

| Source | Date presented | What it says |
|---|---|---|
| CSI 220-10 reproduced in CIA IG record 06767515, and F3 frame 609243428 | 20 October 1952 | CSI 220-10 is described as replacing/rescinding DD/P Notice 220-1 |
| CIA summary 01434878 | 29 October 1952 | A formal MKDELTA policy was established by the DD/P |

The one-page CIA summary 00146152 also reads 20 October 1952. The present
record set does not establish whether these dates refer to different notices,
different stages of the same policy, or an error in one retrospective
summary. The discrepancy is preserved rather than resolved by inference.

Likewise, “formal policy,” “control instruction,” “reported operations,” and
“implemented operationally” are not interchangeable findings. The 1960
instruction proves a written control procedure. The 1963 IG report summarizes
reported use and describes a DD/P approval chain. The 1975 CIA summary says
the MKDELTA policy was never implemented in fact and that no DDO operational
records existed. The NARA testimony records references to specific overseas
material but also records uncertainty and missing underlying files. These
claims must remain side by side.

## 7. Source preservation and limitations

The original CIA PDFs and cited NARA TIFFs are preserved under
[`source-originals/`](source-originals/), with direct URLs and SHA-256 values
in [`source-originals-manifest.tsv`](source-originals-manifest.tsv). CIA
mirror downloads are identified as mirror artifacts; official CIA record and
attachment URLs are not silently replaced. NARA OCR JSON is retained
separately from the original TIFF images.

The full NARA OCR batch contains 1,007 saved object responses. For the four
scanned batches used in the broader project, the MKDELTA OCR index reports
23 term occurrences across 12 TIFF frames: F3 `1 / 1`, F4 `2 / 1`, F6
`19 / 9`, and ARRB Research Projects `1 / 1`. These are OCR coverage counts,
not counts of documents or operations; null OCR does not establish absence.

The preserved DoD PDF was not used as independent MKDELTA evidence here. Its
official endpoint returned HTTP 403, so it remains documented as a separately
identified mirror artifact for the later DoD/MKNAOMI pass.

## Working files

* [`mkdelta-nara-title-dump.txt`](mkdelta-nara-title-dump.txt)
* [`nara-ocr-hit-index.tsv`](nara-ocr-hit-index.tsv)
* [`source-originals-manifest.tsv`](source-originals-manifest.tsv)
* [`working-text/`](working-text/)
* [`ocr-working/01434878/`](ocr-working/01434878/)
