# Execution Results / Manual Test Table

## Manual Test Table

| # | Test Case | Command / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Normal input | `py -3.13 -m src.main` | Read the CSV and display only online servers in Asia | Read 5 records and displayed 3 online Asia servers | PASS |
| 2 | Asia online filtering | `data/servers.csv` | Exclude offline servers and servers outside Asia | Asia-Network and Europe-CPU were excluded | PASS |
| 3 | Missing input file | `py -3.13 -m src.main --input data/nope.csv` | Display a clear error for the missing file | Not tested yet | NOT TESTED |
| 4 | Empty input file | `py -3.13 -m src.main --input data/empty.csv` | Handle an empty CSV without an unhandled traceback | Not tested yet | NOT TESTED |
| 5 | Excel output | `py -3.13 -m src.main --excel output/servers.xlsx` | Create an Excel file containing filtered server records | Not tested yet | NOT TESTED |
| 6 | Automated tests | `py -3.13 -m pytest -v` | All automated tests pass | 3 tests passed | PASS |

## Automated Tests

Command:

```bash
py -3.13 -m pytest -v
```

Result:

```text
3 passed
```

The automated tests check:

- Server name formatting.
- Filtering online servers in the Asia region.
- Counting server records.

## Current Application Behavior

- Default input: `data/servers.csv`
- Required CSV columns: `name`, `region`, `status`, `cpu_usage`
- Filtering rule: region must be Asia and status must be online.
- Sample input records: 5
- Matching records: 3
- Terminal table output: Supported.
- Excel export: Supported through the `--excel` option.

## Notes

- Offline servers are excluded.
- Servers outside the Asia region are excluded.
- The application displays the number of matching online servers in Asia.
- The configuration file provides the terminal table title.