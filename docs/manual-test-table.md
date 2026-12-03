# Execution Results / Manual Test Table

## Manual test table

| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main --input data/sample_input.csv --config config.yaml` | Table with records above the threshold | Read 5 records, kept 3 records, average 86.0, highest Disk (92). | Yes |
| 2 | Empty input file | `python -m src.main --input data/empty.csv --config config.yaml` | Clear message, no crash | Crashed with pandas.errors.EmptyDataError: No columns to parse from file. | No |
| 3 | Missing input file | `python -m src.main --input data/nope.csv --config config.yaml` | Clear message naming the file | Crashed with FileNotFoundError: data/nope.csv. | No |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Empty table, count 0, no crash | Read 5 records, kept 0 records, average 0.0, highest n/a. | Yes |
| 5 | Excel output | `python -m src.main --input data/sample_input.csv --config config.yaml --excel output/results.xlsx` | Excel file created successfully | Created output/results.xlsx (4,906 bytes). | Yes |
| 6 | Automated tests | `python -m pytest` | All tests pass | 3 passed in 0.03s. | Yes |

## Automated tests

Command: `python -m pytest`

Result: 3 passed in 0.03s

## Known limitations

- Empty CSV files cause pandas.errors.EmptyDataError.
- Missing input files cause FileNotFoundError.
- Error handling for these cases has not yet been implemented.