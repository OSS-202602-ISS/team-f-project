# Student Server Status Tracker

A Python command-line tool that reads server information from a CSV file, identifies servers that are online and located in Asia, and displays the results in a formatted terminal table.

**Team:** F  
**Track:** A

## 1. What This Tool Does

The Student Server Status Tracker has three main stages:

| Stage | Description |
|---|---|
| Input | Reads server names, regions, statuses, and CPU usage from a CSV file |
| Process | Keeps only servers with `status = online` and `region = Asia` |
| Output | Displays matching servers in a formatted terminal table and optionally exports them to Excel |

The default input file is `data/servers.csv`.

Filtering is case-insensitive. For example, `ASIA`, `Asia`, and `asia` are treated equally.

## 2. Project Features

- Reads server records from CSV files.
- Filters servers that are online and located in Asia.
- Displays server name, region, status, and CPU usage.
- Supports optional Excel export.
- Handles missing files and invalid CSV columns with clear error messages.
- Rejects records with missing or empty required values.
- Displays a clear message when no servers match.
- Includes automated tests using pytest.

## 3. Requirements

- Python 3.13 or a compatible Python version.
- pip
- Dependencies listed in `requirements.txt`.
- Windows, macOS, or Linux terminal.

Main libraries:
- pandas
- rich
- pytest for testing

## 4. Installation

Clone the repository:

```bash
git clone https://github.com/OSS-202602-ISS/team-f-project.git
cd team-f-project
```

Create a virtual environment:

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

Run the application with the default input file:

```bash
python -m src.main
```

The application reads `data/servers.csv` and uses the title in `config.yaml`.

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

The CSV file must contain these four columns:

| Column | Description |
|---|---|
| `name` | Server name |
| `region` | Server geographical region |
| `status` | Server status, such as online or offline |
| `cpu_usage` | Server CPU usage percentage |

Example from `data/servers.csv`:

```csv
name,region,status,cpu_usage
Asia-Disk,Asia,online,45
Asia-Memory,Asia,offline,80
Asia-Network,Asia,online,65
Europe-Backup,Europe,online,30
Asia-CPU,Asia,online,90
```

## 7. Filtering Rules

A server is included in the results only when both conditions are true:

1. Its region is `Asia`.
2. Its status is `online`.

The filtering is case-insensitive.

Records with missing required fields or empty required values are rejected with a clear error.

Servers outside Asia and servers with an offline status are excluded.

## 8. Configuration

The application reads its display settings from `config.yaml`.

Current configuration:

```yaml
title: "Student Server Status Tracker"
```

- `title`: Heading displayed above the terminal result table.

## 9. Example Output

Command:

```bash
python -m src.main
```

Example output:

```text
Student Server Status Tracker

Name          Region  Status  CPU Usage
Asia-Disk     Asia    online       45%
Asia-Network  Asia    online       65%
Asia-CPU      Asia    online       90%

3 online server(s) found in Asia.
```

The example uses the current sample CSV. Only three of the five input records match the filtering rules.

## 10. Run Automated Tests

Run all tests:

```bash
python -m pytest -v
```

The test suite contains 11 test cases covering:

- Server name formatting.
- Online and Asia filtering.
- Preservation of the original input records.
- Case-insensitive filtering.
- No matching servers.
- Missing required fields.
- Rejection of `None` values.
- Rejection of empty strings.
- Rejection of whitespace-only values.
- Rejection of `NaN` values.
- Empty input.

Latest verified result:

```text
11 passed
```

## 11. Project Structure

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

## 12. Team Members

| Role | Member |
|---|---|
| Project Manager and Reviewer | Sabuj Md Farhad Hossen |
| Developer | Paul Sumit |
| Documentation | Lama Sanam |

## 13. Contribution Rules

- Create a feature branch before making changes.
- Do not push directly to `main`.
- Open a pull request for your contribution.
- Ask another teammate to review and approve the pull request.
- Keep commits clear and meaningful.
- Record AI assistance in `AI_USAGE.md`.
- Do not commit passwords, API keys, or other secrets.

See `CONTRIBUTING.md` for contribution instructions.

## 14. Submission Checklist

- [x] Working application
- [x] CSV input file
- [x] Online and Asia filtering
- [x] Terminal output
- [x] Automated tests passing
- [x] Project plan
- [x] Manual test documentation
- [ ] Final team review and submission verification