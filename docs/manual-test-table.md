
# Execution Results / Manual Test Table

## Manual Test Table

| # | Test Case | Command / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Display only online servers located in Asia | Read 5 records and displayed Asia-Disk, Asia-Network, and Asia-CPU. | PASS |
| 2 | Alternative CSV input | `python -m src.main --input data/sample_input.csv` | Apply the same filtering rules to the alternative CSV | Read 5 records and displayed 3 matching servers. | PASS |
| 3 | Empty input file | `python -m src.main --input data/empty.csv` | Display a clear error without an unhandled traceback | Displayed `Error: No columns to parse from file` without a traceback. | PASS |
| 4 | Missing input file | `python -m src.main --input data/nope.csv` | Display a clear error identifying the missing file | Displayed a file-not-found error without an unhandled traceback. | PASS |
| 5 | Excel output | `python -m src.main --excel output/servers-review.xlsx` | Create an Excel file containing only matching servers | Created the Excel file successfully with 3 filtered records. | PASS |
| 6 | Excel file verification | `Test-Path output/servers-review.xlsx` | Confirm that the Excel file exists | Returned `True`. | PASS |
| 7 | Automated tests | `python -m pytest -v` | All automated tests pass | 11 tests passed. | PASS |

## Automated Tests

Command:

```bash
python -m pytest -v
```

Latest verified result:

```text
11 passed in 0.07s
```

The automated tests cover:

- Server name formatting.
- Filtering online servers in Asia.
- Preserving the original input records.
- Case-insensitive filtering.
- No matching servers.
- Missing required fields.
- Rejecting `None` values.
- Rejecting empty strings.
- Rejecting whitespace-only values.
- Rejecting `NaN` values.
- Empty input records.

## Current Application Behavior

- Default input: `data/servers.csv`
- Required CSV columns: `name`, `region`, `status`, `cpu_usage`
- Input records: 5
- Matching records: 3
- Filtering rule: region must be Asia and status must be online.
- Filtering is case-insensitive.
- Records with missing or empty required values are rejected.
- Terminal output: server name, region, status, and CPU usage.
- Excel export: Supported through the `--excel` option.

## Notes

- Servers outside Asia are excluded.
- Offline servers are excluded.
- Filtering is case-insensitive.
- Missing CSV columns produce a clear error.
- Missing required record values produce a clear error.
- Missing input files produce a clear error.
- Empty CSV files produce a clear error without an unhandled traceback.
- Empty input records produce an empty result without crashing.
- Excel export preserves the filtered server records.
