# Pune Real Estate Data Cleaning & Feature Engineering

I collected **1,826 records** from 99acres and used Python and pandas to turn a **225-column export** into a table of **1,077 individual property listings with 32 fields**. I separated 749 project summaries so each row in the final table represents one property listing.

[Original analysis](data_cleaning/Pune_Data_Cleaning_Original.ipynb) · [Runnable demo](data_cleaning/Pune_Data_Cleaning_Demo.ipynb) · [Raw sample](data/demo.csv) · [Cleaned sample](data/demo_cleaned.csv) · [Validation report](reports/validation-report.md)

## Results from the full dataset

| What I checked | Result |
| --- | --- |
| Area conversions | All **1,077** listings agreed within 1% across square feet and square metres. |
| Bedroom and furnishing details | **991** bedroom counts and **958** furnishing categories matched the corresponding source fields. |
| Missing values | I estimated **48** luxury scores and **3** balcony counts. Each estimate has a record of the method used. |
| Asking prices | I checked **955** comparable listings and preserved the original asking prices for all **1,077** properties. |

![Of 955 comparable listings, 823 had a price difference within 5% of the asking price and 132 had a larger difference.](reports/price-check.svg)

## Follow one listing from raw data to a price check

Search for `ROW-0001` in the [raw CSV](data/demo.csv) and [cleaned CSV](data/demo_cleaned.csv) to follow a flat in Erandwane through the cleaning steps.

| Source value | Cleaned field | Result |
| --- | --- | --- |
| `3 BHK Flat in Erandwane, Pune` | Bedrooms | 3 |
| `1572 sqft` | Area in square feet | 1572.0 |
| `"FLOOR_NUMBER": "13"` inside nested JSON | Floor | 13 |
| Facing code `3` | Direction | East |
| Feature codes `1`, `12` and `21` | Selected amenities | Swimming pool, gym and lift |

The listing quotes **₹18,575 per sq ft**. Multiplying that by **1,572 sq ft** gives **₹2,91,99,900**, just **₹100** from the asking price of **₹2,92,00,000**. I applied this check to listings with a single asking price and matching area definitions.

## How I tested the cleaning decisions

**Estimating missing scores.** I built a luxury score from listed amenities and tested two ways to estimate missing scores. I hid one known score at a time across 1,019 listings. Using medians by property type and locality reduced mean absolute error by **15.7%**, from **5.08 to 4.28 points**, compared with using one overall median. When a locality had fewer than three comparable scores, I used the median for that property type across Pune.

**Handling different property types.** I kept bedroom counts blank for all 86 plots. For homes, I extracted counts from titles and recovered five more from the bedroom field.

**Reviewing outliers.** I used distribution plots, box plots and comparisons with similar properties to identify unusual prices and sizes. A large plot and a city apartment can have similar asking prices for different reasons. The notebook checks them separately and records why a listing was flagged.

[Cleaning summary](reports/cleaning-summary.png) · [Missing values before and after](reports/missing-values.png) · [Full findings](reports/findings.md) · [Column guide](data/columns.md)

## Run the demo

The [original notebook](data_cleaning/Pune_Data_Cleaning_Original.ipynb) shows the full analysis with saved results and 31 charts. The [demo notebook](data_cleaning/Pune_Data_Cleaning_Demo.ipynb) runs offline after setup using [42 real, redacted records](data/README.md). The full export stays private.

From the repository folder, use Python 3.12 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab data_cleaning/Pune_Data_Cleaning_Demo.ipynb
```

On Windows, activate the environment with `.\.venv\Scripts\Activate.ps1` in PowerShell. In VS Code, select the same environment as the notebook kernel.

Choose **Run All**. The notebook separates two project summaries, processes 40 listings and checks every output value against the published cleaned sample. It saves the results in `outputs/demo/`.

<details>
<summary>Generated files</summary>

| File | Contents |
| --- | --- |
| `cleaned.csv` | Cleaned listings with the original row index |
| `demo_cleaned.csv` | Comparison table with the public row labels |
| `review.csv` | Checks and decisions for each listing |
| `estimates.csv` | Method used for each estimated value |
| `bounds.csv` | Lower and upper limits for numerical fields |

</details>

## Tools and libraries

| Task | Tools |
| --- | --- |
| [Data collection](collection/README.md) | Python and Beautiful Soup (`beautifulsoup4`, imported as `bs4`) |
| Cleaning and calculations | pandas and NumPy |
| Charts and distributions | Matplotlib and Seaborn |
| Interactive analysis | JupyterLab, ipykernel and IPython |

<details>
<summary>Python standard library and dependencies</summary>

- `csv`, `json` and `re` handle CSV files, nested data and text extraction.
- `statistics` provides the normal distribution for Q–Q plots. `warnings` manages plotting notices.
- `pathlib` and `tempfile` manage file paths and temporary storage.
- `urllib.parse`, `subprocess`, `sys` and `time` support link handling, browser automation, command-line arguments and page loading.

The [requirements file](requirements.txt) covers the demo. The [collection script](collection/pune.py) uses Beautiful Soup separately.

</details>
