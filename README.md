# Student Server Status Tracker

**Team:** F
**Course:** Open Source Software
**Project Track:** Track A

## Project Overview

Student Server Status Tracker is a Python command-line application that reads server information from a CSV file, filters records based on a minimum score, displays the results in a terminal table, and optionally exports the filtered records to an Excel file.

## Features

- Read server records from a CSV file.
- Filter records using a configurable minimum score.
- Display filtered records in a formatted terminal table.
- Calculate the average score and identify the highest-scoring server.
- Export filtered records to an Excel file.
- Handle empty and missing input files.
- Preserve uppercase acronyms such as CPU in server names.

## Requirements

- Python 3.13
- pip

## Installation

Clone the repository and open the project directory.

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application with the default configuration:

```bash
python -m src.main
```

Use a different input file:

```bash
python -m src.main --input data/sample_input.csv
```

Use a custom configuration:

```bash
python -m src.main --config config.yaml
```

Export filtered records to Excel:

```bash
python -m src.main --excel output/servers.xlsx
```

## Input Data

The default input file is `data/servers.csv`.

The CSV file uses these columns:

| Column | Description |
|---|---|
| `name` | Server name |
| `score` | Server score |

Example:

```csv
name,score
Asia-Disk,92
Asia-Memory,85
Asia-Network,78
Asia-Backup,65
Asia-CPU,88
Asia-Web,88
Asia-Storage,75
```

## Configuration

The application uses `config.yaml`.

Example:

```yaml
title: "Student Server Status"
min_score: 70
```

Only records with scores greater than or equal to the configured minimum score are kept.

## Example Output

```text
Student Server Status

Name          Score
Asia-Disk       92
Asia-Memory     85
Asia-Network    78
Asia-CPU        88
Asia-Web        88
Asia-Storage    75

6 record(s) kept - average 84.3, highest Asia-Disk
```

## Testing

Run the automated tests:

```bash
python -m pytest -v
```

Latest verified result:

```text
3 passed
```

## Project Structure

```text
team-f-project/
â”œâ”€â”€ config.yaml
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ servers.csv
â”‚   â””â”€â”€ sample_input.csv
â”œâ”€â”€ docs/
â”‚   â”œâ”€â”€ manual-test-table.md
â”‚   â””â”€â”€ project-plan.md
â”œâ”€â”€ output/
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ main.py
â”‚   â”œâ”€â”€ process.py
â”‚   â””â”€â”€ io_utils.py
â”œâ”€â”€ tests/
â”‚   â””â”€â”€ test_process.py
â”œâ”€â”€ README.md
â””â”€â”€ requirements.txt
```

## Team Members

| Member | Role |
|---|---|
| Sabuj Md Farhad Hossen | Project Manager and Reviewer |
| Paul Sumit | Developer |
| Lama Sanam | Documentation |

## Contribution and Review

All project contributions should be submitted through feature branches and pull requests. Changes should be reviewed and approved before merging into the protected `main` branch.

## Submission Checklist

- [x] Project implementation completed
- [x] Automated tests executed
- [x] Manual test cases documented
- [x] README updated
- [ ] Final team review and submission verification
