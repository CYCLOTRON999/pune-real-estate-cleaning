# How the cleaning was checked

[Raw sample](../data/demo.csv) · [Cleaned sample](../data/demo_cleaned.csv) · [Notebook](../data_cleaning/Pune_Data_Cleaning_Demo.ipynb)

The sample contains 40 listings and two project summaries. All 40 property listings appear once in the cleaned sample. Both project summaries are set aside. The full study covers 1,077 listings and 749 project summaries. Its totals are included for context. Only the sample can be rerun from this repository.

## Check three rows

Search for the same `record_id` in both CSVs.

| Row | Raw evidence | Cleaning decision |
| --- | --- | --- |
| `ROW-0001` | The title says 3 BHK, the area is `1572 sqft` and the floor is inside `FORMATTED`. | Extracted 3 bedrooms, a numeric area of 1572.0 and floor 13. |
| `ROW-0520` | The furnishing label says Unfurnished. The item codes indicate an air conditioner, light and fan. | Kept the label and items. Flagged the conflict for review. |
| `ROW-0523` | 1,050 sq ft × ₹11,596 per sq ft gives ₹1,21,75,800. The asking price is ₹85,00,000. | Kept the asking price and flagged the 43.2% difference. |

## What matched?

| Check | Public sample | Full study |
| --- | ---: | ---: |
| Bedroom counts matching the source bedroom field | 37 of 37 | 991 of 991 |
| Decoded furnishing categories matching a nonblank label in the JSON | 32 of 32 | 958 of 958 |
| Area conversions within 1% | 40 of 40 | 1,077 of 1,077 |
| Both asking price bounds unchanged | 40 of 40 | 1,077 of 1,077 |
| Price differences above 5% among comparable listings | 1 of 34 | 132 of 955 |
| Conflicts between furnishing labels and listed items | 1 | 13 |
| Distinct listings flagged by any check | 21 | 424 |
| Listings removed by the final exclusion rules | 0 | 0 |

A row-by-row review of the public titles found 37 bedroom counts matching the cleaned values. All three plots had blank bedroom counts. The 37 homes included two 1 BHK, fifteen 2 BHK, fourteen 3 BHK, five 4 BHK and one 5 BHK.

The area check multiplies square metres by 10.7639 and compares the result with square feet. The largest difference was 0.008% in the sample and 0.012% in the full study, rounded to three decimal places.

These checks measure agreement between fields in the export. The same source can repeat an error. A public row label tracks a listing through cleaning, but separate ads can still describe the same home.

## Why some values stayed blank

The source uses `N` in the feature field on 9 public listings and 38 in the full study. Five of those nine sample listings also contain amenity codes. The meaning of `N` is unclear. The cleaned feature list therefore stays blank when no code can be decoded. The raw sample keeps the original value.

A blank feature list can still have an **estimated luxury score**. The sample had 10 missing luxury scores. Six received a group median and four stayed blank. The original feature names were never guessed. The notebook records the method for each estimate in `outputs/demo/estimates.csv`.

## How accurate were the estimated luxury scores?

The notebook temporarily hides one known score at a time. It uses at least three other scores from the same locality and property type, then falls back to the property type alone. It compares that estimate with the median of all remaining scores on exactly the same rows.

| Test | Public sample | Full study |
| --- | ---: | ---: |
| Known scores | 30 | 1,025 |
| Scores with enough peers to test | 25 | 1,019 |
| Group median, mean absolute error | 3.12 points | 4.28 points |
| Overall median, mean absolute error | 3.12 points | 5.08 points |

Both methods tied in the public sample. None of its 25 test rows had enough local peers. In the full study, 794 tests used locality and property type, and 225 used property type alone. Grouping reduced the average error by about **0.80 points**.

This test measures how well the method recovers a known score. The score weights reflect judgement. The test cannot establish the true score for a listing with missing data or the effect of amenities on price.

## Reproduce the checks

Run all cells in the [notebook](../data_cleaning/Pune_Data_Cleaning_Demo.ipynb). The last cell checks every row and column against the published cleaned sample. The local review file gives the reasons for each flag. The group test runs only on observed scores and leaves the original values unchanged.
