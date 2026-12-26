# Cleaning output

The [public comparison file](demo_cleaned.csv) has 32 columns. It replaces the constant `record_type` field with `record_id`, the public label shared with [the raw sample](demo.csv). The notebook's local `cleaned.csv` keeps `record_type` and adds `source_index`, the zero-based input row number used in the review and estimate files. Blank values mean the information was missing, unclear or did not apply.

| Field | Meaning |
| --- | --- |
| `record_id` | Public lookup label used to match a listing to its raw row. |
| `DESCRIPTION` | Short balcony phrase when available in the public file. Full descriptions stay private. |
| `PROPERTY_TYPE` | Type of home or plot. |
| `FURNISH` | Furnishing category supplied by the listing. |
| `AGE` | Approximate years. Uses the top of a closed range, 10 for 10+ years and 0 for under construction. The original band is in the review file. |
| `TOTAL_FLOOR` | Total building floors, including estimates where supported. |
| `FEATURES` | Recognised features from the listing codes. |
| `MAP_DETAILS` | Coordinates are withheld, so this column is blank in the public output. |
| `FORMATTED` | Selected JSON fields used for floor and furniture details. |
| `VALUE_LABEL` | Ownership label, when supplied. |
| `PER_UNIT_AREA_TYPE` | Area basis used for the quoted rate. |
| `AREA_TYPE` | Area basis used for the listed size, such as carpet area. |
| `Area(sqft)` | Listed size in square feet. |
| `Area(sq.m.)` | Listed size in square metres. |
| `price_low` | Lower asking price in Indian rupees. |
| `price_high` | Upper asking price in Indian rupees. Equal to the lower price for a single quote. |
| `Price/sqft` | Quoted rupees per square foot. |
| `BHK` | Bedroom count from the title or the original bedroom field. |
| `CITY` | City stated in the listing or location data. |
| `Property/Society_Detail` | A group label in place of the original subtitle, or a fallback area label. |
| `LOCALITY` | Neighbourhood or fallback location label. |
| `FACING` | Direction, where known. |
| `BATHROOM_NUM` | Number of bathrooms. |
| `BATHROOM_ATTACHED` | Source flag for attached bathrooms. |
| `BALCONY_NUM` | Balcony count from the listing, description or group median. |
| `BALCONY_ATTACHED` | Source flag for attached balconies. |
| `Luxury_Score` | Sum of points for distinct recognised features, or a group estimate. |
| `Floor_Number` | Floor or floors occupied by the property. Ground and basement labels are preserved. |
| `Furniture_Names` | Listed items or a confirmed unfurnished label. |
| `Furnishing_Score` | Points for furniture, zero for confirmed unfurnished homes, or a category estimate. |
| `USP_Score` | Points for selected selling points such as a park view or corner location. |
| `Open_Sides` | Number of sides described as open, or Not Specified. |

The [notebook](../data_cleaning/Pune_Data_Cleaning_Demo.ipynb) includes the point values. The scores describe listing features and have no monetary unit.
