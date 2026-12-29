# Final publication integration and verification

## Implementation and authoritative input

All work remains uncommitted on **codex/ttc-publication-website**, in the existing publication worktree based on `04c2267168a7c261eaa63d4f43f294822f417214`. The original Power BI authoring worktree and its existing work/history remain intact. No push, merge, deployment or current-production change occurred.

The authoritative input is the owner-confirmed **TTC_Final_Windows_Project.zip**, SHA-256 `a876b3988dac4c2c798a25f282f66bdf6f16d1272ce151cf00f4245c933522ef`. Its CRC passes. It is the actual Windows-saved return containing three working bookmarks, enabled native Reset actions, final button alignment and formatting. No older Phase 3E package, generator output or mockup was substituted.

The prospective public copy is `power_bi/final_project/`. It preserves **108 original source files**, with only one member edited: the personal ExportFolder value is empty and required. Seven cache/platform files are omitted. All report, visual, bookmark, resource and other model bytes are unchanged. The original ZIP/captures and the pre-integration website were preserved privately. Source provenance records original/portable member hashes and excluded paths without publishing personal path values.

The Microsoft metadata parser confirms **10 tables, 89 columns, 54 matching DAX definitions, 13 active single-direction relationships, ten Import partitions and the existing duration-label attribute** for both original and portable source. Desktop's saved compatibility level **1606** is retained. The earlier expected-contract level 1600 initially failed; inspecting the actual saved level established the upgrade, and the comparison input was adjusted to the actual source rather than down-versioning the model. Parse/serialize/reparse fingerprints match within each source version. Original and portable fingerprints differ because ExportFolder differs.

`power_bi/measures.dax` is synchronized to the already verified Windows definitions. This brings the earlier public-template union/Coverage Note corrections into agreement with the final source; it adds no new measure or analytical rule. All 54 expressions, formats and visibility settings match the owner-saved model. The final project is authoritative over old import/build handoff templates. No generation tool was run over the Windows return.

## Website and editorial changes

- The approved RetailJourney publication structure, Source Sans 3, 856px article / 232px sidebar / 64px gap, spacing, hierarchical contents, eight article sections and eight Technical Notes sections are retained.
- TTC identity: header **#9F1833**, links/active contents **#B20D35**, headings **#282C34**, soft backgrounds **#F4F5F7**, white page. Header navigation remains white for contrast. Analytical records/minutes remain distinct blue/red; the dashboard captures are untouched.
- The flagship **7.13% of Bus records versus 40.28% of recorded Bus minutes** appears near the beginning of Project Overview, before engineering detail and dataset scope. Existing findings, supporting EFO/line/LRT evidence, definitions and caveats remain substantive.
- The concentration preview has a mobile-specific labeled bar layout with the same actual shares and common zero-based 0–50% scale. Exact tables and full SVG enlargement remain available. A browser review caught an inherited broad span selector hiding the bars; it was narrowed to the Enlarge label. Visible bar colours and proportional widths were then checked at 320/360/390px.
- Three original owner-supplied WebP captures replace the pending slots. Page titles and Bus/all-period context were visually inspected. Dimensions are **2048×1170**, **2048×1169**, **2048×1169**. Original bytes, colour profiles and aspect ratios are preserved; no conversion, crop, resampling or artificial upscaling. Modal inspection displays the actual 2048px native image in a keyboard-scrollable viewport.
- The article, notes, metadata and footer distinguish completed owner-confirmed Windows validation from local programmatic checks. Obsolete pending-validation notices were removed from the current rendered site. Historical checkpoint records remain labeled as historical. The conclusion emphasizes results and engineering, retaining methodological limits.
- Source/data provenance, duration-vs-frequency distinctions, uncertainty, overlap/union logic, LRT coverage qualifications and reproduction requirements remain intact. No new source download, cleaning, code-family inference, analytical transformation, schedule analysis or statistical method was added.

## Windows runtime evidence — owner-confirmed

The owner confirms:

- Successful refresh and save/reopen.
- Navigation, synchronized filters, independent Code/Line panels and Reset buttons passed.
- Bus/LRT values, reporting coverage and cohort behavior passed; monthly code-share series renders connected lines.
- All **128 rows** from monthly union, ranking, duration-label and code-series queries matched expected results.
- All **66 acceptance checks** passed; all **54 measures** evaluated without errors; the four original validation queries passed.

These are user-confirmed results. No additional Desktop execution, version number, output table or test result was invented. Browser/image inspection and SDK metadata validation do not become DAX/M runtime tests. Emptying the public parameter requires a future user to configure their own approved CSV folder before refreshing; the original personal Windows working copy was not altered.

## Executed programmatic verification

| Check | Actual result |
| --- | --- |
| Complete publication worktree Python suite | **94 pass**, including six new supplied-source/capture/runtime-provenance regressions |
| Complete original Power BI worktree suite | **118 pass**, original authoring/pipeline work unchanged |
| Frontend type check / lint / production build | Pass, no warnings; Node 26.7.0 / npm 11.19.0, existing locked dependencies, none installed |
| Existing evidence adapter and figure checks | Pass; original evidence JSON bytes and all numerical supplemental evidence unchanged; only presentation SVG hashes change |
| Final source verifier | 108 source hashes, 3 saved bookmarks, 3 enabled distinct page Reset destinations, model inventory, no private path/cache/credential patterns |
| Original/portable official metadata parsing | Both pass with the saved 1606 compatibility, unchanged 54 DAX definitions, 13 relationships and ten M imports; no local execution |
| Capture verification | 3 original WebP hashes/dimensions match; original ratios intentionally not forced to 16:9 |
| Numerical reconciliation | **176,004 records / 2,740,515 recorded minutes / 49,830 zeros**; unchanged approved bundle and source selections |
| Privacy/build inspection | No personal path, credential pattern or localhost URL in production output; no CSV, database, Power BI binary/model, Python, archive or source map bundled |
| Preservation | 51 protected website-worktree evidence/pipeline/data files unchanged; original raw CSVs/databases/approved exports/pipeline hashes unchanged; original return/capture bytes preserved |
| Git hygiene | Diff whitespace check passes; index empty; no history, tag, remote or production change |

The production artifact contains 19 static files, including the three originals. Neither Python, SQLite, raw data nor a running personal computer is required to serve it. Power BI source lives outside Vercel's website root and is not bundled.

## Actual browser/accessibility review

An isolated installed Chrome profile inspected the production build, not a mockup. Both pages were reviewed at **1440, 1024, 768, 390, 360 and 320px** (12 page/viewport cases): eight sections each, local font, no page-wide horizontal overflow, duplicate IDs or broken same-page anchors; all three captures load at correct ratios; no runtime exceptions, failed local requests or HTTP errors in the matrix.

Desktop active contents and mobile menu/contents navigation work. Direct Technical Notes hashes and refresh work. Actual pointer/keyboard checks confirm enlargement, Close focus, contained Tab cycling, Escape closing and focus restoration. Native capture enlargement is **2048×1170 displayed at 2048×1170** in a 1150px scroll viewport; mobile also uses native resolution. The figure viewer remains usable for the responsive chart. Reduced-motion preference is honored. Captions, descriptive alt text, semantic headings/landmarks, exact tables and focus indicators remain present.

Static text contrast: header white/crimson **7.92:1**, link crimson/white **7.00:1**, heading charcoal/white **14.00:1**. Colours supplement explicit labels. These checks are not a full WCAG certification or a claim about every screen reader/browser. Safari/Firefox and the actual future Vercel build were not executed here.

## Exact-schema coverage limitation

The Windows return uses visualContainer **2.14.0**. The exact official schema URL and Microsoft GitHub mirror return **404**. Of 87 schema-declared documents, ten other documents validate; 74 visual definitions lack the exact published schema; three bookmark definitions contain Desktop's `preserveNewVisualVisibility` option absent from the published **2.1.0** schema. This is recorded in `power_bi/final_project/validation/schema_coverage.json`.

No schema downgrade, field deletion or bookmark rewrite was used to manufacture a pass. The actual owner-validated source, preserved hashes, enabled bookmark references, official semantic-model checks and Windows confirmation remain separate evidence. Inherited hidden reset-setup annotations/tooltip text in the owner's saved source are retained with its bytes; enabled actions and owner-confirmed behavior determine current status. The website does not expose those historical strings as pending work.

## Remaining release decisions

Review the complete local implementation, source/privacy audit, manuscripts and private final review ZIP. The Portfolio URL remains genuinely unspecified; no public embedded report URL is fabricated. Exact schema coverage, broader browser/screen-reader testing and the hosting-environment build remain disclosed limits, not claims of a failed Windows runtime gate.

Only after explicit approval: review Git candidates, commit/push/merge the intended branch and deploy through the existing Vercel project with Root Directory `website`. Check automatic Git deployment settings first. The live `ttc-delay-patterns.vercel.app` deployment and URL remain unchanged. Follow publication-checklist.md; report-capture-integration.md records the completed originals and future maintenance procedure.
