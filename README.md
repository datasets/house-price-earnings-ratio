A typical home in England cost 7.6 years of typical earnings in 2025, down from a peak of 9.1 in 2021; the ratio runs from 3.9 in Hyndburn to 21.9 in Kensington and Chelsea. House prices as a multiple of earnings in every local authority, region and country of England and Wales, every year since 2002. From the Office for National Statistics, updated annually.

## What stands out

- **Homes cost far more relative to pay than in 2002.** A median home in England cost 5.1 times median full-time earnings in 2002 and 7.6 times in 2025 (£300,000 against £39,000); the peak was 9.1 in 2021.
- **London is in a league of its own.** London's ratio was 11.4 in 2025 (13.6 in 2021); Kensington and Chelsea (21.9) and Westminster (16.4) top the 316 local authorities with a ratio (City of London and the Isles of Scilly have no earnings figure), and 54 have ratios above 10.
- **The north and Wales are cheapest.** The North East's ratio was 4.9 and Wales's 5.9; Hyndburn (3.9) and Burnley (3.9) are the lowest.

## Data

### data/house-price-earnings-ratio.csv

One row per area and year, 2002-2025 (7,920 rows: England and Wales, England, Wales, nine English regions and 318 local authority districts): median and lower-quartile house prices, gross annual residence-based earnings and their ratios, with each local authority's region.

## Caveats

- **Earnings are for full-time employees living in the area** (residence-based), from the Annual Survey of Hours and Earnings; they exclude the self-employed and part-time workers, and for some areas ONS uses annualised weekly earnings.
- **House prices** are for the year ending September, from HM Land Registry sales; they cover all dwelling types and exclude some sales (e.g. right-to-buy).
- **Small areas** have fewer sales and survey responses, so year-to-year changes can be noisy; some values are not available.

## Source and licence

Source: Office for National Statistics, "House price to residence-based earnings ratio" (current edition), https://www.ons.gov.uk/peoplepopulationandcommunity/housing/datasets/ratioofhousepricetoresidencebasedearningslowerquartileandmedian, tables 1, 2, 5 and 6, downloaded 19 December 2026; `archive/aff2.xlsx` is the workbook as downloaded.

Licence: Open Government Licence v3.0. Source: Office for National Statistics. Contains HM Land Registry data © Crown copyright and database right.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks the ONS workbook each month, rebuilds the CSV when a new edition appears (usually March) and commits it after the data gate passes.
