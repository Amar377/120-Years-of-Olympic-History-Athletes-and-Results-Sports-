# Olympic History: Exploratory Data Analysis

This project analyses the Kaggle *120 Years of Olympic History: Athletes and Results* dataset. All six EDA units are in `Olympic_EDA_All_6_Units.ipynb`.

## Files

The local project folder should contain the source files `athlete_events.csv` and `noc_regions.csv` beside the notebook. These are the raw Kaggle data files used by the analysis; the notebook reads them with relative paths and makes changes only to working DataFrames. Follow the Kaggle page's current licence and terms when sharing or redistributing the data. The assignment says not to upload the full Kaggle dataset unless requested, so check the submission channel's instructions before including the raw files in a submission.

## Setup on Windows with Python 3.11

From this project folder in PowerShell:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user --name olympic-eda --display-name "Python 3.11 (Olympic EDA .venv)"
```

Open the notebook and select the **Python 3.11 (Olympic EDA .venv)** kernel, then run all cells from top to bottom. The Excel export uses Pandas with the `openpyxl` engine, installed from `requirements.txt` into the same environment as the kernel.

Each row in `athlete_events.csv` represents an athlete-event participation, not a unique athlete. Team-event medals can therefore appear for multiple team members. Missing measurements are not automatically imputed, and correlations are interpreted as associations rather than causes.
