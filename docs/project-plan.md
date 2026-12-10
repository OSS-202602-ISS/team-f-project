# Project Plan

Required deliverable, written in Chapter 11 and updated as things change.

## 1. The tool

- **Name**: Student Server Status Tracker
- **One sentence**: Reads server records from a CSV file, filters them by a configurable minimum score, and displays a summary.
- **Category**: data processing
- **Track**: A only
  - A = required for every team: a small tool built with the course-approved libraries.
  - B = challenge, optional: Track A plus one extension of your own tool.

## 2. Scope: input, processing, output

| | Our project |
|---|---|
| **Input** | `data/servers.csv` containing server names and scores, with the minimum score configured in `config.yaml`. |
| **Processing step** | Format server names and keep records whose scores are greater than or equal to the configured `min_score`. |
| **Output** | A formatted terminal table and a summary showing the number of records kept, average score, and highest-scoring record. |

**Definition of done**: Run the application with the provided data, apply the configured score threshold, and display the filtered records and summary.

## 3. Open source libraries

| Library | Why we need it | On the whitelist? |
|---|---|---|
| pandas | Supports CSV data processing. | Yes |
| PyYAML | Reads project settings from `config.yaml`. | Yes |
| rich | Displays formatted terminal output. | Yes |
| loguru | Provides application logging. | Yes |
| python-dotenv | Supports environment configuration. | Yes |
| openpyxl | Supports Excel output. | Yes |

The project uses the course-provided core stack and pinned dependency versions in `requirements.txt`.

## 4. Team and roles

| Role | Who |
|---|---|
| PM | Sabuj Md Farhad Hossen (@23120201-sabuj) |
| Developer | Paul Sumit (@23120202-ctrl) |
| Documentation | Lama Sanam (@lama-trust) |
| Reviewer | Sabuj Md Farhad Hossen (@23120201-sabuj) |

## 5. Schedule

| Chapter | What we finish |
|---|---|
| 11 | Repository setup, project plan, team issues, and first feature branch. |
| 12 | Core processing functions implemented and integrated into the application. |
| 13 | Peer review, error handling, documentation, and tests. |
| Final submission | Final Git tag, individual contribution records, and peer evaluation. |

## 6. Risks

| What could go wrong | What we will do about it |
|---|---|
| CSV file has missing or invalid values | Validate input and handle errors clearly. |
| No records meet the minimum score | Display a clear empty-result summary. |
| Configuration is missing or incorrect | Check configuration and report understandable errors. |
