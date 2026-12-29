## Source Identity & Provenance

The study uses the four mode-specific **2025-onward CSV resources**, not a reconstruction from historical TTC releases. The frozen exports end in August 2026. Current downloads are not assumed to reproduce those bytes; retrieval metadata and content checksums identify the selected evidence.

[[figure:sources]]

### What constitutes a snapshot

The storage contract distinguishes a CKAN resource ID, a content SHA-256, a local snapshot ID and a retrieval event. A snapshot is scoped to **resource plus exact content**. A new retrieval can repeat the same bytes without creating new staged records. Changed content is a different immutable snapshot, even when its resource URL is unchanged.

Source `_id` is preserved as text, not promoted to a permanent incident identifier. The four selected resources have overlapping identifier namespaces; datastore replacement or reload can change row keys. A checksum identifies bytes, not a real-world incident. Recorded ordinals identify parsed CSV data records after the header, including quoted multiline fields—not physical line numbers.

The exact shared fields are `_id`, `Date`, `Time`, `Day`, `Station`, `Code`, `Min Delay`, `Min Gap`, `Bound`, `Line` and `Vehicle`. Header order differs between modes; ingestion resolves fields by name and validates the full expected set. Apparent numeric strings are not a reason to overwrite original representations.

[[figure:provenance]]

Acquisition retains original bytes and a provenance record with resource/URL, retrieval timestamp, byte size, checksum and available HTTP metadata. Verified certificate/hostname checking remains enabled; existing certifi trust was used where the system Python trust store failed. This is a reproducibility boundary, not a guarantee that source publication is complete or append-only.

## Ingestion & Recovery

### Lossless staging and reruns

The staging key is `(snapshot_id, record_ordinal)`. All eleven source fields remain non-null TEXT; an original blank is an empty string. Raw bytes remain the source for quoting/newline/encoding details that decoded fields do not represent. There is no unique constraint on `_id` and no deduplication by a guessed date/time key.

Before ingesting, the loader checks file presence, hash, schema, UTF-8 decoding and row shape. Parameterized SQL and an explicit transaction cover registration, staged rows and the committed load receipt. Completed identical snapshots are verified rather than silently appended or ignored. A failed load cannot leave an accepted partial registration; an inconsistent pre-existing partial state requires review.

Revision fixtures exercise same-resource/different-checksum coexistence, reordered source rows, checksum rejection, mid-load exception, abrupt process termination and successful retry. Row reordering creates distinct content, not a claim that new incidents occurred. SQLite integrity and foreign-key checks are part of reconciliation; every connection must enable foreign keys itself.

### Explicit analytical selection

`config/curated_snapshots.json` selects a validated snapshot per mode/resource. Source publication metadata, retrieval timestamp, content identity and analytical selection are distinct. The workflow does not choose `MAX(ingested_at)` as a substitute for source authority, nor union all resource versions into a current dataset.

Paths and local snapshot IDs are implementation references. Reproduction requires the exact original raw files at their recorded project-relative locations, matching provenance and deliberate selection. Arbitrary latest downloads or copied databases cannot silently substitute for those inputs. [Full snapshot contract](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/snapshot_versioning.md).

## Cleaning & Eligibility

### Preserve source values; derive separately

The curated SQL layer parses dates/times/durations, retains staging traceability and adds flags. Original Day is retained beside a separately derived calendar weekday. No undocumented date shift, operational-code mapping, route normalization or source-label repair is applied. Source date/time fields are not treated as independently verified disruption-onset timestamps. `Min Gap` remains separate from `Min Delay`; it is neither an additional duration to sum nor uniformly verified across modes.

| Condition | Treatment | Counting consequence |
|---|---|---|
| Valid zero minutes | Preserve as numeric zero | Contributes one eligible incident record, zero minutes |
| Missing or invalid duration | Preserve source; typed unavailable value and flag | Not silently converted to zero; duration analysis has its own eligibility |
| Repeated non-ID values | Flag every member; retain multiplicity | 770 candidate rows retained, including 387 excess occurrences |
| Weekday/date disagreement | Preserve both source and derived weekday | 655 conflicts; sensitivity treatment is explicitly separate |
| Missing code or line | Retain explicit missing-category member | Population totals include those records; named-category ranks do not |
| Very long duration | Preserve and flag as documented | No arbitrary truncation, deletion or invented sentinel meaning |

Incident-count, duration, hour-of-day, code and line eligibility are separate decisions. The fixed reporting bundle currently has eligible durations throughout the selected incident population; synthetic tests cover missing/invalid cases. That test coverage is not evidence that such values occurred in the final unchanged bundle or were exercised by Power BI at runtime.

Bus/Subway/Streetcar records appear on 608 dates; LRT has 267 observed dates in a 268-date span. Its internal missing date is January 23, 2026. Before-coverage periods and within-span missing dates are distinct. No reporting date is interpreted as verified delay-free service. [Governing cleaning rules](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/cleaning_validation_rules.md).

## Operational-Code Enrichment

### Exact mode/code acceptance

Descriptions are matched using `(source_mode, raw_code)`. An accepted mapping must be unambiguous within its mode and pinned reference version. Repeated identical dictionary descriptions can be collapsed as reference duplicates; this never deduplicates incident records. Conflicting descriptions, absent keys and blank codes remain unresolved.

The reference dictionaries and their checksums are immutable inputs. Enrichment modifies only dimension attributes. The original four DimCode columns and all 479 keys were preserved when `code_description` and `code_display_label` were added; all other reporting CSVs remained byte-identical.

### Bounded reversible recovery

The reviewed allowlist covers 56 mode/code entries. The known U+00E2 U+0080 U+0093 corruption must be present; strict reversible decoding must change only the corrupted en-dash sequences. Subway PUTSC contains two such sequences and is tested explicitly. Surrounding wording, source spelling, abbreviations, punctuation, whitespace and unrelated typos are preserved. Already accepted descriptions are not overwritten. Ambiguity/acceptance checks are repeated after recovery.

Coverage before recovery is 133,713 incident records; after recovery it is 165,124, from the unchanged denominator of 176,004. The 31,411-record gain is **incident-weighted**, not 31,411 new incidents or distinct codes. Code-inventory coverage is 342 accepted out of 479; 137 entries remain unresolved. The conflicting LRT EXVE entry and genuinely absent mappings remain unresolved.

For unresolved entries, `code_description` stays null. A separate presentation label is `<raw_code> — Description unavailable`; a missing raw code uses `Code not recorded — Description unavailable`. This does not label the incident itself unknown, and it does not infer an operational family. [Recovery evidence](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/reports/code_description_encoding_recovery.md) · [fallback contract](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/reports/code_display_fallback.md).

## Analytical Grains & SQL Contracts

The analytical layer reads only explicitly selected curated records. `code_key` and `line_key` are mode-scoped keys; raw strings remain visible. Category membership includes a deliberate missing member. Exact grouping, not apparent similarity of names, controls identity.

| Table | Unique reporting grain | Row count in the frozen bundle |
|---|---|---:|
| FactMonth | source_mode, month_start | 69 |
| FactCode | source_mode, month_start, code_key | 4,851 |
| FactLine | source_mode, month_start, line_key | 5,592 |
| FactDuration | source_mode, month_start, duration_band, is_bus_mfdv | 615 |

These are four partitions of one selected population. Compatible count/minute/zero sums reconcile independently to mode-month totals; they are never appended or added across facts. Category observed dates are not additive across categories, and observed dates are not additive across modes. Mean durations require eligible-record weighting; medians require the original distribution.

### Existing SQL pattern: nullable recorded minutes

The monthly analysis uses this expression inside its existing mode/month aggregation:

```sql
SUM(CASE WHEN scoped_delay_minutes_eligible=1
         THEN delay_minutes END) AS recorded_delay_minutes
```

The omitted ELSE is intentional: unavailable durations do not become zero. The scope filters in the complete query are `incident_count_eligible=1 AND scope_eligible=1`. The source query also computes eligible counts, zero counts, distinct dates and a record-level median; a short excerpt is not a replacement query. [Existing monthly SQL](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/sql/analysis/monthly.sql).

### Existing duration partition

`sql/power_bi/monthly_duration.sql` assigns each source record exactly one of eight bands and a literal Bus-MFDV flag before aggregation. The flag is true only for Bus raw code MFDV. It makes the supported diversion/long-duration overlap available without fabricating arbitrary code×duration or code×line intersections.

The eight raw keys remain unchanged, with `sort_order` 0–7. The final report model includes a strict presentation-only `duration_band_label` after CSV import, sorted by the original order. No frozen CSV, key, measure, relationship or duration boundary changes. This is a presentation-only model enhancement, not an alteration of the upstream analysis.

## Analytical Definitions

### Shares, means and denominators

Recorded incidents count source rows; recorded minutes sum eligible `Min Delay`. Zero-minute records remain in the eligible denominator. Code and line shares divide their selected numerator by **all selected mode-period records/minutes**, including missing categories. A displayed shortlist does not become the denominator.

Full-period Bus figures reconcile to 102,257 records, 2,163,102 minutes and 12,974 zeros. MFDV has 7,288 records and 871,387 minutes; >60 minutes has 4,209 and 853,656. Their intersection has 3,775 and 777,169; their union has 7,722 and 947,874. Inclusion–exclusion subtracts the intersection once.

The original SQL computed MFDV's mean 119.56 and median 65 minutes from eligible records. The reporting bundle supports weighted means through sums/counts, but not a recombined median. Recorded minutes can overlap in clock time and are not passenger-minutes.

### Temporal leadership and supporting comparisons

Monthly ranks use eligible categories within mode/month, descending with Skip ties. Ties are retained; a top-ten display may show more than ten tied members. Presence, rank range and months led answer different questions.

EFO is Bus count leader in January 2025–March 2026; its April–August 2026 ranks are 5, 6, 6, 9 and 5. MFDV remains minute leader throughout. Subway MUIS is persistently zero-heavy, but its description or reporting convention is not a verified cause. YU leads Subway counts in all twenty months; BD leads minutes in March 2025, March 2026 and April 2026.

Bus 52 LAWRENCE WEST has 2,387 records and 48,648 minutes overall, but leads monthly count in six months and minutes in two, with minute rank ranging 1–16. Streetcar 504 KING leads monthly counts in nine months/minutes in eleven; 501 QUEEN also leads in several months.

LRT EC has 2,743 records/19,256 minutes and FW 1,808/19,324 across their unequal histories. In the common February–August 2026 window, FW becomes 1,072/10,869 while EC remains 2,743/19,256. The reversal disappears, but common calendar coverage is still not equivalent service exposure. [Verified temporal evidence](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/reports/temporal_persistence_evidence.md).

These are descriptive comparisons. No significance test, causal model, change-point analysis, scheduled-trip normalization or passenger-impact estimate was implemented.

## Power BI Model & Measures

### Exact relationship contract

Five dimensions, four alternative analytical facts and ReportingGaps make ten tables. DimMode and DimMonth each filter FactMonth, FactCode, FactLine, FactDuration and ReportingGaps: ten paths. DimCode filters only FactCode by code_key; DimLine only FactLine by line_key; DimDurationBand only FactDuration by duration_band: three more. All thirteen relationships are active, single-direction dimension-to-many-side paths. There are no fact-to-fact or Mode-to-Code/Line dimension relationships.

[[figure:semantic]]

Code and Line measures require one selected mode. The existing overview/duration/category guards return BLANK when an unsupported foreign category is directly filtered. Shared Mode/Month still filter supported facts. Readable descriptions do not change relationship keys or category eligibility.

### Guard and cohort implementation

The existing `_Allow Duration` expression is:

```dax
NOT ( ISFILTERED(DimCode) || ISFILTERED(DimLine) )
```

The corrected union measures preserve the existing Bus restriction and use MFDV + Long − Overlap. They explicitly retain BLANK when both contributing groups are absent. The component measures clear duration-band/cohort filters while retaining mode/month. The report's Bus cohort strip also constrains the unchanged all-mode Long measure to its labelled Bus context. No existing measure was replaced during website work.

The local report was reconstructed as inspectable PBIP/TMDL/PBIR, not recovered as the original PBIX. It contains 54 existing measures, including the corrected union and Coverage Note expressions. The author has now confirmed final Windows Desktop validation, separately from the programmatic checks. The approved model-only duration label brings the local column count to 89 without changing the ten source CSVs. The author confirms refresh/save-reopen, navigation, synchronized filters, independent Code/Line panels and functioning resets. A successful schema or serializer check remains distinct from these user-confirmed DAX/M and interaction outcomes.

### Captures and interaction status

The three authentic owner-supplied captures show Frequency vs. Duration, Concentration & Persistence, and Explore & Data Quality with Bus and all reporting months selected. Their original WebP bytes and native dimensions (2048×1170 and 2048×1169) are preserved. They are slightly taller than 16:9; no crop, conversion, resampling or artificial upscaling is applied. Enlargement permits inspection at native resolution. The author confirms working reset bookmarks, connected monthly code-share lines and successful save/reopen. The captures are static evidence; no public embedded report URL is claimed.

## Validation & Reproduction

### Checkpoints and public availability

Historical reports document the state at their milestone. The analytical/enrichment checkpoint had 76 tests; later website checks increased the public baseline. The historical generated-report checkpoint records **112 tests, 83 schema checks and 114 bindings**, plus official metadata round-trip and numerical reconciliation. Those counts are a checkpoint, not an evergreen test total. Current website preparation has its own checks recorded in its review documentation.

The final Windows results are **user-confirmed**: 128 expected rows matched across the monthly union, ranking, duration-label and code-series queries; all 66 acceptance checks passed; all 54 measures evaluated without errors; and all four original validation queries passed. Refresh/save-reopen, navigation, synced filters, independent panels, reset buttons, Bus/LRT values, coverage and cohort behavior also passed. These outcomes are recorded from the owner’s report; no additional Desktop execution or version number is invented.

The final Windows-saved source and portable-parameter guidance are in `power_bi/final_project/`. Source provenance distinguishes the original return from the portability-only changes; historical verification records retain their original checkpoints. Public-facing diagrams describe implemented contracts without exposing local machine paths, ignored data or private transfer archives.

### Read-only website checks

From a repository checkout containing the approved bundle:

```sh
python3 -B scripts/export_website_evidence.py --check
python3 -B -m unittest discover -s tests -v
cd website
npm ci
npm run typecheck
npm run lint
npm run build
npm run dev
```

The independent production artifact is `website/dist/`. It serves static assets and verified JSON; no Python process, local database, raw CSV or Power BI Desktop is required at serving time. The website does not refresh sources during deployment. Node/npm build prerequisites and Vercel settings are documented in the website README.

### Reproducing the analytical baseline

Full ingestion/analysis reproduction requires the **original four raw snapshots**, matching provenance, compatible Python/SQLite and the explicit selection. Raw CSVs and local databases are intentionally excluded from Git. The technical README provides a disposable-output recipe; it does not silently redownload today's resource to stand in for frozen bytes. Current downloads, source revisions and promotion of a new analytical selection are separate tasks.

Review [reproduction instructions](https://github.com/ishtiyak-ahmed/ttc-delay-patterns#setup-and-reproduction), [storage/snapshot contracts](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/snapshot_versioning.md), [cleaning rules](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/cleaning_validation_rules.md), [core findings](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/reports/core_analytical_findings.md) and [temporal evidence](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/reports/temporal_persistence_evidence.md). The actual approved snapshot identifiers and hashes are available above and in the website's derived evidence.

### Publication gate

Windows validation is owner-confirmed. Before replacing production, integrate and inspect the actual Windows-saved final source and authentic captures with source/checkpoint metadata and alt text, complete final editorial/privacy review, then separately approve source publication and deployment. Neither the existing TTC deployment nor its URL is changed by this preparation phase.
