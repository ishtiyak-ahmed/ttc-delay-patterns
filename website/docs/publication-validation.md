> **Historical Phase 4 checkpoint.** Final owner-confirmed Windows validation, actual source/captures and the crimson revision are documented in [final-publication-integration.md](final-publication-integration.md). Counts/status below describe the earlier checkpoint.

# Phase 4 publication implementation — validation

## Isolation and preservation

Work was performed on `codex/ttc-publication-website`, an isolated worktree from public baseline commit `04c2267168a7c261eaa63d4f43f294822f417214`. The original `codex/ttc-power-bi-semantic-model` working directory, including its uncommitted private report work, was left intact. No commit, stage, push, merge, tag change or deployment was performed.

A before/after SHA-256 inventory of **312 original files** has **zero differences**. It covers all four raw CSVs, both local databases, 167 `bi/` files, approved reporting exports, analytical scripts/SQL, original website source and relevant documentation/evidence. Independently, all frozen bundle hashes and the original evidence adapter bytes reconcile. The isolated worktree changes only publication source/assets/docs, focused website tests, minimal root README status pointers and the dependency-ignore rule. Original manuscripts and analytical artifacts remain preserved.

## Executed checks and actual results

| Check | Result |
| --- | --- |
| Original project: `python3 -B -m unittest discover -s tests -q` | **112 pass**; confirms existing private Power BI project tests remain intact |
| Website worktree: same unittest command | **88 pass**; public-baseline tests plus six focused publication tests; this separate branch does not contain private Power BI implementation/tests |
| `python3 -B scripts/export_website_evidence.py --check` | Pass; existing evidence/adapter unchanged |
| `python3 -B website/tools/generate_publication_assets.py --check` | Pass; seven deterministic SVGs, frozen export checksums, supplemental quality/rank/coverage values |
| `python3 -B website/tools/check_report_captures.py` | Pass: three placements, zero verified captures; authenticity remains a human/Windows gate |
| `npm run typecheck`, `npm run lint` from website | Pass, no warnings |
| `npm run build` from website | Pass; two HTML entries and separate maintained-narrative chunks; no build warnings |
| `git diff --check` | Pass |
| Production file inventory/privacy scan | 16 files; no personal absolute paths, credential-pattern matches, localhost URLs, raw CSVs, database, PBIP/PBIX, Python, archive or source-map output |

Node 26.7.0 / npm 11.19.0 were used with the existing installed dependencies; none were installed or changed. An ignored local dependency symlink was used for validation. It is not a publication asset. A single `localhost` word in bundled dependency code is a file-URL error message, not a URL, resource, link or network dependency. The production site was served from `dist` by an independent static server with no pipeline/database process.

A temporary TypeScript syntax error while adding keyboard focus handling was corrected before final type/lint/build/test/browser verification. An overly broad first build scan flagged the harmless dependency error-message word above; inspection confirmed no local-host link or asset. Neither is an outstanding failure.

## Actual rendered-browser checks

Installed Google Chrome was run in an isolated, unauthenticated profile against the production build. The normal computer-use helper was unavailable, so actual Chrome rendering was inspected through its local debugging interface. Screenshots are actual browser output, not mockups. The same browser was used to inspect the finalized RetailJourney reference and the existing public TTC/GitHub baseline.

- **12 viewport/page cases:** article and Technical Notes at 1440, 1024, 768, 390, 360 and 320 px. Each has eight sections, loaded Source Sans 3, no page-wide horizontal overflow, no duplicate IDs and no broken same-page anchors.
- Desktop publication grid follows the final reference: 856 px article, 64 px gap, 232 px contents within the 1,216 px box including padding. Body type is 18 px. SVG details can enlarge; narrow previews/tables intentionally pan rather than shrink their labels into illegibility.
- Mobile menu opens/closes; mobile hierarchical contents opens, navigates to the chosen section, closes and moves focus to that section. Direct article/notes hashes and notes refresh resolve after Markdown rendering. Immediate jumps avoid long smooth-scroll delays; target headings remain below the sticky header/contents controls.
- Scroll-based active-section highlighting works and keeps its current sidebar item visible without moving the article.
- Actual pointer/keyboard checks open enlargement, focus Close, retain Tab focus inside the dialog, close with Escape and restore focus to the figure button. The enlargement viewport is focusable for keyboard panning. The native modal makes background content inert.
- All three pending report placements remain exactly 16:9 and their text fits at the tested mobile width. They explicitly state final acceptance/captures are pending; no mockups or old screenshots are substituted.
- Reduced-motion preference produces automatic rather than animated scrolling. Keyboard focus indicators, headings, landmarks, captions, textual evidence/contract alternatives and exact-value tables were inspected.
- Final page/asset inspection recorded **zero browser runtime exceptions, failed network loads or HTTP error responses** in the local viewport matrix.
- Private screenshots include full-page article/notes, desktop title/findings/architecture/grains/model/report/enlargement, and mobile title/menu/contents/figure/notes/capture placements.

These checks do not establish a full independent WCAG certification, screen-reader usability on every platform, Safari/Firefox behavior, actual Vercel hosting or final Windows Power BI rendering. No such runtime was fabricated.

## Content/evidence and remaining gates

[The coverage map](publication-coverage.md) reconciles all approved article/notes sections, substantive numerical claims, seven figures and factual corrections to repository evidence. The report contract was read from actual local Phase 3E evidence: 10 tables, 13 active single-direction relationships, 54 measures, and its documented 112-test/83-schema/114-binding checkpoint. Relative source names/checksums are preserved in the allowlisted metadata; private report packages are neither linked as public downloads nor bundled.

The source dictionaries, 342 official descriptions, 137 fallback entries, source keys, 176,004 records, 2,740,515 minutes and 49,830 zeros are unchanged. No new cleaning, family inference, exposure normalization, dashboard calculation or statistical analysis was introduced.

Remaining substantive publication work: final Phase 3E Windows acceptance (including native reset/series/rendering/interaction checks), three authentic accepted captures and final editorial approval. Optional Portfolio/public-report URLs remain explicit pending items. The existing production URL/deployment is unchanged. Follow [capture integration](report-capture-integration.md) and [publication checklist](publication-checklist.md); the existing Vercel project should later deploy from `website/` only after separate approval.
