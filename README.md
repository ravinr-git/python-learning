# Python Learning: From ETL to AI Engineering

I'm Ravin, a data professional with a background in Ab Initio, SQL and shell scripting. This repository tracks my move into Python, data engineering and AI engineering. Most exercises use banking-style transaction data, because that is close to the validation, matching and reconciliation work found in real ETL jobs.

**Currently working on:** calling APIs from Python

## Highlights

- **[Transaction validation pipeline](Day09/)**: reads a CSV, validates each record, separates rejected records with a reason, and produces a summary report. Split into separate modules.
- **[Date-effective customer matching](Day11-ETL%20Transformation/ETL-Transform.py)**: joins each transaction to the customer version that was valid on that date, then checks that the input and output counts balance.
- **[Source-to-target reconciliation](Day12-ETL%20Reconciliation/)**: compares record counts, amounts, missing records, duplicates and field mismatches between two datasets.

## Progress

| Day | Topic | Status |
|---|---|---|
| [01](Day01/) | Variables, data types and dictionaries | Done |
| [02](Day02/) | Conditions and loops | Done |
| [03](Day03/) | Lists, sets and nested dictionaries | Done |
| [04](Day04/) | Functions | Done |
| [05](Day05/) | Lambdas, list comprehensions and sorting | Done |
| [06](Day06/) | String cleaning and parsing | Done |
| [07](Day07/) | Error handling | Done |
| [08](Day08/) | Text, CSV and JSON files | Done |
| [09](Day09/) | Modules and a small ETL pipeline | Done |
| [10](Day10-Pandas/) | pandas: cleaning, filtering, grouping and joins | Done |
| [11](Day11-ETL%20Transformation/) | Date-effective joins | Done |
| [12](Day12-ETL%20Reconciliation/) | Data reconciliation | Done |
| 13 | Working with APIs | In progress |

## Coming next

- [ ] Call an LLM from Python and validate its output
- [ ] Automated tests with pytest
- [ ] Retrieval-augmented generation (RAG)
- [ ] Tool calling and a simple AI agent
- [ ] Project: a tool that explains legacy ETL logic and drafts the SQL or Python equivalent

## Run it yourself

Requires Python 3.12 or later. On Mac or Linux:

```bash
git clone https://github.com/ravinr-git/python-learning.git
cd python-learning
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt pandas
python Day09/main.py
```

Run the scripts from the main project folder, because some of them read sample files stored there. All data is made up for practice.

## Contact

[LinkedIn](https://www.linkedin.com/in/ravin-r)
