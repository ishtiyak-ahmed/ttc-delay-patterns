# TTC Delay Patterns — publication website

A self-contained React, TypeScript, Vite and Tailwind publication. The case study is rendered from `content/ttc-publication.md`; `content/technical-notes.md` supplies the separate Technical Notes page. The prior v0.1/v2 manuscripts and evidence remain preserved. No Python process, database, credentials or running development computer is required to serve the production build.

## Run locally

Use the Node version supported by the locked Vite package (Node 22.12+ or the supported 20.19 line). The current local verification used Node 26.7.0 and npm 11.19.0.

```sh
cd website
npm ci
npm run dev
```

Open the printed URL. Both `/` and `/technical-notes.html` are actual HTML entry points. Production checks:

```sh
npm run typecheck
npm run lint
npm run build
npm run preview
```

The build includes the maintained narrative, small aggregated evidence, seven local SVG figures, Source Sans 3 and its OFL licence, and the favicon. It does not bundle source CSVs, SQLite files, Python tooling, PBIP/PBIX files, private transfer packages or the approved reporting CSV bundle. No outside-root source access or environment variables are needed. The dependency lockfile is retained; no dependency was added for this publication revision.

## Content, evidence and review

- [Publication content/evidence coverage](docs/publication-coverage.md) maps all eight article sections, eight notes sections, figures, corrections and supporting evidence.
- [Final validation and release gates](docs/final-publication-integration.md) distinguishes executed checks, owner-confirmed Windows results and the exact-schema coverage limitation. The prior [Phase 4 record](docs/publication-validation.md) is historical.
- [Report capture integration](docs/report-capture-integration.md) explains the three original captures at their native aspect ratios, their manifest and maintenance procedure.
- [Release verification](docs/release_readiness.md) records current checks and preview/production boundaries. [The publication checklist](docs/publication-checklist.md) describes the controlled deployment procedure for the existing TTC project.

The existing read-only adapter and `src/data/evidence.json` remain unchanged. `tools/generate_publication_assets.py` verifies frozen bundle hashes and creates deterministic supplemental projections/figures. Neither introduces cleaning, code-family inference or new statistical definitions. `src/data/report-build.json` is an allowlisted, relative-path-only record of the final Windows source, separately labeled historical programmatic checkpoints and owner-confirmed runtime results; it does not expose private report files or infer a hosted runtime result.

From the repository root:

```sh
python3 -B scripts/export_website_evidence.py --check
python3 -B website/tools/generate_publication_assets.py --check
python3 -B website/tools/check_report_captures.py
python3 -B scripts/verify_final_power_bi.py
python3 -B -m unittest discover -s tests -q
```

The checked-in pages and assets build independently of those Python commands. `--check` validates deterministic evidence without rewriting it. Generating candidate publication assets is a deliberate authoring operation using the frozen approved bundle, not a live website data feed. Do not regenerate the underlying pipeline or exports to update the site.

## Vercel settings — existing project

| Setting | Value |
| --- | --- |
| Existing Git repository | `ishtiyak-ahmed/ttc-delay-patterns` |
| Root Directory | `website` |
| Framework Preset | Vite |
| Install Command | `npm ci` |
| Build Command | `npm run build` |
| Output Directory | `dist` |
| Node version | 26.x (authenticated existing-project setting; local checks used 26.7.0) |
| Environment variables | None |
| Include source files outside Root Directory | Off |

Use the **existing** Vercel project to retain the current production URL. No new project, domain, route rewrite or server is required. The two pages use physical HTML paths and hash anchors. Test direct navigation and refresh at `/technical-notes.html#power-bi` as well as the article's existing shared anchors. There is no client-side `/technical-notes` route that requires a catch-all rewrite.

Feature-branch commits must create **Preview** deployments, never replace the production alias. Confirm the existing Vercel project's production branch and domain settings before pushing. Use the existing project and the settings above; inspect the preview before any separately approved merge or production promotion. Do not deploy with a production target or change the current production URL as part of preview review.

The owner-confirmed final Windows-saved project is preserved in `../power_bi/final_project/`, with only its personal ExportFolder value emptied and cache/platform files excluded. Three original WebP captures are integrated byte-for-byte at native aspect ratios. See [the final integration/validation record](docs/final-publication-integration.md). The older Phase 4 validation document is retained as a historical checkpoint. No Power BI embed or public report URL is invented. The crimson identity retains the approved publication layout and separate blue/red analytical colours. The Portfolio navigation retains its explicit pending treatment. A successful website build establishes static-site readiness, not Power BI runtime acceptance or a completed Vercel deployment.
