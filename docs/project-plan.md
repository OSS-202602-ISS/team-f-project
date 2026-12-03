
# Project Plan

Required deliverable, written in Chapter 11 and updated as things change.
Keep it to this one page.

## 1. The tool

- **Name**: Student Server Status Tracker
- **One sentence**: Reads a list of servers from a CSV file and shows which ones are online in the Asia region.
- **Category**: data processing
- **Track**: A only
  - A = required for every team: a small tool built with whitelist libraries.
  - B = challenge, optional: Track A plus one extension of your own tool.

## 2. Scope: input, one processing step, output

| | Our project |
|---|---|
| **Input** | `data/servers.csv` containing name, region, status, and CPU usage |
| **Processing step** | Keep only servers that are online and located in the Asia region |
| **Output** | A clean table shown in the terminal |

**Definition of done**: one run command, one input, one output result.

Anything beyond that is track B, not the baseline.

## 3. Open source we plan to use

| Library | Why we need it | On the whitelist? |
|---|---|---|
| pandas | Reads CSV files and converts records for processing | yes |
| rich | Displays a clean formatted table in the terminal | yes |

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
| 11 | Repository set up, plan written, 3 issues opened, first feature branch |
| 12 | Core feature works end to end |
| 13 | Peer review, error handling, documentation complete, tests pass |
| Final submission | Final tag, "My contribution" written, peer evaluation done |

## 6. Risks

| What could go wrong | What we will do about it |
|---|---|
| CSV file has missing or wrong values | Validate required columns and reject records with missing required fields |
| Filter returns zero rows | Show a clear message instead of an empty table |
