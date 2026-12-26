# Findings from the original Pune listings

These figures come from the original run on 1,826 records. The full export stays private. The [public notebook](../data_cleaning/Pune_Data_Cleaning_Demo.ipynb) uses [42 redacted records](../data/demo.csv) to demonstrate the steps. Of the 40 property listings in that sample, 34 met the price comparison rules and one differed by more than 5%. See the [sample notes](../data/README.md).

The [validation report](validation-report.md) compares the checks on the public sample with the full study.

## Which records were included?

| Stage | Count | Reason |
| --- | ---: | --- |
| Raw records | 1,826 | The export combined two types of records. |
| Project summaries set aside | 749 | These rows lacked both individual area measurements. |
| Property listings checked | 1,077 | All had area in square feet and square metres. |
| Listings flagged for review | 424 | At least one statistical, group or consistency check raised a flag. |
| Listings excluded by the final checks | 0 | None had a negative asking price, a nonpositive primary area or an infinite primary measurement. |
| Final table | 1,077 rows × 32 columns | Flagged listings remain available for review. |

The full study included 930 residential apartments, 86 plots, 33 independent houses or villas and 28 other listings. The mix affects the results. For example, bedrooms do not apply to plots.

## How closely did the prices agree?

I compared the lower asking price with **area in square feet × listed rate per square foot**. I required a single positive price, positive measurements and matching area types. This avoids comparing a carpet area with a rate for built-up area.

| Result | Listings |
| --- | ---: |
| Within 5% of the asking price | 823 |
| More than 5% away | 132 |
| Outside the comparison | 122 |

In the public sample, `ROW-0523` lists a 1,050 sq ft flat at ₹11,596 per sq ft. Multiplying the two gives ₹1,21,75,800, which is 43.2% above the asking price of ₹85,00,000. The notebook flags the listing for review. The figures alone cannot tell us whether the difference comes from extra charges, an outdated rate or an entry error.

## How were missing values handled?

I recovered five bedroom counts from the original bedroom field. After source recovery, I used at least three observed values per group and left gaps when there was too little evidence.

| Field | Missing before medians | Estimated | Still missing |
| --- | ---: | ---: | ---: |
| BHK | 86 | 0 | 86 |
| Balconies | 89 | 3 | 86 |
| Luxury score | 52 | 48 | 4 |
| Furnishing score | 119 | 0 | 119 |
| Total floors | 24 | 0 | 24 |

All 86 missing bedroom counts belonged to plots. I also found 13 listings labelled unfurnished that listed furniture. I kept the conflicting details for review.

## How were outliers handled?

The notebook checks skewness, kurtosis and a normal Q–Q plot. For roughly normal data it uses the mean plus or minus three standard deviations. For other distributions with enough variation it uses the 1.5 × IQR rule. It also compares similar listings by property type, locality and area basis when enough examples exist.

The column checks flagged 266 distinct listings. Combining them with group comparisons and consistency checks raised that count to 424. One listing can trigger several checks, so adding the individual counts would double-count some listings.

## Limits

- These are asking prices from one website. They cannot establish sale prices or represent every Pune neighbourhood.
- A listing ID identifies an ad. Different agents may advertise the same home.
- Age values approximate ranges. The luxury, furnishing and selling-point scores use judgement-based weights.
- The 424 flagged listings have not all been independently verified. The comparison thresholds are screening rules.
