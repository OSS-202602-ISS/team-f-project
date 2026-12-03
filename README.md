# Student Server Status Tracker

A Python command-line tool that reads server information from a CSV file, filters servers that are online and located in Asia, and displays the results in a formatted terminal table.

**Team:** F  
**Track:** A

## 1. What This Tool Does

The Student Server Status Tracker has three main stages:

| Stage | Description |
|---|---|
| Input | Reads server names, regions, statuses, and CPU usage from a CSV file |
| Process | Keeps only servers whose region is Asia and whose status is online |
| Output | Displays the filtered records in a formatted terminal table and can optionally export them to Excel |

The default input file is `data/servers.csv`.

## 2. Project Features

- Reads server records from CSV files.
- Filters servers based on region and status.
- Keeps only online servers in the Asia region.
- Displays server name, region, status, and CPU usage.
- Shows the number of matching servers.
- Supports optional Excel export.
- Handles missing and invalid input files with error messages.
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

The CSV file must contain these four columns:

| Column | Description |
|---|---|
| `name` | Server name |
| `region` | Server location or region |
| `status` | Server status, such as online or offline |
| `cpu_usage` | Server CPU usage |

Example from `data/servers.csv`:

```csv
name,region,status,cpu_usage
Asia-Disk,Asia,online,45
Asia-Memory,Asia,online,62
Asia-Network,Asia,offline,30
Asia-Backup,Asia,online,75
Europe-CPU,Europe,online,55
```

The application keeps records only when:
- The region is `Asia`.
- The status is `online`.

Other records are excluded from the results.

## 7. Configuration

The application reads its settings from `config.yaml`.

Current configuration:

```yaml
title: "Student Server Status Tracker"
```

Configuration option:

- `title`: Heading displayed above the result table.

## 8. Example Output

Run the application:

```bash
python -m src.main
```

Example output:

```text
Student Server Status Tracker

Name          Region  Status  CPU Usage
Asia-Disk     Asia    online       45
Asia-Memory   Asia    online       62
Asia-Backup   Asia    online       75

3 online server(s) in Asia
```

The output contains only online servers in the Asia region. Actual table formatting may vary depending on the terminal.

## 9. Run Automated Tests

Run all tests:

```bash
python -m pytest -v
```

The current test suite contains three tests:

- `test_format_label`
- `test_filter_records_keeps_only_online_asia_servers`
- `test_summarize_counts_records`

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
- [x] Online and Asia filtering
- [x] Terminal output
- [x] Automated tests passing
- [x] Project plan
- [x] Manual test documentation
- [ ] Final team review and submission verification