# MKNAOMI archival research — Fort Detrick, records, and conflicting evidence

## Scope and conclusion

This report follows the MKULTRA, BLUEBIRD/ARTICHOKE, and MKDELTA passes. It
keeps four kinds of evidence separate:

1. CIA Reading Room/CREST records and later CIA investigative memoranda;
2. the 1977 Senate hearing and its appendix, which summarize earlier records;
3. Department of Defense records summarizing a 1977 records search;
4. NARA Church Committee testimony and ARRB research material.

The accessible record supports a cautious conclusion. CIA records describe a
long-running CIA/Army relationship centered at Fort Detrick and a MKNAOMI
capability involving research, stockpiles, delivery systems, testing, and
technical support in biological and chemical warfare. The 1977 Senate hearing
attributes to MKNAOMI work on agents, delivery systems, animals, and crops.
The DoD memorandum independently describes MKNAOMI as a primarily CIA project
with possible military involvement.

The same evidence does **not** provide a continuous MKNAOMI operational file.
The CIA Inspector General's 1975 summary says that two MKNAOMI files existed
but did not give a detailed history and reports a longstanding practice of
keeping little or no paper. Interview memoranda record conflicting
recollections about operational availability and requirements. NARA testimony
records discussion of SOD vulnerability studies, treated darts, Fort Detrick
requests, and possible logs, but also records Sidney Gottlieb's lack of
recollection. The cited testimony is not the underlying MKNAOMI file.

Accordingly, this report distinguishes:

* a documented capability and institutional relationship;
* purposes and activities reported in later hearings and CIA summaries;
* interview recollections and staff assertions;
* specific underlying records that were read into testimony but were not
  retrieved here; and
* catalogue hits that are not MKNAOMI project records.

It does not infer contents from a title, treat a later summary as the
underlying 1967 memorandum, or claim that records were hidden merely because
the surviving record is incomplete.

## 1. NARA exact-query count and title dump

The exact quoted NARA search returned:

| Query | Results |
|---|---:|
| `"MKNAOMI"` | 7 |

The complete result list, including title, description level, current access
and use fields, and digital-object counts, is preserved in
[`mknaomi-nara-title-dump.txt`](mknaomi-nara-title-dump.txt).

The seven catalogue results are:

| NAID | Title | Level | Current access | Current use | Objects |
|---:|---|---|---|---|---:|
| 609243321 | JFK-R-07-F3 Church Committee Testimony | fileUnit | Unrestricted | Unrestricted | 201 |
| 7283033 | Summer 1978: 7-78-1: The Myth of the Rogue Elephant Interred, by John Waller | fileUnit | Unrestricted | Unrestricted | 8 |
| 7283967 | Summer 1978: 19-52-1: The Myth of the rogue Elephant Interred, by John Waller | fileUnit | Unrestricted | Unrestricted | 9 |
| 609243959 | JFK-R-07-F6 Church Committee Testimony | fileUnit | Unrestricted | Unrestricted | 389 |
| 7564941 | Various newspaper and magazine clippings ... | fileUnit | Unrestricted | Restricted - Possibly | 386 |
| 669706668 | Central Intelligence Agency, Research Projects | fileUnit | Restricted - Partly | Unrestricted | 162 |
| 74887465 | Email Database of the Assassination Records Review Board | fileUnit | Restricted - Partly | Unrestricted | 46 |

The exact query therefore returned two Church Committee testimony file units,
one ARRB research file, and four other catalogue leads. It did not return
seven MKNAOMI project files. The Waller articles, clipping file, and email
database are retained as search results, not used as proof of MKNAOMI
activity.

### Current catalogue status versus historical release fields

The F3 and F6 file units currently report `accessRestriction: Unrestricted`
and `useRestriction: Unrestricted`. Their identification forms preserve a
different historical layer:

| File | Register object | Historical fields |
|---|---:|---|
| F3 | [609243322](https://catalog.archives.gov/id/609243322) | `TOP SECRET`; `1A, 1B`; `RELEASED WITH DELETIONS`; last review 15 September 1999 |
| F6 | [609243960](https://catalog.archives.gov/id/609243960) | `TOP SECRET`; `1A, 1B`; `RELEASED WITH DELETIONS`; last review 15 September 1999 |

The ARRB Research Projects file [669706668](https://catalog.archives.gov/id/669706668)
currently reports `useRestriction: Unrestricted` but
`accessRestriction: Restricted - Partly`, with a FOIA (b)(6) personal
information restriction. Current use as `Unrestricted` is not a statement
that the historical testimony release was deletion-free.

## 2. Preserved source artifacts

The original scans, direct URLs, byte counts, and SHA-256 hashes are in
[`source-originals-manifest.tsv`](source-originals-manifest.tsv). The CIA
mirror scans are identified as mirrors; the official CIA record URLs remain
in the manifest and in the links below. The NARA TIFFs were downloaded from
NARA's media endpoints.

### CIA Reading Room records

The following CIA records are preserved under
[`source-originals/cia/mknaomi/`](source-originals/cia/mknaomi/):

| CIA record | Record type | Local scan |
|---|---|---|
| [00146162 — CIA Activities at Fort Detrick, Frederick, Maryland](https://www.cia.gov/readingroom/document/00146162) | 20 May 1975 CIA Inspector General memorandum | [`00146162.pdf`](source-originals/cia/mknaomi/00146162.pdf) |
| [00146120 — Destruction of Records on Drugs and Toxins](https://www.cia.gov/readingroom/document/00146120) | 20 October 1975 CIA Inspector General memorandum | [`00146120.pdf`](source-originals/cia/mknaomi/00146120.pdf) |
| [00146143 — Discussions of MKNAOMI with (Deleted)](https://www.cia.gov/readingroom/document/00146143) | 1975 memorandum recording an interview | [`00146143.pdf`](source-originals/cia/mknaomi/00146143.pdf) |
| [00146172 — Discussions with (Deleted) on MKNAOMI](https://www.cia.gov/readingroom/document/00146172) | 1975 memorandum recording an interview | [`00146172.pdf`](source-originals/cia/mknaomi/00146172.pdf) |
| [00146181 — Discussion with (Deleted) on MKNAOMI](https://www.cia.gov/readingroom/document/00146181) | 1975 memorandum recording an interview | [`00146181.pdf`](source-originals/cia/mknaomi/00146181.pdf) |

The current CIA routes for these records redirect to the Reading Room home
page. The local PDFs were downloaded from the identified Internet Archive
mirror items; the mirror URL is recorded in the manifest. No unverified
attachment filename is asserted for these five records.

The 1977 hearing is also preserved as the CIA Reading Room record
[00163357](https://www.cia.gov/readingroom/document/00163357), with its
official indexed attachment and mirror provenance in the manifest:

* [official indexed attachment](https://www.cia.gov/readingroom/docs/PROJECT%20MKULTRA%2C%20THE%20CIA%27S%20PROGRAM%20OF%20RESEARCH%20IN%20BEHAVIORAL%20MODIFICATION%5B15545700%5D.pdf)
* [preserved scan](source-originals/cia/hearing/00163357.pdf)
* [working text](cia-senate-mkultra.txt)

### DoD memorandum

The Department of Defense record is the 20 September 1977 memorandum,
*Experimentation Programs Conducted by the Department of Defense That Had CIA
Sponsorship or Participation and That Involved the Administration to Human
Subjects of Drugs Intended for Mind-control or Behavior-modification
Purposes*:

* [official DoD PDF URL](https://www.esd.whs.mil/Portals/54/Documents/FOID/Reading%20Room/NCB/02-A-0846_RELEASE.pdf)
* [preserved mirror scan](source-originals/dod/02-A-0846_Experimentation_Programs.pdf)
* [working text, used only as a navigation aid](working-text/02-A-0846_Experimentation_Programs.txt)

The official endpoint returned HTTP 403 during this pass. The local PDF is
therefore explicitly a public-mirror artifact, not silently relabeled as an
official download. The PDF image remains the authority.

### NARA TIFFs

Seven relevant frames are preserved under
[`source-originals/nara/mknaomi/`](source-originals/nara/mknaomi/):

| File | NARA object | Evidence role |
|---|---:|---|
| [`F3_..._0155.tif`](source-originals/nara/mknaomi/F3_472752610-058-03_0155.tif) | [609243476](https://catalog.archives.gov/id/609243476) | MKNAOMI file/vulnerability-study discussion |
| [`F3_..._0159.tif`](source-originals/nara/mknaomi/F3_472752610-058-03_0159.tif) | [609243480](https://catalog.archives.gov/id/609243480) | continuation of vulnerability-study discussion |
| [`F6_..._0101.tif`](source-originals/nara/mknaomi/F6_472752610-058-06_0101.tif) | [609244060](https://catalog.archives.gov/id/609244060) | treated darts, release procedures, and records question |
| [`F6_..._0103.tif`](source-originals/nara/mknaomi/F6_472752610-058-06_0103.tif) | [609244062](https://catalog.archives.gov/id/609244062) | continuation concerning logs and inventory |
| [`F6_..._0105.tif`](source-originals/nara/mknaomi/F6_472752610-058-06_0105.tif) | [609244064](https://catalog.archives.gov/id/609244064) | staff account of Fort Detrick requests and record-keeping |
| [`F6_..._0139.tif`](source-originals/nara/mknaomi/F6_472752610-058-06_0139.tif) | [609244098](https://catalog.archives.gov/id/609244098) | MKNAOMI/MKULTRA distinction |
| [`ARRB_..._0159.tif`](source-originals/nara/mknaomi/ARRB_338449-001-003-0159.tif) | [669706827](https://catalog.archives.gov/id/669706827) | ARRB research memorandum reference |

Object 609244062 is an adjacent continuation frame. It contains no
case-insensitive `MKNAOMI` OCR hit, but was preserved because it completes the
F6 record-keeping exchange. It is not counted as a term hit below.

## 3. CIA records on the Fort Detrick relationship

### 3.1 CIA Activities at Fort Detrick — ESDN 00146162

The 20 May 1975 CIA Inspector General memorandum says that in early 1952 the
CIA reached an agreement with the Army Chemical Corps for research and
development at the Special Operations Division, Army Biological Laboratories,
Frederick, Maryland. It describes the CIA Technical Services Division project
as maintaining a research-and-development competence in biological and
engineering sciences within a special-security environment.

The memorandum organizes the stated program into four categories:

1. maintaining a stockpile of incapacitating and lethal agents for operational
   use;
2. maintaining, assessing, and evaluating biological and chemical dissemination
   systems for operational readiness;
3. adapting and testing a non-discernible micro-bioinoculator; and
4. providing technical support and consultation for ad hoc offensive and
   defensive BW/CW requirements.

It says the program continued until early 1970 and discusses President Nixon's
25 November 1969 and 14 February 1970 directives. The memorandum says the CIA
understood that the materials were destroyed in compliance with those
directives, but also says that records establishing that fact could not be
located.

This is a 1975 retrospective Inspector General memorandum. It is direct CIA
evidence about what the Inspector General reported, not the 1952 agreement or
the underlying Fort Detrick laboratory records.

### 3.2 Destruction of Records on Drugs and Toxins — ESDN 00146120

The 20 October 1975 Inspector General memorandum is the clearest preserved CIA
record about the surviving MKNAOMI file set. It says:

* two MKNAOMI files existed;
* those files contained CIA documents dated 5 May 1952 through 18 February
  1970 and reports originating at Camp Detrick during 1960–1969;
* the files did not present a detailed account of MKNAOMI activity; and
* Dr. Sayre Stevens attributed the gaps to a conscious policy of keeping very
  little paper, which people formerly connected with the project described as
  standard procedure.

The memorandum also reports that Stevens found no Army records on MKNAOMI or
SOD at Fort Detrick, but presents the explanation that those records may have
been destroyed with BW/CW materials as a surmise, not as a demonstrated fact.
It says some MKNAOMI papers might have been in a safe drawer of Gottlieb's
personal files destroyed in June 1973, while expressly stating that there was
no evidence that this happened. It concludes that the records-keeping
procedure itself accounts for at least part of the absence of a continuous
history.

This record supports a documented gap in the archive. It does not establish
that particular records were deliberately withheld or that every missing
record was destroyed.

### 3.3 CIA interview memoranda

The three preserved interview memoranda are records of later CIA interviews,
not contemporaneous MKNAOMI project files:

* **00146143.** The interviewee, whose name is redacted, had been in TSD from
  1952 to 1962 and served as a division chief during the last two years. The
  memorandum describes the Fort Detrick relationship as informal and
  imprecisely defined, says funding was not tied closely to tasking, and
  records the interviewee's statement that no written records were kept and
  compartmentation was extreme. It also records an asserted DD/P approval
  rule for TSD contacts in this area. The examples in the memorandum are
  recollections and reported requests, not independently retrieved operation
  files.
* **00146172.** The redacted interviewee had been Chief of the TSD Biology
  Branch from 1961 to 1968 and was described as deeply involved in MKNAOMI.
  The memorandum records a categorical statement that no lethal or
  incapacitating products had been made available for operational use, along
  with statements that virtually no written records were maintained. The
  same memorandum records periodic requests to Fort Detrick that, according
  to the interviewee, could make a real operational request less conspicuous.
  These statements are not a consistent operational ledger; they are a
  later, partly redacted interview with internal tensions.
* **00146181.** The redacted interviewee served as Chief of the Chemistry
  Branch from 1969 to 1970. The memorandum records no operational MKNAOMI
  requirement during that tenure, very limited written records, and a
  recollection that approximately 11.4 grams of shellfish toxin were in CIA
  storage based on labels. The account of how material returned from Fort
  Detrick was handled is a witness recollection, not an inventory or transfer
  record.

The interviews therefore help explain the administrative and evidentiary
problem but cannot resolve it by themselves.

## 4. 1977 Senate hearing evidence

The CIA-hosted 3 August 1977 hearing is a hearing record containing prepared
statements, testimony, and an appendix that summarizes earlier CIA and
Congressional records. It is not a surviving MKNAOMI project file. The
relevant source is the preserved CIA Reading Room hearing scan
[00163357](source-originals/cia/hearing/00163357.pdf).

### 4.1 Prepared statement and testimony

In the prepared statement's MKULTRA categorization, three subprojects are
described as funding support for unspecified activities connected with the
Army's Special Operations Division at Fort Detrick. The statement says that
under CIA's Project MKNAOMI the Army assisted CIA in developing, testing, and
maintaining biological agents and delivery systems for use against humans,
animals, and crops. It says the recovered material did not identify the
objectives beyond the security-sensitive funding rationale and gives about
$11,000 for 1953–1960.

In Director Turner's testimony, the same hearing describes the three Fort
Detrick-connected subprojects and says under MKNAOMI the Army assisted with
biological agents and delivery systems. These are statements made in the 1977
hearing, not a claim that all underlying records were recovered.

### 4.2 Appendix A: purposes, equipment, and termination

Appendix A, “Testing and Use of Chemical and Biological Agents by the
Intelligence Community,” places the MKNAOMI discussion at printed pages
68–69 (PDF pages 97–99). It attributes the following purposes to a 1967 CIA
memorandum:

* a covert support base for clandestine operational requirements;
* stockpiling severely incapacitating and lethal materials for TSD;
* maintaining unique dissemination items in operational readiness; and
* surveillance, testing, upgrading, and evaluation to assure predictable
  results under operational conditions.

The appendix says that an agreement with the Army in 1952 made SOD at Fort
Detrick available to CIA for developing, testing, and maintaining biological
agents and delivery systems. It reports that SOD developed biologically coated
darts, pills containing biological agents, and a special gun for incapacitating
a guard dog while permitting recovery. It says SOD did not develop a similar
human incapacitant, and that agents and delivery devices were physically
transferred to CIA personnel in bulk form. It also says CIA asked SOD to study
biological attacks on crops and animals, and that three crop-attack methods
were developed and evaluated under field conditions before a later requirement
was scrubbed.

The appendix says MKNAOMI was terminated in 1970 in the context of President
Nixon's 1969 and 1970 biological-weapons directives. It reports that a CIA
scientist acquired approximately 11 grams of shellfish toxin from Fort Detrick
personnel and that the material remained in a little-used CIA laboratory for
five years. This is the committee appendix's summary of cited records and
testimony; it is not the toxin inventory or transfer document.

### 4.3 Administrative-control discussion

The appendix later describes MKNAOMI as a Fort Detrick CIA project where
security concerns overwhelmed administrative controls. At printed page 86
(PDF page 121), it says no written records of transfers of agents such as
anthrax or shellfish toxin were kept and that the Agency could not determine
what materials were on hand or whether delivery systems had been issued to
the field. At printed pages 87–88 (PDF pages 122–123), it discusses the
unauthorized retention of shellfish toxin and the absence of written
instructions as part of the explanation offered in the cited testimony.

At printed page 101 (PDF page 142), the appendix says CIA requests to SOD
were not always fully or accurately described because of operational security,
which limited SOD's ability to assist. These statements are important
administrative findings, but they remain appendix summaries and quotations
from cited evidence rather than newly recovered MKNAOMI files.

## 5. Department of Defense memorandum

The 20 September 1977 DoD Office of General Counsel memorandum reports the
results of a records search conducted from 15 August through 15 September
1977. It says the search covered Military Department records from 1950
forward and describes MKULTRA, MKDELTA, and MKNAOMI as primarily CIA projects
that might have had DoD involvement.

Its MKNAOMI summary says that the project began in the 1950s, may have been a
successor to MKDELTA, and was terminated at least with respect to biological
projects in 1969. It describes the purpose as stockpiling severely
incapacitating and lethal materials and developing gadgetry for disseminating
them.

The wording matters. This is a 1977 DoD memorandum summarizing a search and
available documents; it is not a MKNAOMI project file, an SOD laboratory
notebook, or a complete Army record. Its “at least with respect to biological
projects” qualification is not identical to the Senate appendix's broader
1970 termination statement or the CIA Inspector General memorandum's “early
1970” description.

## 6. NARA Church Committee testimony

The relevant NARA records are in RG 46 Church Committee testimony, not in a
CIA archival series. The cited TIFF is the authority because NARA's OCR
contains transcription errors. “Mr. Maxwell” in these frames is Senate staff
member Elliot Maxwell; the witness is Sidney Gottlieb.

### 6.1 F3: vulnerability studies received from SOD

* [F3 object 609243476, printed testimony p. 74](https://catalog.archives.gov/id/609243476) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0155.tif).
  Gottlieb says Senator Hart had been interested in vulnerability studies
  received by TSD from SOD and placed in a file labeled MKNAOMI. He says CIA
  was a recipient of SOD work and denies that CIA generated the requirement
  for the vulnerability studies, as he remembered it.
* [F3 object 609243480, printed testimony p. 76](https://catalog.archives.gov/id/609243480) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/472752610-058-03_0159.tif).
  Gottlieb agrees in general that CIA's role was receiving reports of SOD
  work. Maxwell then asks whether CIA personnel discussed possible
  applicability of vulnerability studies with SOD. The frame records the
  question and the beginning of the exchange; it does not establish the
  contents of the vulnerability studies.

These frames establish that a file labeled MKNAOMI and SOD vulnerability
studies were discussed in testimony. They do not make the file or studies
themselves part of the recovered NARA testimony scan.

### 6.2 F6: materials, logs, and requests

* [F6 object 609244060, printed testimony p. 48](https://catalog.archives.gov/id/609244060) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0101.tif).
  The questioning broadens a discussion of A-2/P-1 interrogation material to
  MKNAOMI products and mentions publicly reported passage of treated darts
  from SOD to CIA. Gottlieb says he does not recall the procedures or records
  for receipt and release.
* [F6 object 609244062, printed testimony p. 49](https://catalog.archives.gov/id/609244062) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0103.tif).
  Gottlieb says he remembers logs for documents but not an analogous material
  log or an inventory of material prepared at SOD and held by CIA. Lenzner
  then reports someone else's account of irregular Fort Detrick trips; the
  frame does not identify an underlying log.
* [F6 object 609244064, printed testimony p. 50](https://catalog.archives.gov/id/609244064) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0105.tif).
  Maxwell describes testimony that requirements were levied on Fort Detrick
  without necessarily being tied to an actual operation, so that Fort Detrick
  could not identify an operational requirement. He then asks whether CIA
  itself kept records of materials received, held, tested, disbursed, or
  returned. This is a staff description and question, not an underlying
  requirement register.

The three frames are therefore evidence about what the committee asked and
what Gottlieb could or could not recall. They do not establish a complete
transfer history or prove that a particular request supported an operation.

### 6.3 F6: relationship to MKULTRA

* [F6 object 609244098, printed testimony p. 67](https://catalog.archives.gov/id/609244098) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/472752610-058-06_0139.tif).
  Maxwell asks Gottlieb to distinguish the MKNAOMI series from work funded
  through MKULTRA. Gottlieb says his remarks include both, then narrows the
  immediate discussion to LSD/Meretran-related research and a retrospective
  evaluation of money, people, effort, and operational trials.

This wording does not establish that every MKNAOMI activity was an MKULTRA
subproject. The 1977 Senate hearing separately describes MKNAOMI-related
subprojects within its MKULTRA discussion, while the CIA records describe
MKNAOMI as a TSD/Fort Detrick project. Those descriptions should not be
collapsed into a single accounting category.

## 7. ARRB research reference

The only MKNAOMI OCR hit in the ARRB Research Projects file is:

* [NAID 669706668, object 669706827, frame 159](https://catalog.archives.gov/id/669706827) —
  [direct TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/338449-001-003-0159.tif).

The 1995 ARRB staff memorandum says that a thin “Special Forces” file
contained a 1975 memorandum referencing Col. Edwards, some MKNAOMI records,
and documents describing the Fort Detrick drug program. The same memorandum
emphasizes that only a small percentage of the collection had been examined
and that the records were fragmentary after destruction. It recommends
further research rather than presenting a reconstructed project history.

This is an ARRB research memorandum and a lead to other material. It is not
an underlying MKNAOMI project file, an SOD record, or proof of any operation.

## 8. Evidence matrix and unresolved conflicts

| Question | Evidence supporting a proposition | Limitation or conflicting evidence |
|---|---|---|
| Was there a CIA/Fort Detrick program? | CIA 00146162 describes a 1952 Army/CIA agreement and four functional categories; the Senate appendix and DoD memorandum describe the relationship. | The 1952 agreement itself was not retrieved here; later records are retrospective summaries. |
| What capability was intended? | CIA 00146162 and the Senate appendix describe stockpiles, dissemination systems, technical support, and testing/evaluation; the hearing reports darts, pills, and a dog-incapacitating gun. | These are stated purposes and reported developments, not a complete inventory or operational register. |
| Were materials transferred? | The Senate appendix reports bulk transfers; NARA testimony discusses treated darts and SOD-to-CIA materials. | Gottlieb could not recall procedures or inventories; the underlying transfer records were not retrieved. |
| Were requests operational? | The Senate appendix uses “operational requirements”; NARA testimony records staff discussion of requests designed not to reveal a real requirement. | The 1975 interview in CIA 00146172 records a categorical statement that products were never made available operationally; the NARA witness had limited recollection. |
| Why is the record incomplete? | CIA 00146120 says two files existed but little or no paper was standard practice; the Senate appendix says transfer records were not kept. | CIA 00146120 says possible destruction of personal files cannot be demonstrated; ARRB's research memo is also explicitly fragmentary. |
| When did the program end? | Senate appendix: 1970; CIA 00146162: early 1970; CIA 00146120: files through 18 February 1970. | DoD memorandum qualifies its date as 1969 at least for biological projects. These may refer to different components or milestones; the records do not resolve that distinction. |

The strongest defensible finding is therefore not “MKNAOMI was never used” or
“every stated capability was operationally deployed.” It is that a CIA/Fort
Detrick capability and relationship are documented, while the surviving record
is too incomplete and internally qualified to produce a reliable operation-by-
operation account.

## 9. NARA OCR and preservation limits

The cached NARA OCR contains seven case-insensitive `MKNAOMI` occurrences
across six TIFF frames:

| NARA file | Occurrences / frames |
|---|---:|
| F3, NAID 609243321 | 2 / 2 |
| F6, NAID 609243959 | 4 / 3 |
| ARRB Research Projects, NAID 669706668 | 1 / 1 |
| **Total** | **7 / 6** |

The adjacent F6 object 609244062 was preserved but has no OCR hit. OCR
transcriptions contain errors such as “SDO” for “SOD” and malformed names and
words. The direct TIFF links, not OCR, are the verification route.

The broader project cache contains 1,007 NARA object responses. Null OCR is
not evidence that a page contains no relevant text. The full frame-level
index remains in [`nara-ocr-hit-index.tsv`](nara-ocr-hit-index.tsv).

All source artifacts used here are preserved under
[`source-originals/`](source-originals/) with URLs and SHA-256 hashes in
[`source-originals-manifest.tsv`](source-originals-manifest.tsv). Files were
copied/downloaded into the preservation tree; none of the existing Maxwell
files were moved or overwritten.

## Working files

* [`mknaomi-nara-title-dump.txt`](mknaomi-nara-title-dump.txt)
* [`nara-exact-title-dump.txt`](nara-exact-title-dump.txt)
* [`nara-ocr-hit-index.tsv`](nara-ocr-hit-index.tsv)
* [`source-originals-manifest.tsv`](source-originals-manifest.tsv)
* [`cia-senate-mkultra.txt`](cia-senate-mkultra.txt)
* [`working-text/02-A-0846_Experimentation_Programs.txt`](working-text/02-A-0846_Experimentation_Programs.txt)
