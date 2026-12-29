> **Final integration:** the publication layout is retained with the approved crimson palette. The actual owner-saved Power BI project and three authentic WebP captures are now integrated; final Windows outcomes are owner-confirmed. See [the final audit](final-publication-integration.md) for current validation and the schema-coverage limitation.

# Publication content and evidence coverage

## Scope and design source

The maintained publication is `content/ttc-publication.md` plus `content/technical-notes.md`. App.tsx renders the homepage opening before Project Overview, then the eight section bodies in order, and adds verified figures/tables, and derives the hierarchical contents list from their actual headings. The existing six-section v2 manuscript and earlier coverage/validation records remain unchanged as historical sources. This is a substantive reorganization, not a replacement with short portfolio summaries.

The finalized live RetailJourney stylesheet was inspected in Chrome and matched byte-for-byte to its final local `site/assets/site.css` (SHA-256 `2ff2e214c7bff6feac9392a7958868ad71cbf514ce0fa9fcba363aa25786b651`). Its publication foundation was reused with narrow TTC adaptations: React rendering, controlled local SVG figures, evidence tables, capture status, mobile controls and accessible enlargement. Source Sans 3/OFL are local assets. The live reference, not an earlier proposal, establishes the typography, colours and proportions. No RetailJourney data or analytical claims were copied.

## Main article — all eight approved sections

| Implemented section / anchor | Substantive coverage | Authoritative evidence |
| --- | --- | --- |
| Project Overview / `overview` | Commuter motivation, exact research question, four-mode scope table, totals, source-window differences, engineering contribution | `results/power_bi/manifest.json`, `results.json`, original `src/data/evidence.json`; `reports/core_analytical_findings.md` |
| What the Data Revealed / `findings` | Bus MFDV and >60-minute concentration; overlap/union; EFO leadership change; Subway zero composition and monthly range; YU/BD leadership; supporting Bus/Streetcar/LRT comparisons | `reports/core_analytical_findings.md`, `reports/temporal_persistence_evidence.md`; frozen facts and deterministic website projections |
| From Source Data to Analysis / `pipeline` | Source Ingestion and Snapshot Versioning; Pipeline Reliability and Recovery; Curated Data and SQL Transformations; actual batch workflow and independent website branch | `docs/storage_foundation.md`, `docs/snapshot_versioning.md`, `reports/staging_ingestion.md`, `reports/curated_layer_verification.md`; actual ingestion/build/SQL/adapter code |
| Data Quality & Enrichment / `enrichment` | Preserved weekday/label/duplicate candidates; mode-specific official dictionaries; strict reviewed dash recovery; source checksums; null descriptions vs display fallbacks; reconciliation | `docs/cleaning_validation_rules.md`, `reports/code_description_encoding_recovery.md`, `reports/code_display_fallback.md`, `references/`, enrichment implementation, frozen facts |
| Modeling TTC Delay Records / `modeling` | Four fact grains; mode-scoped identities; explicit missing categories; mutually exclusive bands; independent totals; unsupported marginal intersections | `docs/power_bi_data_contract.md`, `sql/power_bi/`, `power_bi/import_queries.pq`, frozen dimensions/facts |
| Analytical Methodology / `methodology` | Analytical Definitions; Duration Concentration and Overlapping Groups; Monthly Persistence and Rankings; Reporting Coverage; Interpretation Limits | cleaning contract, analytical SQL, temporal evidence, existing DAX and original source-semantics assessment |
| The Power BI Report / `report` | Actual 10-table/13-path contract; final Windows-saved native report; three page descriptions with original WebP captures/aspect ratios; owner-confirmed runtime acceptance | Actual Windows source/provenance and Microsoft metadata checks in `power_bi/final_project/`, plus separately recorded owner-confirmed runtime results |
| Evidence & Reproducibility / `reproducibility` | Source/checksum identity, recovery/curation/enrichment/reconciliation checks, historical/public/local checkpoints, exact status and source links; substantive Conclusion | public reports/contracts/README; local Phase 3E documented 112/83/114 checkpoint; separate publication validation record |

## Technical Notes — all eight approved sections

| Section / anchor | Preserved deeper detail | Evidence |
| --- | --- | --- |
| Source Identity & Provenance / `source-provenance` | Official source links, package/resource IDs, selected hashes/coverage, resource/content/retrieval distinctions, exact eleven fields, ordinal vs physical lines, date/time uncertainty | `source_manifest.json`, provenance, storage contract, source-semantics assessment, evidence projection |
| Ingestion & Recovery / `ingestion-recovery` | CSV parser contract, SHA validation, transactions, no-op verification, revised-source coexistence, explicit selection, fault/retry limits | `ingest_staging.py`, verification/tests, storage/versioning docs |
| Cleaning & Eligibility / `cleaning-eligibility` | Separate weekday derivation, missing/zero/invalid distinctions, candidate retention, per-analysis eligibility, raw-label preservation | cleaning specification, curated SQL/build, frozen quality aggregates |
| Operational-Code Enrichment / `code-enrichment` | Mode-scoped matching, pinned references, 56-entry/checksum recovery restriction, reversible exact dash transformation, 286 unchanged prior descriptions, 342 accepted/137 unresolved, EXVE, null vs fallback | recovery/fallback reports and tests, reference manifest/issues/recovery evidence |
| Analytical Grains & SQL Contracts / `grains-sql` | Exact keys and row counts; four fact grains; original monthly SQL excerpt; duration partition/flag; no fact joins or unsupported intersections | bundle, Power BI data contract, `sql/analysis/monthly.sql`, `sql/power_bi/monthly_duration.sql` |
| Analytical Definitions / `definitions` | Shares/means/denominators; overlap math; record median limitation; Skip ties; EFO/line detail; exact unequal/shared LRT comparison; no unsupported statistical methods | frozen facts and deterministic supplementary checks; core/temporal reports; existing DAX |
| Power BI Model & Measures / `power-bi` | Exact thirteen single-direction relationships; original guard excerpt; corrected union/BLANK context; report-only duration label; reconstruction vs unavailable PBIX; remaining Windows checks | existing DAX, allowlisted Phase 3E contract snapshot, local implementation report |
| Validation & Reproduction / `validation` | Historical checkpoint scope, private/public distinction; website commands; frozen-raw requirements; no automatic redownload substitute; final publication gate | technical README/contracts, local validation evidence, capture procedure |

## Numerical claim reconciliation

No screenshot was used as a numerical source. `src/data/evidence.json` is the unchanged pre-existing adapter output. `src/data/publication-evidence.json` extends it through a read-only, deterministic projection from the same frozen facts. `tools/generate_publication_assets.py --check` validates source export hashes, original adapter bytes, figures and supplemental values. SQL/DAX definitions are explanatory evidence, not newly executed Power BI runtime claims.

| Published claim | Verified value / calculation | Evidence / check |
| --- | --- | --- |
| Population | 176,004 records; 2,740,515 minutes; 49,830 zeros | Frozen manifest/fact sums; existing adapter invariants/tests |
| Mode counts | Bus 102,257; Subway 45,475; Streetcar 23,703; LRT 4,569 | Scope table from existing evidence; independently reconciled facts |
| Bus baseline | 102,257 records; 2,163,102 minutes; 12,974 zeros | Existing evidence / monthly fact sums |
| Bus MFDV | 7,288 / 871,387; shares 7.13% / 40.28% | `fact_code` + mode-scoped code; Bus denominators |
| Bus >60 | 4,209 / 853,656; shares 4.12% / 39.46% | Existing duration partition, unchanged boundaries |
| Intersection / union | 3,775 / 777,169; 7,722 / 947,874 | Explicit MFDV flag in duration fact; inclusion–exclusion |
| MFDV persistence | Minute rank 1 in 20/20; count rank 1 in 2/20 | All twenty mode-month eligible-code universes |
| EFO | 18,178 overall; April–August 2026 count ranks 5,6,6,9,5 | Frozen code fact; supplemental rank assertions |
| Subway zeros | 29,669 / 45,475 = 65.24%; monthly 59.67%–72.75% | Existing monthly evidence with actual denominators |
| Subway leaders | YU count 20/20; BD minute leads March 2025, March/April 2026 | Tie-preserving monthly leader evidence |
| Supporting lines | 52 LAWRENCE WEST: 2,387/48,648; months led 6/2; minute ranks 1–16. 504 KING: 9/11 months led | Frozen line fact + eligible raw labels; deterministic supplemental checks |
| LRT unequal/shared periods | EC 2,743/19,256; FW full 1,808/19,324, shared February–August 1,072/10,869 | Actual mode/label/month selection; temporal report |
| Observation coverage | Three modes 608 dates; LRT 267/268, Dec 7 2025–Aug 31 2026, internal Jan 23 2026 gap | Frozen mode/gaps exports; actual first/last dates |
| Quality | 655 weekday conflicts; 1,777 missing lines; 1 missing code; 770 candidates, 387 excess occurrences | Frozen monthly quality totals; cleaning/profiling reports for excess-occurrence definition |
| Description recovery | 56 entries, 31,411 incidents; 133,713 → 165,124 of 176,004 (75.97% → 93.82%); 342/479 accepted, 137 unresolved, 286 prior accepted unchanged | Original recovery/fallback evidence and regression tests; same overall denominator |
| Facts / model | 69 month rows; 4,851 code; 5,592 line; 615 duration; 10 tables/13 paths/54 measures; local model 89 columns | Frozen bundle row counts; actual allowlisted model contract; not an invented star schema |
| Checkpoints | Historical enrichment 76 tests; local Phase 3E documented 112 tests/83 schemas/114 bindings | Original dated implementation evidence, not claimed to be the public baseline or final Desktop acceptance |

## Seven purposeful figures

| Figure | Position / exact purpose | Provenance |
| --- | --- | --- |
| `pipeline.svg` | Pipeline: implemented source → raw → staging → curated → SQL → bundle; dictionaries and independent website branch | Actual workflow contracts/code; no scheduled/cloud-service claim |
| `concentration.svg` | Findings: common zero-based 0–50% scale, count/minute shares for overlapping Bus groups | Existing evidence, explicit Bus denominators |
| `subway.svg` | Findings: record composition plus twenty exact monthly shares on 0–100% scale | Existing monthly evidence |
| `persistence.svg` | Findings: categorical rank-one months / raw-line leaders | Actual ranks/leader arrays, no smoothing or invented intensity |
| `enrichment.svg` | Enrichment: same-population before/after incident coverage | Verified recovery evidence |
| `grains.svg` | Modeling: four alternative partitions, not four additive populations | Actual fact grains |
| `semantic.svg` | Report and notes: same reusable figure, exact 13 dimension-to-many paths | Local model contract snapshot, all active/single-direction; no fact-to-fact joins |

The semantic figure is reused in notes for inspection, not treated as an additional analytical result. All seven files have deterministic SHA-256 values in the supplemental evidence. Numerical figures have expandable exact-value tables; technical diagrams have adjacent prose/contract tables and accessible SVG titles. All support keyboard-operated enlargement and intentional narrow-screen horizontal panning.

## Editorial changes and retained material

- The earlier six-section narrative is reorganized into the approved eight sections. Findings move before engineering detail. The oversized hero, decorative numbering, author-image slot and prominent dashboard placeholder are removed. The authentic Frequency vs. Duration capture is shown once in the homepage opening, following the research context and flagship 7.13%/40.28% finding. Its detailed report subsection links back to that capture; the other two captures remain with their page descriptions. A link below the opening capture leads to the complete three-page report section.
- Detailed ingestion, keys, eligibility, SQL/DAX and supporting line/LRT evidence move into Technical Notes instead of being discarded. Valuable EFO and monthly-ranking qualifications remain in both appropriate summary/detail forms.
- Corrected claims: no premature route/code normalization; candidate duplicates are not verified duplicate incidents; en-dash recovery is strict/version-bound rather than editorial repair; source weekday retained; LRT pre-observation history is distinct from its single within-span gap.
- Power BI wording now reflects actual reconstructed the actual Windows-saved pages, not a planned dashboard, a recovered PBIX or a publicly embedded report. Final rendering/interaction acceptance is now owner-confirmed and separately recorded.
- Historical manuscripts, reports, analytical paths, definitions and the original evidence adapter are preserved. Root README edits only correct stale website/status/check-count pointers. `.gitignore` also excludes a dependency symlink as well as a directory.
- The three former report placeholders are replaced with authentic original WebP captures. The Portfolio URL remains explicitly pending. There is no invented author photo, dashboard image, live report URL or inferred code family.

## Author review / limitations

Review narrative voice and publication metadata, supporting detail density, final capture captions/alt text and any supplied Portfolio URL. Windows acceptance is owner-confirmed and authentic captures are integrated. Final editorial/release approval and hosting verification remain. The user-approved header/design/section structure is implemented without material deviation. The isolated website branch starts from the public baseline to preserve the original uncommitted Power BI work; its safe later integration must be reviewed separately. No commit, upload or deployment was performed.
