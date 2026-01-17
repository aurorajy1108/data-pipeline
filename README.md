# Data Pipeline

A Python-based ETL pipeline for processing and analyzing sales data.

## Features

- CSV/JSON data ingestion
- Data validation and cleaning
- Statistical analysis
- Report generation (PDF/Excel)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python -m src.pipeline --input data/sales.csv --output reports/
```

## Project Structure

```
data-pipeline/
├── src/
│   ├── __init__.py
│   ├── pipeline.py      # Main pipeline orchestration
│   ├── ingestion.py     # Data loading modules
│   ├── transform.py     # Data transformation
│   ├── analysis.py      # Statistical analysis
│   └── report.py        # Report generation
├── config/
│   └── settings.yaml    # Configuration
├── tests/
│   └── test_pipeline.py
└── requirements.txt
```

## Team

- Alice Wang - Data ingestion & validation
- Bob Miller - Analysis & statistics  
- Carol Johnson - Report generation
- Tom Wilson - Pipeline orchestration
