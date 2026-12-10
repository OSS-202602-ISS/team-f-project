# Execution Results / Manual Test Table

## Manual Test Table

| # | Test Case | Command / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Read server CSV and display records with scores at least 70. | Read 7 records, kept 6, average 84.3, highest Asia-Disk (92). | PASS |
| 2 | Empty input file | `python -m src.main --input data/empty.csv` | Display a clear error without an unhandled traceback. | Previously verified: displayed `No columns to parse from file`. Not rerun after latest merge. | Previously PASS |
| 3 | Missing input file | `python -m src.main --input data/nope.csv` | Display a clear error identifying the missing file. | Previously verified: displayed a clear file-not-found error. Not rerun after latest merge. | Previously PASS |
| 4 | Threshold keeps nothing | Set `min_score: 999` in a temporary config file. | Display an empty result without crashing. | Previously verified: 0 records kept, average 0.0, highest n/a. Not rerun after latest merge. | Previously PASS |
| 5 | Excel output | `python -m src.main --excel output/servers.xlsx` | Create an Excel file containing filtered records. | Created `output/servers.xlsx`; verified 6 data rows with `name` and `score` columns. | PASS |
| 6 | Automated tests | `python -m pytest -v` | All automated tests pass. | 3 tests passed. | PASS |

## Automated Tests

Command: `python -m pytest -v`

Latest verified result: 3 tests passed.

## Current Application Behavior

- Default input: `data/servers.csv`
- Minimum score: 70
- Input records: 7
- Records kept: 6
- Records rejected: 1
- Average score: 84.3
- Highest-scoring record: Asia-Disk (92)
- Excel export: Supported through the `--excel` option.
- Latest Excel export: 6 data rows verified.

## Notes

- The application uses score-based filtering.
- Records with scores below the configured minimum are excluded.
- Empty input and missing input error handling were tested previously; those cases should be rerun before final submission.
- The Excel export was tested and its contents verified after the latest data update.
