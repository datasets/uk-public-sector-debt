UK public sector net debt was 95.8% of GDP in October 2026, £3.06 trillion. That is close to its pandemic peak of 97.8% in September 2020, and up from 36% at the end of 2007, before the financial crisis; in 1991 it was as low as 22%. This dataset gives the Office for National Statistics' measures of net debt, as a share of GDP and in pounds, and monthly net borrowing, from its public sector finances.

## What stands out

- **Debt jumped twice**: from 36% of GDP at the end of 2007 to 64% by early 2010 after the financial crisis, and from 84% at the end of 2019 to 97% within a year of the pandemic. It has stayed above 90% since, dipping to 92% in early 2023.
- **Borrowing peaked at £311 billion in 2020-21**, the pandemic year, against £45 billion in 2007-08. In 2025-26 the government borrowed £134 billion.
- **This year is running slightly below last**: £111 billion borrowed from April to October 2026, against £119 billion in the same months of 2025.

## Data

- `data/monthly.csv`: one row per month: net debt as a percentage of GDP (from March 1993), net debt in £ billion (end-March only from 1975, monthly from 1993) and net borrowing during the month in £ million (from January 1993).
- `data/quarterly-debt.csv`: net debt as a percentage of GDP at the end of each quarter from 1993, and at the end of March only from 1975 to 1992.

The measures exclude public sector banks (the banks taken into public ownership in 2008), as in the ONS headline figures. Net borrowing is shown as a positive number when the public sector borrows; ONS publishes it with the opposite sign. The latest months are provisional and ONS revises them, often substantially, as tax and spending data come in. Financial years run from April to March.

## Source and licence

Office for National Statistics, [Public sector finances](https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance), time series HF6X (net debt, % of GDP), HF6W (net debt, £ billion) and J5II (net borrowing, £ million) from the PUSF dataset. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Updated monthly. ONS publishes the public sector finances once a month (the next on 22 December 2026); a GitHub Actions job checks daily, rebuilds both files with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for October 2026.
