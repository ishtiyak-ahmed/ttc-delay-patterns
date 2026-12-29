# Publication release verification

## Release contents

The current publication source contains the completed Python/SQLite/SQL workflow and historical analytical evidence, the ten approved reporting exports, the actual Windows-saved Power BI project, and the crimson publication website with Technical Notes. The current Power BI source of record is `power_bi/final_project/`; it preserves the owner's report formatting, 54 DAX definitions, 13 relationships, duration label and three enabled page-specific Reset bookmarks.

Earlier private report-generation drafts, transfer ZIPs, SDK/build outputs and backup repositories remain in the separate authoring workspace. They are intentionally not copied into this release as a competing report version. Their work is represented by the final inspectable Windows source, canonical DAX, model comparison records, source provenance and regression tests. Existing tracked milestone reports and website v0.1/v2 evidence remain at their established paths.

## Preserved contracts and privacy audit

- All ten approved reporting CSVs, typed audit and manifest are unchanged. Totals remain **176,004 recorded incidents / 2,740,515 recorded delay minutes / 49,830 zero-minute records**. All four selected source snapshots remain explicit.
- The 108-file portable Windows project differs from the original only in the ExportFolder parameter value, which is empty and required. Seven cache/platform files are excluded; report/bookmark/resource bytes are retained. The original return remains private.
- The three authentic WebP captures retain exact original bytes, colour profiles, 2048×1170 / 2048×1169 / 2048×1169 dimensions and Bus/all-period context. No crop, conversion, resampling or artificial upscaling was applied.
- Raw CSVs, databases, private archives/backups, credentials, `.pbi`, `.platform`, dependency directories and generated build/cache outputs are excluded. Historical tracked QA screenshots are retained as evidence rather than treated as newly generated build artifacts.
- Candidate scans found no real personal filesystem paths, private keys or credential patterns. Matches were privacy-test regular expressions and the official public TTC contact `opendata@ttc.ca`; these are retained. The largest approved artifact is the 5.46 MB typed reporting audit, required by the bundle contract; no file approaches GitHub's size limit.
- Git attributes disable automatic line-ending conversion for the checksum-bound repository, so Windows checkouts preserve the committed source, references and exports. Scoped whitespace rules retain the native Windows report's CRLF/final blank lines and verbatim upstream font licence; normal whitespace checks remain enabled elsewhere. A Windows-style checkout with `core.autocrlf=true` is checked against committed bytes. Committed report hashes match all 108 reviewed files.
- Current README/index/report guides point to the final source and separate current checks from historical handoffs. Historical validation records are not rewritten to invent runtime evidence.

## Executed regression checks

The complete publication checkout passes **94 offline tests**. The separate original authoring checkout passes **118 tests**. These are distinct suites, not an aggregate test count or a claim that the private authoring drafts are part of the release.

Read-only source, evidence and capture checks pass. TypeScript, ESLint and the Vite production build pass. The source verification checks 108 file hashes, 3 saved bookmarks, 3 enabled distinct Reset targets, model inventory and absence of machine-local source data. Original evidence bytes and numerical projections are unchanged.

Commands from the repository root:

```sh
python3 -B -m unittest discover -s tests -q
python3 -B scripts/verify_final_power_bi.py
python3 -B scripts/export_website_evidence.py --check
python3 -B website/tools/generate_publication_assets.py --check
python3 -B website/tools/check_report_captures.py
npm run typecheck --prefix website
npm run lint --prefix website
npm run build --prefix website
git diff --check
```

Microsoft metadata parsing/round-trip passed for original and portable Windows source: compatibility 1606, 10 tables, 89 columns, 54 matching expressions, 13 relationships and ten Import partitions. Exact current report JSON Schema coverage remains partial because the official visualContainer 2.14.0 URL returns 404 and published bookmark 2.1.0 omits a Desktop-saved option. The validated Windows definitions are retained rather than down-versioned to force a schema pass.

## Windows evidence and hosting boundaries

The owner confirms refresh/save-reopen, navigation/synchronized filters/independent panels/Reset buttons, Bus/LRT/coverage/cohort behavior, 128 matching expected query rows, 66 acceptance checks, all 54 measures without errors and the four original query passes. These are user-confirmed Windows outcomes, distinct from local metadata, Python, browser and hosting checks. No additional Desktop runtime was invented.

The existing Vercel project is **ttc-delay-patterns**, linked to `ishtiyak-ahmed/ttc-delay-patterns`, framework Vite and configured Node **26.x**. The authenticated production snapshot is deployment `dpl_GXakeWYZtWmcvEhtqFPUMQZxkk6X`, built from `main` at `04c2267168a7c261eaa63d4f43f294822f417214`, serving `ttc-delay-patterns.vercel.app`. The production HTML baseline was recorded before release operations. No custom environment or domain is mapped to the publication branch in the inspected API results.

The connector does not expose the configured Production Branch field or complete root/build settings. The owner explicitly confirmed **Production Branch = main** in the TTC project settings before the publication-branch push; this is separate from the matching production deployment metadata. Feature previews must use the existing project, Root Directory `website`, Vite, `npm ci`, `npm run build` and output `dist`, with no new environment variables or external data service. A deployment-scoped build override may be used without changing project-wide production settings.

Production merge, promotion, alias reassignment and deployment with a production target require separate approval. The feature branch is `codex/ttc-publication-website`; `main`, the v0.1 tag and existing production URL are preserved. A preview deployment is a review artifact, not approval to change production. The final commit, preview URL/status and remote browser verification are reported in the release handoff after these operations.
