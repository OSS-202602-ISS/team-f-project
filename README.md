# Student Server Status Tracker

A Python command-line tool that reads server performance scores from a CSV file, filters servers using a minimum score, and displays a summary in the terminal.

**Team:** F  
**Track:** A

## 1. What This Tool Does

The Student Server Status Tracker has three main stages:

| Stage | Description |
|---|---|
| Input | Reads server names and scores from a CSV file |
| Process | Keeps records whose scores meet the configured minimum score and calculates a summary |
| Output | Displays filtered records in a formatted terminal table and can optionally export them to Excel |

The default input file is `data/servers.csv`.

The minimum score is configured in `config.yaml`. The current minimum score is 70.

## 2. Project Features

- Reads server records from CSV files.
- Filters records using a configurable minimum score.
- Calculates the number of records kept, average score, and highest-scoring server.
- Displays results in a formatted terminal table.
- Supports optional Excel export.
- Handles missing and empty CSV files with clear error messages.
- Includes automated tests using pytest.

## 3. Requirements

- Python 3.13 or a compatible Python version.
- pip
- Windows Command Prompt, macOS Terminal, or Linux terminal.

## 4. Installation

Clone the repository:

```bash
git clone https://github.com/OSS-202602-ISS/team-f-project.git
cd team-f-project
```

Create a virtual environment.

**Windows Command Prompt:**

```bat
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 5. Run the Application

Run the application using the default input file:

```bash
python -m src.main
```

The application reads `data/servers.csv` and uses the settings in `config.yaml`.

### Use a different CSV file

```bash
python -m src.main --input data/sample_input.csv
```

### Specify a configuration file

```bash
python -m src.main --config config.yaml
```

### Export results to Excel

```bash
python -m src.main --excel output/servers.xlsx
```

You can also combine all options:

```bash
python -m src.main --input data/servers.csv --config config.yaml --excel output/servers.xlsx
```

## 6. Input Data Format

The CSV file must contain two columns:

| Column | Description |
|---|---|
| `name` | Server name |
| `score` | Numeric server score |

Example from `data/servers.csv`:

```csv
name,score
Asia-Disk,92
Asia-Memory,85
Asia-Network,78
Asia-Backup,65
Asia-CPU,88
```

The application filters out records with scores below the configured minimum score.

## 7. Configuration

The application reads its settings from `config.yaml`.

Current configuration:

```yaml
title: "Student Server Status Tracker"
min_score: 70
```

Configuration options:

- `title`: Heading displayed above the result table.
- `min_score`: Minimum score required for a record to be included.

Records below the minimum score are excluded.

## 8. Example Output

Run the application:

```bash
python -m src.main
```

Example output:

```text
Student Server Status Tracker

Name          Score
Asia-Disk       92
Asia-Memory     85
Asia-Network    78
Asia-CPU        88

4 record(s) kept - average 85.8, highest Asia-Disk
```

This example uses the sample CSV data and a minimum score of 70. Actual formatting may depend on the terminal table output.

## 9. Run Automated Tests

Run all tests:

```bash
python -m pytest -v
```

The current test suite contains three tests:

- `test_format_label`
- `test_filter_records_keeps_only_high_scores`
- `test_summarize_describes_the_records`

Previously verified test result:

```text
3 passed
```

## 10. Project Structure

```text
team-f-project/
|
|-- data/
|   |-- servers.csv
|   |-- sample_input.csv
|   |-- empty.csv
|
|-- docs/
|   |-- project-plan.md
|   |-- manual-test-table.md
|
|-- src/
|   |-- main.py
|   |-- io_utils.py
|   |-- process.py
|
|-- tests/
|   |-- test_process.py
|
|-- config.yaml
|-- requirements.txt
|-- THIRD_PARTY.md
|-- AI_USAGE.md
|-- CONTRIBUTING.md
|-- LICENSE
|-- README.md
```

## 11. Team Members

| Role | Member |
|---|---|
| Project Manager and Reviewer | Sabuj Md Farhad Hossen |
| Developer | Paul Sumit |
| Documentation | Lama Sanam |

## 12. Contribution Rules

- Create a feature branch before making changes.
- Do not push directly to `main`.
- Open a pull request for your contribution.
- Ask another teammate to review and approve the pull request.
- Keep commits clear and meaningful.
- Record AI assistance in `AI_USAGE.md`.
- Do not commit passwords, API keys, or other secrets.

See `CONTRIBUTING.md` for contribution instructions.

## 13. Submission Checklist

- [x] Working application
- [x] CSV input file
- [x] Score-based processing
- [x] Terminal output
- [x] Automated tests passing
- [x] Project plan
- [x] Manual test documentation
- [ ] Final team review and submission verification