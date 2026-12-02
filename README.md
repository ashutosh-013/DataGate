<div align="center">

# 🛡️ DataGate
### Automated Data Contract, Data Quality, Auto-Repair & Database Ingestion Engine

**Repair what is safe. Reject what is invalid. Ingest only what is trusted.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Engineering-150458?logo=pandas)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![YAML](https://img.shields.io/badge/YAML-Data%20Contracts-CB171E?logo=yaml)
![Tests](https://img.shields.io/badge/Reported%20tests-42%20passed-2EA44F)

[Overview](#overview) · [Architecture](#system-architecture) · [Getting Started](#getting-started) · [Results](#benchmark-results) · [Testing](#testing)

</div>

---

## Overview

DataGate is a reusable Python-based data quality gateway that sits between incoming raw datasets and a trusted relational database. It automates schema checks, safe formatting repairs, business-rule validation, duplicate detection, quarantine and transactional database ingestion.

Rather than silently correcting questionable values or dropping invalid records, DataGate distinguishes deterministic formatting defects from genuine data errors and maintains an auditable record of its decisions.

Developed during a Data Analytics internship at Anvistar ITS Pvt. Ltd., the project grew out of the need to replace dataset-specific cleaning scripts with a configurable quality pipeline.

## The problem

Raw operational data often contains inconsistent phone numbers, currency strings, missing columns, invalid postal codes, negative amounts and duplicate identifiers. Loading these records directly into a database can compromise downstream analytics and reporting.

DataGate addresses this through three principles:

- **Contract-first validation:** define quality requirements outside the Python code.
- **Safe repair:** normalize formatting without inventing missing or incorrect business values.
- **Record accountability:** retain valid records and quarantine rejected records with explicit reasons.

## Key features

| Feature | Description |
| --- | --- |
| Multi-format ingestion | CSV, JSON, Excel (.xlsx/.xls), TSV and Parquet inputs |
| YAML data contracts | Configurable schema and business rules through `rules.yaml` |
| Universal mode | Automatically inferred contracts for datasets without a predefined contract |
| Schema validation | Stops processing when required columns are missing |
| Deterministic auto-repair | Indian phone numbers, currency formatting, whitespace and null normalization |
| Multi-rule validation | Collects all applicable violations for each record |
| Duplicate detection | First-occurrence policy for order identifiers |
| Quarantine | Rejected records preserved with failure reasons |
| Transactional ingestion | Parameterized SQL, rollback and duplicate protection in SQLite |
| Audit trail | JSON audit report, repair metadata and processing logs |
| Interactive dashboard | Streamlit interface, column profiler, Altair charts and downloadable outputs |
| Automated testing | Pytest suite and GitHub Actions CI workflow |

## System architecture

```mermaid
flowchart TD
    UI[Streamlit dashboard] --> P[Shared Python pipeline]
    CLI[Command-line interface] --> P
    F[CSV / JSON / Excel / TSV / Parquet] --> L[Multi-format loader]
    P --> L
    L --> C{Contract selection}
    Y[rules.yaml] --> C
    C -->|Strict mode| S[Schema validation]
    C -->|Universal mode| I[Infer contract]
    I --> S
    S -->|Missing required columns| E[Stop and report schema errors]
    S -->|Valid schema| R[Deterministic auto-repair]
    R --> V[Business-rule validation]
    V --> D[Duplicate detection]
    D --> G{Record classification}
    G -->|Accepted| K[Clean records]
    G -->|Rejected| Q[Quarantine with reasons]
    K --> DB[(SQLite warehouse)]
    K --> X[Clean data exports]
    R --> A[Repair log]
    Q --> B[Audit report and logs]
    DB --> B
    A --> B
    B --> O[Quality metrics and dashboard]
```

The Streamlit interface and CLI share the same pipeline logic in `datagate_pipeline.py`. The CI workflow independently verifies the implementation through automated tests.

### Processing workflow

1. Load the source dataset, preserving values as strings during initial ingestion.
2. Load the YAML contract or infer a Universal contract.
3. Check required columns before processing records.
4. Apply deterministic formatting repairs and capture repair metadata.
5. Evaluate row-level business rules and collect violations.
6. Detect duplicate identifiers.
7. Split accepted and quarantined records.
8. Load accepted records into SQLite within a transaction.
9. Produce audit artifacts, quality metrics and exports.

For completed classification runs, the central accounting invariant is:

```text
Total input records = Clean records + Quarantined records
```

## Operating modes

| Strict contract mode | Universal mode |
| --- | --- |
| Uses a predefined YAML contract | Infers a contract from incoming data |
| Enforces configured domain-specific rules | Supports exploratory quality checks on unfamiliar datasets |
| Suitable for recurring, known schemas | Suitable for ad hoc datasets without a contract |

Inferred rules are not a substitute for verified business requirements. Use explicit contracts when domain correctness matters.

## Safe auto-repair

| Field | Raw value | Normalized value |
| --- | --- | --- |
| Customer phone | `+91 98765 43210` | `9876543210` |
| Customer phone | `91-8765432109` | `8765432109` |
| Order amount | `Rs. 2,499.00` | `2499.00` |
| Order amount | `Rs. 1,200` | `1200` |

Every repair records the original value, corrected value and repair method in `repair_log.json`. Repaired rows are marked using `was_auto_repaired`.

### What DataGate does not guess

| Invalid input | Gate decision |
| --- | --- |
| Five-digit PIN code | Quarantine; expected six numeric digits |
| Negative order amount | Quarantine; below configured minimum |
| GST rate of 15 | Quarantine under the sample contract |
| Repeated order identifier | Quarantine subsequent occurrence |
| Missing required column | Stop the run and report the schema error |

The sample order contract specifies a minimum amount of 1.0 and allowed GST values of 5, 12, 18 and 28. These are project-specific example rules, not a statement of current tax law.

## Database ingestion

Validated order records are stored in `verified_orders` inside `warehouse.db`, with `order_id` as the primary key.

- Parameterized SQL for record values.
- Transactions with rollback on ingestion failure.
- `INSERT OR IGNORE` and primary-key protection for safe re-runs.
- Quarantined records excluded from verified database storage.

Reprocessing the same sample dataset does not create duplicate database rows. This insert-only behavior is not an update or upsert mechanism.

## Technology stack

| Layer | Technology |
| --- | --- |
| Core language | Python 3.13 |
| Data processing | Pandas, NumPy |
| Contract configuration | PyYAML |
| Spreadsheet processing | OpenPyXL |
| Storage | SQLite |
| Interface | Streamlit |
| Visualization | Altair |
| Testing | Pytest, Streamlit AppTest |
| Continuous integration | GitHub Actions |

## Project files

The following core files are documented in the project report; the complete repository layout may contain additional files.

```text
DataGate/
├── app.py                      # Streamlit interface
├── datagate_pipeline.py        # Shared processing pipeline
├── rules.yaml                  # Data quality contract
├── sample_orders.csv           # Demonstration dataset
├── test_datagate.py            # Automated test suite
├── .github/
│   └── workflows/
│       └── tests.yml           # Continuous integration
└── README.md                   # Project documentation
```

Generated artifacts include `warehouse.db`, `quarantined_orders.csv`, `repair_log.json`, `audit_report.json` and processing logs. Their exact locations depend on the implementation.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/ashutosh-013/DataGate.git
cd DataGate
```

### 2. Set up a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### 3. Install dependencies

If the repository includes `requirements.txt`, use it:

```bash
python -m pip install -r requirements.txt
```

Otherwise, the documented stack suggests the following starter dependencies, including common Pandas engines for legacy Excel and Parquet support:

```bash
python -m pip install pandas numpy pyyaml openpyxl xlrd pyarrow streamlit altair pytest
```

Use the actual project dependency manifest if available; this fallback list is not a verified lockfile.

### 4. Launch the dashboard

```bash
python -m streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`). Upload a supported dataset, select the available contract mode and inspect the quality results and downloadable outputs.

For CLI usage, consult the actual argument definitions in `datagate_pipeline.py`.

## Benchmark results

The internship report documents an eight-record demonstration using `sample_orders.csv`.

| Metric | Reported result |
| --- | ---: |
| Input records | 8 |
| Valid without repair | 2 |
| Valid after repair | 2 |
| Total accepted | 4 |
| Quarantined | 4 |
| Pass rate before repair | 25% |
| Pass rate after repair | 50% |
| Absolute quality lift | +25 percentage points |
| Record accountability | 100% |
| First database run | 4 inserted |
| Second database run | 0 inserted |

```mermaid
pie showData
    title Sample record classification
    "Valid without repair" : 2
    "Valid after repair" : 2
    "Quarantined" : 4
```

```text
Before repair  25%  █████░░░░░░░░░░░░░░░
After repair   50%  ██████████░░░░░░░░░░
```

These results demonstrate behavior on a small controlled sample, not production-scale accuracy or throughput.

## Testing

```bash
python -m pytest -v
```

| Test category | Reported tests |
| --- | ---: |
| Auto-repair | 8 |
| Validation | 7 |
| Duplicate detection | 3 |
| Database ingestion | 4 |
| Schema and contract | 6 |
| Full pipeline and edge cases | 8 |
| Universal mode and Streamlit UI | 6 |
| **Total** | **42** |

The project report records **42 passed, 0 failed**, including tests using temporary input files, SQLite databases and Streamlit AppTest. The documented GitHub Actions workflow runs automated tests on pushes. Current results should be verified against the repository's actual CI runs.

## Audit and traceability

| Artifact | Purpose |
| --- | --- |
| `audit_report.json` | Run-level quality and accounting summary |
| `repair_log.json` | Original values, normalized values and repair methods |
| `quarantined_orders.csv` | Rejected order records and failure reasons |
| `warehouse.db` | Validated relational records |
| Clean exports | Accepted records in CSV, XLSX or JSON |

Input files, quarantine exports, databases and repair logs may contain personal or confidential information. Use synthetic sample data for public demonstrations and avoid committing sensitive artifacts.

## Use cases

- E-commerce order ingestion and validation
- Pre-ingestion checks for ETL workflows
- Vendor spreadsheet and operational file quality checks
- Data preparation for reliable analytics and BI dashboards
- Auditable batch data validation

## Current limitations and future scope

The reported implementation uses in-memory Pandas processing and local SQLite storage. Auto-repair is deliberately limited to deterministic formatting transformations.

Potential future extensions (not claimed as implemented):

- Chunked processing for large datasets.
- PostgreSQL and cloud warehouse connectors.
- Versioned contracts and quality trend monitoring.
- Scheduled ingestion and alerting.
- Additional domain-specific validation rules.

## Author

**Ashutosh Tukaram Jaid**  
B.Tech — Artificial Intelligence & Data Science  
VPKBIET, Baramati

[GitHub @ashutosh-013](https://github.com/ashutosh-013)

Developed as part of a Data Analytics internship at Anvistar ITS Pvt. Ltd. (June–October 2026).

---

<div align="center">

**Trust your data before you trust your analytics.**

</div>
