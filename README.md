# Pune real estate data cleaning

Can the asking price of a property be checked against its listed area and rate per square foot? I used Python and pandas to clean a 99acres export, compare listings and flag records that need a closer look.

**[View the original working notebook](data_cleaning/Pune_Data_Cleaning_Original.ipynb)** · [Run the sample notebook](data_cleaning/Pune_Data_Cleaning_Demo.ipynb)

The original notebook shows all 209 cells from the full analysis, including the exploratory steps, summary tables and 31 charts. I removed saved previews of individual records and replaced local file paths. The original requires the private 1,826-row export. The sample notebook runs with the included CSV and adds validation checks.

[Raw sample](data/demo.csv) · [Cleaned sample](data/demo_cleaned.csv) · [Validation report](reports/validation-report.md) · [Full findings](reports/findings.md)

**Compare the two CSVs using `record_id`.** The public sample starts with 42 real, redacted rows. After setting aside two project summaries, the cleaned file contains 40 listings. Try `ROW-0523` to see why a price was flagged and retained.

The charts below summarise the full private export. The [validation report](reports/validation-report.md) shows the public sample and full study side by side.

![The original 1,826 records contained 749 project summaries and 1,077 property listings. Of the listings, 424 were flagged for review.](reports/cleaning-summary.png)

![Of 955 comparable listings, 823 were within 5 percent of the listed price and 132 differed by more than 5 percent. Another 122 listings were outside the comparison.](reports/price-check.svg)

## What I found in the full dataset

The original export had **1,826 records and 225 columns**. It mixed 1,077 individual listings with 749 project summaries. I kept the listings separate so a project would not count as a single home.

Of the 955 listings I could compare, **132 (13.8%)** had a price difference above 5%. I kept these rows for review because the data alone could not establish which figure was wrong.

## Missing values

I filled 48 luxury scores and three balcony counts using group medians. I left the bedroom count blank for all 86 plots. When I hid known luxury scores one at a time in the full dataset, the average error was 4.28 points with group medians and 5.08 with the overall median. Both methods tied in the public sample.

![Before and after group medians, missing luxury scores fell from 52 to 4 and missing balcony counts fell from 89 to 86.](reports/missing-values.png)

## Before and after

The [sample CSV](data/demo.csv) contains **40 property listings and two project summaries** with all 225 original columns. You can see the missing values, numeric codes, mixed units and nested JSON before cleaning. [See the raw examples and privacy notes](data/README.md).

Here is `ROW-0001`, a flat in Erandwane. The [column guide](data/columns.md) explains each field.

| Field | Scraped value | After cleaning |
| --- | --- | --- |
| Title | `3 BHK Flat in Erandwane, Pune` | 3 bedrooms |
| Area | `1572 sqft` | 1572.0 sq ft as a number |
| Facing | `3` | East |
| Furnishing | `0` | Not specified |
| Features | `44,1,12,45,2,3,26,5,6,29,21` | Swimming pool, gymnasium, power backup, club house, Vaastu compliance, park, gas pipeline and lift |

The feature list uses known codes only. The CSV keeps the original codes for comparison.

## What the notebook does

- Reads bedroom and balcony counts, floor numbers and furniture lists from several fields, including nested JSON.
- Checks for missing values and duplicate row labels. Uses group medians for selected gaps and records each estimate.
- Plots distributions with Seaborn and Matplotlib. Uses standard deviation or the interquartile range to flag unusual values.
- Checks price calculations, area conversions and conflicting labels. Saves a reason for each review decision.

## Libraries and tools

| Library or tool | How I used it |
| --- | --- |
| pandas | Read CSV files, clean columns, fill missing values and compare listings. |
| NumPy | Calculate statistics and flag values outside the expected range. |
| Matplotlib | Draw scatter plots, normal Q–Q plots and outlier limits. |
| Seaborn | Plot distributions and box plots. |
| IPython | Display tables and summaries in the notebook. |
| JupyterLab and ipykernel | Open the notebook and run its Python cells. |
| Beautiful Soup (`beautifulsoup4`, imported as `bs4`) | Parse HTML to find listing data in the original collection script. |

The [requirements file](requirements.txt) installs everything needed for the notebook. Only the collection script needs Beautiful Soup.

### Python standard library

These modules come with Python.

- `csv`, `json` and `re` handle CSV exports, nested listing data and text extraction.
- `statistics` provides the normal distribution used in Q–Q plots. `warnings` filters a Seaborn deprecation notice.
- `pathlib` and `tempfile` manage file paths and temporary storage.
- `urllib.parse`, `subprocess`, `sys` and `time` help the collection script build links, run AppleScript, read command-line arguments and wait for pages to load.

## Run the sample notebook

The notebook opens the 42-row sample and runs offline after setup. Contact details, original listing IDs, links, full descriptions and exact map coordinates stay private.

From this folder, use Python 3.12 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab data_cleaning/Pune_Data_Cleaning_Demo.ipynb
```

On Windows, activate the environment with `.\.venv\Scripts\Activate.ps1` in PowerShell. In VS Code, select the same environment as the notebook kernel.

Choose **Run All**. The notebook sets aside two project summaries and saves five local files in `outputs/demo/`. The cleaned sample has **40 rows and 32 fields**, plus a source index in the CSV.

| File | Contents |
| --- | --- |
| `cleaned.csv` | Retained listings and derived fields |
| `demo_cleaned.csv` | Comparison file checked against the published 40-row sample by the final cell |
| `review.csv` | Public row label, flags and decision for each property checked |
| `estimates.csv` | How each missing value was estimated |
| `bounds.csv` | Lower and upper limits for numerical fields |

The [collection script](collection/README.md) is included for reference. Running the notebook does not visit 99acres.
