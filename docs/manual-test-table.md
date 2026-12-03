
# Execution Results / Manual Test Table

## Manual Test Table

| # | Test Case | Command / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Read server CSV and display records with scores at least 70 | Read 5 records, kept 4, average 85.8, highest Asia-Disk (92). | PASS |
| 2 | Empty input file | `python -m src.main --input data/empty.csv` | Display a clear error without an unhandled traceback | Displayed `No columns to parse from file`. | PASS |
| 3 | Missing input file | `python -m src.main --input data/nope.csv` | Display a clear error identifying the missing file | Displayed a clear file-not-found error. | PASS |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Display an empty result without crashing | Previously verified: 0 records kept, average 0.0, highest n/a. | PASS |
| 5 | Excel output | `python -m src.main --excel output/servers.xlsx` | Create an Excel file containing filtered records | Created `output/servers.xlsx` with 4 records. | PASS |
| 6 | Automated tests | `python -m pytest -v` | All automated tests pass | 3 tests passed in 0.04 seconds. | PASS |

## Automated Tests

Command: `python -m pytest -v`

Result: 3 passed in 0.04 seconds.

## Current Application Behavior

- Default input: `data/servers.csv`
- Minimum score: 70
- Input records: 5
- Records kept: 4
- Average score: 85.8
- Excel export: Supported through the `--excel` option.

## Notes

- Empty CSV files are handled with a clear error message.
- Missing input files are handled with a clear error message.
- The application uses score-based filtering.
