# Where the data came from

The original project used [99acres listings for Pune](https://www.99acres.com/search/property/buy/pune?city=19&keyword=Pune&preference=S&res_com=R). The input included ads for individual properties and summaries for entire projects.

[The original collection script](pune.py) is here for reference. It reads listing data embedded in the page, checks the page number and saves progress locally. It skips repeated IDs of the same record type when writing the CSV. Ads with different IDs can still describe the same property.

This script was built for macOS, Google Chrome, AppleScript and Beautiful Soup (`beautifulsoup4`). It expects a Chrome window ID and pauses if the site asks for manual verification. Page layouts and access rules can change. The notebook does not require the script, browser access or a live website.

The [redacted sample](../data/demo.csv) includes 42 real rows and all 225 column names. [Privacy notes](../data/README.md) explain the changes. The original CSV, contact details, browser files and cached pages stay private. If you have an authorised export with the same fields, work on a separate local copy of the notebook and change `csv_path` there. Keep the copy, its cell outputs and any exported CSVs private.
