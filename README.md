In Italy, the share of people aged 15 to 29 who are not in work, education or training fell from 23% in 2021 to 13% in 2025. This dataset gives that share for 35 European countries and the EU, since 2000 for most of them, for men and women. It is often called the NEET rate.

Updated annually, after Eurostat publishes a new year. The latest figures are for 2025.

## What stands out

- **Italy's fall since 2021 is the biggest in percentage points,** almost 10. It went from the highest share in the EU to the fourth highest, just behind Bulgaria and Greece. 2021 wasn't a one-off: in Eurostat's adjusted table Italy's share was already 22% in 2019, and peaked at 26% in 2014.
- **In the EU as a whole it is about one young person in nine:** 11% in 2025, down from 13% in 2021. The EU's [goal](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Statistics_on_young_people_neither_in_employment_nor_in_education_or_training) is 9% by 2030, and nine member countries are already there.
- **The range is wide.** The share was 4% in Iceland and 5% in the Netherlands in 2025, 19% in Romania and 26% in Türkiye.
- **Women have the higher share in 29 of 35 countries.** In Türkiye it is 37% for women and 16% for men. In Czechia it is 12% and 4.5%. But in 15 of the 35 the gap is one percentage point or less, and in Spain, Lithuania and Portugal the two are about the same.
- **Most of these young people say they would like to work.** That is so for more than six in ten across the EU. Fewer than four in ten are counted as unemployed, which means looking for a job and able to start soon.
- **Finland's share has risen,** from 9% in 2021 to 11% in 2025.

## Who is counted

Everyone aged 15 to 29 who has no job and had no education or training in the four weeks before the survey. That includes people looking for work and people who aren't, such as those caring for children or relatives, or too ill to work. Someone who worked for even an hour in the survey week counts as in work, and so do most people on paid parental leave. A short course counts as training.

## Data

`data/young-people-not-in-work-or-study.csv` has one row per country, year and sex (`all`, `women`, `men`). `percent` is the share of people that age, leaving out those who didn't answer the question about education. Three more columns split out those who are unemployed, those outside the labour force, and those who would like to work, who overlap with the other two. Most countries start in 2000 to 2002. The EU's figure starts in 2002, Norway in 2003, North Macedonia and Türkiye in 2006, Serbia in 2010, Montenegro in 2011, and Bosnia and Herzegovina in 2021.

## Caveats

- **Don't compare figures before 2021 with later ones.** The survey behind them changed that year in every country. Romania's share jumps from 17% to 20% in this table, but barely moves in [Eurostat's adjusted table](https://ec.europa.eu/eurostat/databrowser/view/lfsi_neet_a/default/table?lang=en), which goes back to 2009 for most countries. Use that one for long comparisons.
- **There are smaller breaks too,** marked in `series_break`. Ten countries have one after 2021, among them Germany, France and Greece.
- **Spain and France still use an older rule for people temporarily laid off.** `different_definition` marks them.
- **Figures for small countries are less certain.** `low_reliability` marks those based on few people.
- **A few jumps look odd.** Switzerland's share leaps to 13% in 2022 and drops to 8% in 2023, and Eurostat's adjusted table leaves out its 2021 and 2022. Cyprus has a one-year leap in 2005.
- **Conscripts and people living in institutions are left out.**
- **The United Kingdom is left out.** Eurostat doesn't allow commercial reuse of its data for countries outside the EU, its candidates and the European Free Trade Association. Kosovo, Albania and Ukraine aren't in this table.

The data doesn't show why the share rises or falls.

## Source and licence

Source: Eurostat, table [edat_lfse_20](https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_20/default/table?lang=en), from the EU Labour Force Survey, retrieved 23 December 2026. Definitions: [Eurostat's metadata](https://ec.europa.eu/eurostat/cache/metadata/en/edat1_esms.htm).

Licence: free to reuse with credit. [Eurostat's notice](https://ec.europa.eu/eurostat/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." The percentages are as published. DataHub picked the columns and turned Eurostat's flags into words, and Eurostat is not responsible for this version. DataHub's own work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/europe-neet-rate/blob/main/.github/workflows/update.yml) downloads the table on the 22nd of January, May and September. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
