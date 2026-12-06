# Project memory | CIA historical programme archive

Last updated: 2026-12-06 (memory initialisation).

## Identity and purpose

Repository: Nortaq-PlayNexus/BLUEBIRD-ARTICHOKE-MKULTRA-MKSEARCH-MKDELTA-MKNAOMI-MKOFTEN-MKCHICKWIT-Midnight-Climax-QKHILLTOP
Default branch: main. Visibility at initialisation: public.
Owner: Nortaq-PlayNexus.

This independent project brings together fragmented, obscure and difficult-to-locate publicly released records on CIA behavioural research, related historical programmes and oversight. The owner's goal is to save others research time, preserve provenance and investigate overlooked archival connections and discoverability gaps. The owner wants future AI sessions to continue from this repository without repeating the project's scope, structure or completed work.

## Stable structure

All ten programme folders are under `programmes/`: BLUEBIRD, ARTICHOKE, MKULTRA, MKSEARCH, MKDELTA, MKNAOMI, MKOFTEN, MKCHICKWIT, Operation-Midnight-Climax and QKHILLTOP.

Each contains a programme README and the same sixteen evidence categories:
- 01-government-agencies
- 02-congressional-oversight
- 03-courts-and-litigation
- 04-police-and-law-enforcement
- 05-military-and-intelligence
- 06-foia-and-declassification
- 07-universities-and-research
- 08-medical-and-ethics
- 09-contractors-and-finance
- 10-witnesses-and-survivors
- 11-media-and-scholarship
- 12-original-records
- 13-transcripts-and-ocr
- 14-analysis-and-timelines
- 15-cross-references
- 16-missing-records-and-leads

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
