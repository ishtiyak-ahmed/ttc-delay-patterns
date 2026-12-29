# Final Power BI captures — provenance and maintenance

All three owner-supplied final captures are integrated. They were visually identified by their page titles and Bus/all-period context, then copied unchanged from the supplied Downloads files:

| Page | Original filename | Website file | Native dimensions |
| --- | --- | --- | --- |
| Frequency vs. Duration | image(20261229-145355).webp | 01-frequency-duration.webp | 2048×1170 |
| Concentration & Persistence | image(20261229-145414).webp | 02-concentration-persistence.webp | 2048×1169 |
| Explore & Data Quality | image(20261229-145422).webp | 03-explore-quality.webp | 2048×1169 |

The source checkpoint is the actual Windows-saved `TTC_Final_Windows_Project.zip`, SHA-256 `a876b3988dac4c2c798a25f282f66bdf6f16d1272ce151cf00f4245c933522ef`. The source project and the runtime confirmation are documented in `power_bi/final_project/`.

Original WebP bytes and embedded colour profiles are preserved. The captures are slightly taller than 16:9; they are displayed at their intrinsic aspect ratios. No crop, conversion, resampling or artificial upscaling was applied. The page preview scales down naturally; enlargement shows the original 2048px-wide image in a keyboard-scrollable viewport. Captions and alt text state Bus/all reporting months, January 2025–August 2026. They are static evidence, not an embedded interactive report.

`website/src/data/report-captures.json` records original names, exact dimensions, hashes, context, captions and source checkpoint. The website copies live in `website/public/report-captures/`. `python3 -B website/tools/check_report_captures.py` checks the three hashes, real PNG/WebP headers and dimensions. It does not infer authenticity from pixels: the owner supplied/confirmed the final captures and Windows validation.

For an explicitly approved future replacement: preserve the old evidence; use an authentic capture from the accepted Windows project; inspect it for context and private account/file information; retain its original bytes and natural dimensions; update the manifest hash/caption/alt text and source checkpoint; run the capture checker and frontend checks; inspect desktop/mobile enlargement. Do not force 16:9, use a mockup, silently improve an image or claim a new runtime pass from a screenshot alone. Do not expose local Windows paths or account-state files.

The preceding pending-capture procedure is superseded by this completed integration. No upload or deployment occurs when these files are prepared.
