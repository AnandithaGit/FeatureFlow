# End-to-End ML Feature Store + Training Data Pipeline on Cloud

A solo, two-week implementation of an end-to-end customer repeat-purchase prediction pipeline.

## Planned workflow

1. Ingest transaction data
2. Validate and clean raw data
3. Engineer customer-level features
4. Materialize and retrieve features with Feast
5. Build a time-aware training dataset
6. Train and evaluate a scikit-learn model
7. Track experiments with MLflow
8. Serve predictions with FastAPI
9. Add monitoring, tests, and an operating runbook

## Project layout

- `data/`: raw and processed datasets (do not commit large/private data)
- `ingestion/`: dataset loading and ingestion
- `preprocessing/`: cleaning and validation
- `features/`: feature engineering and Feast feature repository
- `training/`: training, evaluation, and prediction code
- `api/`: FastAPI application
- `monitoring/`: basic operational and data/model monitoring
- `tests/`: automated tests
- `docs/`: architecture, decisions, and runbook
- `scripts/`: command-line helper scripts
- `notebooks/`: exploratory analysis only; production logic belongs in modules

## Setup

Python 3.11 is the planned environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Dependencies will be added incrementally as each stage is implemented.

## Data

Planned source: UCI Online Retail dataset.
Download it from https://archive.ics.uci.edu/dataset/352/online+retail and place the source file under `data/raw/`.

## Cost and deployment note

Development and model training are designed to run locally. A hosted PostgreSQL service may be added for the cloud-connected component. Do not create paid cloud resources without checking pricing and obtaining approval.

## Status

Scaffold created. Implementation has not started yet.
