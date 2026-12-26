# Sample of raw Pune listings

[Raw sample](demo.csv) · [Cleaned sample](demo_cleaned.csv) · [See the cleaning notebook](../data_cleaning/Pune_Data_Cleaning_Demo.ipynb) · [Read the output dictionary](columns.md)

This sample contains the first 40 property listings and the first two project summaries from the 99acres export, in their original order. It keeps all 225 headers, including the original spelling and capitalization. Gaps in the public row numbers reflect the rows left out. The table below shows a few columns from the first four records.

| Public row | record_type | price_low | AREA | SECONDARY_AREA | FURNISH | AGE |
| --- | --- | ---: | --- | --- | ---: | ---: |
| ROW-0001 | property | 29200000 | 1572 sqft | 146.04 sq.m. | 0 | 6 |
| ROW-0002 | property | 6100000 | 1130 sqft | 104.98 sq.m. | 2 | 1 |
| ROW-0003 | project | 17791247 | | | | |
| ROW-0004 | project | 11400000 | | | | |

The first two rows have sizes with units attached. The project summaries have prices but lack individual area measurements. Some project fields have lowercase names such as `price`, while individual listings use `PRICE`. Keep the original capitalization when reading the file.

## Comparing the samples

Search for a `record_id` in [demo.csv](demo.csv) and [demo_cleaned.csv](demo_cleaned.csv). All 40 properties have a matching row. The two project summaries, `ROW-0003` and `ROW-0004`, are only in the raw file. The [validation report](../reports/validation-report.md) walks through three examples.

## What the raw values look like

The first row includes the following fields. The nested objects in the CSV are stored as text.

- `FEATURES` contains `44,1,12,45,2,3,26,5,6,29,21`.
- `TOP_USPS` contains `["13th of 23 Floors", "Overlooking Park", "2 side open", "East Facing"]`.
- The `FLOOR_NUMBER` entry inside `FORMATTED` is `"13"`. The notebook extracts it into its own column.

## How to read the redactions

- **Empty cell** means the source cell was empty.
- **`[withheld]`** means there was a value in the source. This marker replaces contact and profile details, map coordinates, links, media, several identifiers and other fields excluded from the public copy. The notebook treats it as unavailable.
- **`ROW-…` and `Group-…`** replace original listing IDs and names of buildings, societies and similar groups. Row labels are for tracing rows within this file only.
- **Descriptions** retain only short balcony phrases where found. Project titles and full advertising text are withheld.
- **Nested data** in `location` and `FORMATTED` contains selected fields. The export retains locality names, prices, areas, category codes and feature lists. These details can still make some listings recognizable.

This small sample demonstrates the cleaning steps. The [report](../reports/findings.md) summarises the full private export, so its counts and statistical limits differ from the sample.
