# Project memory | CIA historical programme archive

Last updated: 2026-12-06 (structure audit).

## Identity and purpose

Repository: Nortaq-PlayNexus/BLUEBIRD-ARTICHOKE-MKULTRA-MKSEARCH-MKDELTA-MKNAOMI-MKOFTEN-MKCHICKWIT-Midnight-Climax-QKHILLTOP
Default branch: main. Visibility at initialisation: public.
Owner: Nortaq-PlayNexus.

This independent project brings together fragmented, obscure and difficult-to-locate publicly released records on CIA behavioural research, related historical programmes and oversight. The owner's goal is to save others research time, preserve provenance and investigate overlooked archival connections and discoverability gaps. The owner wants future AI sessions to continue from this repository without repeating the project's scope, structure or completed work.

## Stable structure

Ten numbered lowercase programme directories under `programmes/`:
- `01-bluebird`
- `02-artichoke`
- `03-mkultra`
- `04-mksearch`
- `05-mkdelta`
- `06-mknaomi`
- `07-mkoften`
- `08-mkchickwit`
- `09-midnight-climax`
- `10-qkhilltop`

The sixteen original evidence categories now live in `_meta/vocab.csv`; create evidence folders only for actual material. Originals go in `raw/`, with `manifest.csv` mirroring the programme's central document rows. Standard GitHub entry-point filenames remain uppercase by convention. Schema contracts: `_meta/schema/`; intake policy: `_meta/provenance.md`; validator: `tools/validate_archive.py`.

Central registers:
- `registers/sources.csv`: source leads, not necessarily acquired records.
- `registers/documents.csv`: canonical document inventory, provenance, hashes, rights and status.
- `registers/claims.csv`: page-supported claims.
- `registers/relationships.csv`: sourced historical relationships.
- `registers/leads.csv`: open research tasks.
- `registers/discoverability.csv`: reproducible search/indexing tests.

## Current baseline

At inspected commit `a867b28b290e2c1661393b562280b9107823a71c`: 181 tracked files, ten programme directories, 160 evidence subdirectories, eleven initial source entries S01–S11, ten open leads L001–L010, and zero document rows or original PDFs. These counts refer to the archive before the memory files were added. Source leads were not individually page-verified in the setup commit. Do not describe the archive as a complete collection.

## Durable decisions

- Use public historical sources and preserve original files only when redistribution is permitted.
- Categorise by programme and evidence type. Keep one original per unique document, with cross-references rather than duplicates.
- Preserve original bytes; store transcripts and OCR separately.
- Never equate a missing search result, name mention or archival gap with proof of concealment or culpability.
- Maintain the memory and registers with every substantive research update, not merely in chat.
- For current progress, read [handover](memory/HANDOVER.md), [session log](memory/SESSION_LOG.md), and the actual Git tree.

## Limitations

This file provides durable repository-based context, not guaranteed permanent ChatGPT recall. A future assistant needs access to this repository and must read it. It does not run research or update itself automatically. No private user details or secrets belong in this public memory.

## Structure audit checkpoint

At base 377fcbaae08cec39a9dc96f0dc0d0b180064c37d, 187 tracked files and 160 category README placeholders existed; no evidence bytes were present. Owner-directed normalisation removed 170 old programme README paths and replaced them with ten numbered programme READMEs and ten manifest headers. Old paths remain in Git history and the original baseline inventory. No evidence removed. S06 indexed text found but PDF bytes/page screenshot unavailable; prefix CIA-RDP80-01794 relevance unverified. Three discoverability observations added, 11 source leads retained, one new research lead added, zero authenticated original deposits. See latest handover.

## Public acquisition rules

Hash original bytes and verify rights/privacy before push; no unverified generated prose in raw/ or documents.csv. Use a public handle only in retrieved_by. For direct acquisition requests, use a maximum of one request per two seconds, respect rate limits and stop/back off on errors. Record actual HTTP status and bytes in _meta/fetchlog.csv; if only a mediated web observation is available, record unknown codes and byte counts and date precision. Do not label tool errors as 404 or infer a withheld record from a missing URL. Do not assume check-digit or folder semantics without documentation. Unacquired on-site/withheld records belong in leads or sources, not the hash-required document manifest.

Step 1 checkpoint: CIA-RDP80-01794 unconfirmed; one external candidate CIA-RDP80-01794R000100230024-0 in unrelated discussion, not verified; official filtered count unavailable. Owner requests pivot to OPCHRON finding aid if prefix remains thin. Do not move to ARTICHOKE before BLUEBIRD evidence is deposited and reviewed.

## Citation-led acquisition correction (2026-12-06)

Supersedes the proposed prefix walk. Never infer subject grouping from shared CIA release prefixes or generate sibling IDs. Harvest actual IDs from published citations and verified finding aids. Use current CIA /readingroom/document/ and /readingroom/docs/ routes; legacy /library/readingroom/ failure is not evidence of record suppression. The owner reports retirement of the legacy scheme and release-job semantics of prefixes; independently verify technical claims before treating them as established findings. Tool failures, DNS errors and redirects are access limitations, not evidence of deliberate concealment. Keep on-site-only or unacquired records in leads/sources, not the byte-hashed documents register. BLUEBIRD remains open; ARTICHOKE remains queued.

Step 1 result: official GovInfo CHRG-95shrg96408O (3 August 1977) verified at catalogue level. Second hearing is 20–21 September 1977, S. 1893, not 1979; GovInfo package unlocated, university digitisation IDs n0zRAAAAMAAJ and hp2R0TEKZSEC. No bytes/hash; verified=N under current full-source schema.
