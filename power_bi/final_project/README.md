# Final Windows-saved TTC Power BI project

This is the final, inspectable copy of the owner's final **Windows-saved and validated** project. It contains the actual three functioning reset bookmarks and final formatting. It was not regenerated from an earlier Phase 3E template or a mockup. This directory is the report source of record; older authoring templates are historical.

## Open reproducibly on Windows

1. Use Power BI Desktop with PBIP/TMDL/PBIR support and compatibility with the saved model's **1606** level. Keep the complete `project/` directory together; open `project/TTC_Delay_Patterns.pbip` in a separate working copy.
2. In **Transform data → Manage parameters**, set the required **ExportFolder** to the absolute local directory containing this repository's ten approved CSVs: `results/power_bi`. The checked-in value is intentionally empty; the author's personal Windows path is not supplied. Do not put a trailing directory separator in the parameter. No raw dataset or SQLite database is required for this report refresh.
3. Refresh, retaining the existing 10 tables, 89 columns, 54 measures and 13 relationships. The original model-only `DimDurationBand.duration_band_label` and original relationship keys remain intact. Do not paste duplicate measures or regenerate the project from an older authoring script.
4. The three Reset filters buttons already target the owner's captured bookmarks: Reset Overview, Reset Concentration and Reset Data Quality. Their saved state and geometry are unchanged. No manual bookmark reconstruction is required.
5. Normal local saves may recreate `.pbi/` caches and personal ExportFolder settings. Keep caches untracked, and restore the empty parameter before a future public commit. Preserve the original personal working copy privately.

## Preservation and privacy

Original ZIP SHA-256: `a876b3988dac4c2c798a25f282f66bdf6f16d1272ce151cf00f4245c933522ef`.

`source_provenance.json` records all member hashes, seven excluded cache/platform files and the single edited member. All report, bookmark, resource and other model bytes are identical to the Windows return. Repository Git attributes disable automatic line-ending conversion; scoped report rules also preserve native final blank lines, so cross-platform checkouts retain these hashes. Only the ExportFolder literal was emptied; the original ReadTtcCsv helper and ten import transformations were preserved. The 54 canonical expressions in `../measures.dax` were synchronized only after Microsoft's metadata parser confirmed all 54 against the Windows model. Earlier public-template union/Coverage Note definitions are superseded by these already validated corrections, not by a new analytical rule.

The original ZIP and captures remain private preserved evidence outside this source directory. The ZIP's cache and platform files are excluded. No PBIX, local database, token, personal path or account-state file is required here. The Desktop-saved compatibility upgrade from 1600 to 1606 is retained rather than forcing a down-version model.

## Verification and limits

From the repository root:

```sh
python3 -B scripts/verify_final_power_bi.py
python3 -B scripts/export_website_evidence.py --check
python3 -B -m unittest discover -s tests -q
```

`validation/model_original.json` and `model_portable.json` record actual Microsoft.AnalysisServices 19.120.4 metadata parsing/round-trip checks: ten tables, 89 columns, 54 matching DAX definitions, 13 active single-direction relationships, ten Import partitions and the existing display label. These are offline checks, not local M/DAX execution. Portable parameter configuration changes the metadata fingerprint; no other model/report content was edited.

`validation/windows_confirmation.json` records **owner-confirmed** refresh/save-reopen, navigation/sync/independent panels/resets, Bus/LRT/coverage/cohort checks, 128 expected query rows, 66 acceptance checks, 54 measures without errors and four original query passes. No Desktop version or additional execution results were invented.

Exact current JSON Schema coverage is limited: the official visualContainer **2.14.0** schema returns 404, and the published bookmark **2.1.0** schema lacks Desktop's saved `preserveNewVisualVisibility` option. Ten other documents validate; all 74 visuals and three bookmark bodies remain the actual owner-validated source. No version substitution or deletion was used to force a schema pass. `validation/schema_coverage.json` records this limitation separately from successful structural/hash checks and Windows confirmation.
