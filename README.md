# Data Science Semester Project

A semester project for data understanding and analysis using a gated dataset.

## Repository layout

- `data/` - data dictionary and small, non-sensitive samples only
- `notebooks/` - assignment notebooks and exploratory analysis
- `src/` - reusable Python modules
- `reports/` - report source, figures, and data-quality tables

## Dataset access

The raw dataset is not included in this repository.

1. Request access through the course's approved data-access process.
2. Place the supplied dataset in a local `data/raw/` directory.
3. Do not commit raw or confidential data.
4. Use `data/data_dictionary.md` as the reference for column names and meanings.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Run

Start Jupyter and open the data-understanding notebook:

```bash
jupyter notebook notebooks/Assignment3_Data_Understanding.ipynb
```

Run project Python modules from the repository root:

```bash
python -m src
```

## Data policy

Only the data dictionary and small, de-identified samples may be committed. The raw dataset and credentials must remain outside version control.
