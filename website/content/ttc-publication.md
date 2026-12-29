**Bus MFDV diversion-coded records account for 7.13% of Bus records but 40.28% of recorded Bus minutes**.

[[figure:capture1]]

[Explore the complete three-page Power BI report](#report).

## Project Overview

**Research question: What changes when recorded TTC delays are examined through duration rather than incident frequency alone?**

As a regular TTC commuter, I wanted to investigate recurring disruption patterns beyond my own experience. Counting records seemed a natural starting point. It soon became clear that the most frequently reported category and the category accumulating the most recorded delay minutes could tell very different stories.

MFDV leads recorded minutes in all twenty study months, while leading incident frequency in only two. This contrast motivates the investigation below.

I built a local Python, SQLite and SQL workflow that preserves the published records, checks their interpretation and produces reproducible analytical outputs. The work spans source acquisition, lossless staging, curated validation, grain-aware SQL, official-code enrichment and Power BI reporting. The engineering is part of the investigation: a ranking is useful only if its population, denominator and source version can be explained.

The selected baseline contains **176,004 incident records, 2,740,515 recorded delay minutes and 49,830 zero-minute records** across Bus, Subway, Streetcar and LRT. Bus, Subway and Streetcar span January 2025–August 2026. LRT observations begin later, on December 7, 2025. These are source-record inventories, not comparable reliability rates.

[[figure:scope]]

The analysis keeps three questions separate: which categories are most frequent, which account for recorded duration, and whether their relative positions persist across months. It does not attempt to estimate passenger impact or assign a single reliability score to the TTC.

## What the Data Revealed

### Bus duration concentration and persistence

The strongest finding is a recurring difference between frequency and duration within the same Bus population. **MFDV**, whose accepted official description is **ON DIVERSION**, accounts for **7,288 records: 7.13% of Bus records but 40.28% of recorded Bus minutes**. Its 871,387 recorded minutes place it first by minutes in every one of the twenty study months. It leads incident frequency in only two months.

Records exceeding 60 minutes show a related concentration: **4,209 records, or 4.12%, account for 853,656 minutes, or 39.46% of Bus recorded minutes**. The threshold is an analytical grouping, not an official severity classification.

[[figure:concentration]]

These populations overlap. Their intersection contains **3,775 records and 777,169 minutes**; their union contains **7,722 records and 947,874 minutes**. Adding their individual totals would count the intersection twice. The comparison reveals where recorded minutes concentrate, not why the incidents lasted that long or how many passengers were affected.

The distinction also changes rankings. EFO leads full-period Bus frequency with 18,178 records, while MFDV leads duration. EFO remains present in all months but loses frequency leadership after March 2026: its April–August ranks are 5, 6, 6, 9 and 5. Presence, overall prominence and monthly leadership are different claims. [Ranking details and definitions](technical-notes.html#definitions).

### Subway zero-minute composition

**29,669 of 45,475 Subway records—65.24%—report zero minutes.** They count as recorded incidents while contributing zero to recorded duration. Their monthly share ranges from 59.67% to 72.75%, remaining a majority in all twenty months.

[[figure:subway]]

Removing these records would alter the population and substantially change a frequency-based account of Subway activity. Retaining them preserves the published evidence. It does not establish zero passenger impact, nor does it explain the reporting conventions that produced the zeros.

### Measure-dependent monthly rankings

The Subway raw line label **YU** leads incident frequency in all twenty months. **BD** leads recorded minutes in three: March 2025, March 2026 and April 2026. The other minute-leading months are YU. These are raw reported labels, not reconstructed route exposure or verified unique disruptions.

[[figure:persistence]]

Supporting comparisons reinforce the need to inspect the period. Bus **52 LAWRENCE WEST** leads both full-period measures, yet leads monthly frequency in only six months and recorded minutes in two. Streetcar **504 KING** leads counts in nine months and minutes in eleven; it is not a universal monthly leader.

LRT provides a particularly important qualification. EC has more full-period records than FW, while FW narrowly has more minutes. But FW first appears in December 2025 and EC in February 2026. Within the shared February–August 2026 window, EC leads both. A common calendar window still does not establish equal service exposure. The apparent full-period reversal is therefore supporting context, not a primary reliability finding. [Period-sensitive comparisons](technical-notes.html#definitions).

## From Source Data to Analysis

The workflow is an implemented local batch pipeline, not a continuously running service. Fixed source versions, explicit selection and checks at each boundary keep analytical changes distinguishable from source revisions.

[[figure:pipeline]]

### Source Ingestion and Snapshot Versioning

The four official Toronto Open Data CSV resources are preserved as original bytes with retrieval metadata and SHA-256 checksums. Resource identity and content identity form a snapshot boundary. A new file from the same resource can coexist with the earlier version; it is not blindly appended to the current population.

Lossless staging retains eleven original decoded source fields as text, including blanks and source `_id`. The traceability key is **snapshot plus parsed CSV record ordinal**. It is not a guess at a permanent real-world incident identifier. The original bytes remain authoritative for quoting, encoding and physical line endings. [Source identity and provenance](technical-notes.html#source-provenance).

### Pipeline Reliability and Recovery

Ingestion verifies the file against recorded provenance before accepting it. Registration, staged rows and the successful load receipt are transactional. A failed load leaves no accepted partial snapshot; an identical completed snapshot rerun verifies existing content without increasing the record count. Revised bytes receive a distinct snapshot identity.

The pipeline does not infer the authoritative current version from ingestion time. An explicit configuration chooses one validated snapshot per source resource. This avoids silently combining revisions of the same reporting period. Offline fixtures exercise interrupted loads, rollback and retry, checksum rejection, version coexistence and unchanged reruns. These are local transaction/recovery guarantees, not a claim of distributed orchestration or universal power-loss durability. [Recovery contract](technical-notes.html#ingestion-recovery).

### Curated Data and SQL Transformations

The curated layer parses eligible date, time and numeric values while leaving original staging values recoverable. It derives a calendar weekday separately from source Day, adds quality flags and exposes analysis-specific eligibility. A missing duration never becomes numeric zero. A code or line can be unsuitable for a category ranking while its record still belongs in the population total.

SQL then creates reconciled monthly, code, line and duration summaries. Each analytical partition independently agrees with the same selected source population. The reporting export bundle is frozen and checksummed. A separate read-only website adapter projects compatible values for the static case study; the website does not run Python, SQLite or Power BI when a reader opens it.

## Data Quality & Enrichment

Source inconsistencies are preserved rather than silently repaired. Validation identifies **655 weekday/date conflicts**, **1,777 missing line labels** and **one missing operational code**. Repeated non-ID field groups contain **770 candidate records**, including **387 occurrences beyond the first in each group**. Neither is an approved deletion count: similar rows are not proof of duplicate real-world incidents.

Operational codes also need interpretation. I pinned official, mode-specific TTC dictionaries and matched **source mode plus exact raw code**, rather than assuming a shared prefix or identical code meant the same thing across modes. Unsupported descriptions remain unresolved.

### Recovering descriptions without inventing meanings

A reviewed set of **56 mode/code entries** contained the same mojibake signature: U+00E2 U+0080 U+0093 in place of an en dash. Recovery is bound to the pinned reference version/checksum and exact allowlist. Strict reversible decoding must establish that only those dash sequences change; surrounding spelling, punctuation, whitespace and unrelated typos remain untouched. Original reference files are retained unchanged, and ambiguity/acceptance checks run again afterward.

[[figure:enrichment]]

Incident-weighted accepted-description coverage increases from **133,713 of 176,004 records (75.97%)** to **165,124 (93.82%)**: **31,411 additional records**. This differs from unique-code coverage: **342 of 479 mode/code entries** have accepted descriptions; **137 remain unresolved**.

For unresolved entries, `code_description` remains null and the separate display label says “Description unavailable.” The conflicting LRT EXVE description remains unresolved. No broad operational families are inferred. All source record, minute and zero totals reconcile before and after enrichment. Preserving uncertainty produces a more defensible model than inventing exact meanings or deleting difficult records. [Acceptance and recovery rules](technical-notes.html#code-enrichment).

## Modeling TTC Delay Records

The reporting layer is deliberately grain-aware. Mode-scoped `code_key` and `line_key` identities prevent identical raw strings from different datasets from being pooled accidentally. Shared month and mode dimensions support comparable selections within their documented coverage; category-specific dimensions filter only the appropriate fact.

[[figure:grains]]

| Analytical fact | One row represents | What it cannot supply |
|---|---|---|
| FactMonth | Mode × reporting month | Individual incidents or passenger exposure |
| FactCode | Mode × month × code_key | The joint distribution of codes and lines |
| FactLine | Mode × month × line_key | The duration-band distribution of a selected code |
| FactDuration | Mode × month × duration band × Bus-MFDV flag | Arbitrary raw-code × raw-line intersections |

These are **alternative aggregations of the same population**. Adding totals across facts would count the same records multiple times. Separate code and line margins cannot reconstruct which lines carried a selected code. The supported MFDV/long-duration intersection exists because FactDuration explicitly retains the Bus-MFDV flag, not because two independent margins can be joined.

Duration bands are mutually exclusive, including a separate zero band and an unavailable/ineligible band. Missing categories retain explicit members and record totals; eligible named-label ranking excludes the missing member without deleting its records. Each fact's grain, dimension keys and compatible additive totals are checked independently. [Grains, keys and SQL contracts](technical-notes.html#grains-sql).

## Analytical Methodology

### Analytical Definitions

A recorded incident count counts eligible source records in the selected snapshot population, including valid zeros and duplicate candidates. Recorded minutes sum eligible nonnegative `Min Delay` values. Average minutes divide that sum by duration-eligible records; zero share uses the same eligible denominator. Neither missing values nor unsupported filter contexts are substituted with zero. Medians computed from original records cannot be reconstructed by averaging exported monthly medians.

### Duration Concentration and Overlapping Groups

The >60-minute group and MFDV are separate attributes. Their union uses inclusion–exclusion, subtracting overlap once. Recorded minutes may themselves describe overlapping times, so even a correctly reconciled sum is not nonoverlapping network downtime. Long durations are retained without arbitrary caps; their concentration is an observation to investigate, not proof of operational error.

### Monthly Persistence and Rankings

Monthly rankings are calculated within a mode and month across eligible categories, retaining ties. The Power BI measures use descending Skip ranks. Category share denominators include the complete selected mode-period population, including missing categories, rather than only the displayed shortlist. Counting months at rank one establishes descriptive persistence; it is not significance testing, a causal effect or evidence of an intervention.

### Reporting Coverage

Bus, Subway and Streetcar have observed records on all 608 dates in their selected span. LRT has **267 observed dates within a 268-date span**, December 7, 2025–August 31, 2026. **January 23, 2026** is the within-span date without recorded rows. The period before first LRT observation is a different coverage issue, not that internal gap. Records on every date do not establish complete reporting; no records on a date do not establish zero-delay service.

### Interpretation Limits

The study cannot identify independently verified unique disruptions, passenger-minutes lost, equivalent reporting practices or exposure-adjusted reliability across modes. `Min Gap` is preserved separately and is not added to delay minutes; its operational meaning is not established uniformly across the four modes. Official code descriptions are reference labels, not independently verified causes. Service exposure, recording thresholds and changing reporting conventions remain unresolved. Future exposure-based analysis or monitoring would be additional work, not a feature implemented here.

## The Power BI Report

The report uses **10 tables, 13 active single-direction relationships and 54 existing DAX measures**. Three pages are implemented with native Power BI visuals, shared Mode/Month selection and guards that return BLANK for unsupported category combinations. A presentation-only duration label is added in the model without altering frozen CSV keys, rows or measures.

**The author confirms successful Windows Power BI Desktop refresh and save/reopen, navigation, synchronized filters, independent Code/Line panels and functioning reset buttons.** The three pages use native Power BI visuals. These are user-confirmed Windows results, distinct from programmatic definition checks. No public Power BI URL or embedded report is claimed.

[[figure:semantic]]

### Frequency vs. Duration

The executive page contains recorded incidents, recorded minutes, zero-minute share and average recorded minutes per eligible record. A native grouped duration-band comparison sits beside separate monthly count/minute trends. Controls preserve reporting-period context and unequal mode coverage.

[View the authentic Frequency vs. Duration capture at the top of this page](#report-page-1).

### Concentration & Persistence

The investigation page distinguishes a fixed full-period Bus finding from dynamic category ranks and monthly shares. Native code/line tables, chronological plots and the diversion/long-duration cohort comparison retain the original denominators, ranking universes and overlap logic. The author confirms that the previously disconnected monthly code-share series now renders as connected lines.

[[figure:capture2]]

### Explore & Data Quality

Code and Line selectors filter only their respective aggregate panels. Official descriptions and unavailable-description labels remain distinct. Missing-label indicators, actual reporting-gap dates, source coverage and provenance provide context without claiming incident-level drillthrough or a code-by-line intersection. Source-snapshot attributes are explicitly distinguished from month-filtered activity.

[[figure:capture3]]

## Evidence & Reproducibility

Reproduction starts with exact selected source versions, not an assumption that today's downloads match the study. Resource IDs, raw checksums and the frozen bundle manifest connect the figures to retained evidence. Ingestion/recovery tests, curated reconciliation, encoding tests and independent analytical partitions check different failure boundaries.

Programmatic source, schema, binding and reconciliation checks protect different failure boundaries from Desktop testing. Separately, the author confirms that **all 128 rows** from the monthly union, ranking, duration-label and code-series queries matched their expected results; **all 66 acceptance checks** passed; **all 54 measures** evaluated without errors; and the four original validation queries passed. These are user-confirmed Windows outcomes, not newly executed browser or Python tests. Bus/LRT values, reporting coverage and cohort behavior also passed the owner’s Windows checks.

Use the [public project source](https://github.com/ishtiyak-ahmed/ttc-delay-patterns), [snapshot policy](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/snapshot_versioning.md), [cleaning contract](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/cleaning_validation_rules.md), [reporting data contract](https://github.com/ishtiyak-ahmed/ttc-delay-patterns/blob/main/docs/power_bi_data_contract.md) and [Technical Notes](technical-notes.html#validation) to inspect the assumptions and execution requirements.

### Conclusion

Duration changes which recorded TTC categories deserve attention. Bus diversion-coded activity combines a modest record share with persistent recorded-minute leadership; Subway's zero-heavy composition and changing line leadership show why a single ranking is insufficient. The pipeline makes these distinctions inspectable by preserving uncertainty, fixing source versions and reconciling every alternative view.

The contribution is a connected chain of evidence: trustworthy source identity, lossless ingestion, explicit analytical grains, source-supported descriptions and reporting rules that respect what the available data can—and cannot—answer. The validated report carries the same analytical boundaries into an inspectable presentation of the findings.
