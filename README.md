# Full Power: how often a factory needs its highest power

*Weekend Project 3 of 10: one factory floor, one question a week, one more tool each time.*

A four-page Power BI report on real energy readings of a steel plant in Gwangyang, South Korea: every 15 minutes of 2018. It shows how rarely the
plant needs its full power, and what would wait if it had a power limit. The limits were tested in Microsoft Fabric.

**[Open the live report](https://app.powerbi.com/view?r=eyJrIjoiZGQ3NGFiYmQtNjEyOC00YzZkLTk0ODQtY2QwNTY2MmJjNzBlIiwidCI6IjQ5MDk0YTAyLTRjNzktNGEyYy1iZDdmLThlZTBmMjgzN2Y0MSJ9)**, no sign-in needed.

**Rebuild guide:** https://biventure2025.github.io/full-power/docs/guide.html

![Power page](docs/img/power.jpg)

## What the data shows

- **Near full power for 79 hours a year.** Only then is the plant at or above 80% of its highest half hour (587 kW). More than half of those hours are in January.
- **Almost idle for 60% of the time.** Below 10% of the highest: nights, weekends, lunch.
- **A limit costs little waiting.** At 450 kW the highest power is 23% lower. 0.4% of the energy has to wait, on 80 days, usually for 30 minutes and at most for 6 hours.
- **What that is worth depends on the rates.** The 12 highest half hours, one a month, set 32% of the yearly bill at South Korean rates of 2018 and 66% at Malaysian rates from July 2025. In the report you enter your own.

![Limit page](docs/img/limit.jpg)

## Open it in five minutes

Download this repository, open `report/P50_FullPower.pbip` in Power BI Desktop and press **Refresh**. The data travels inside the model: no sign-in, no Fabric needed.

## How it is built

| Folder | What is in it |
|---|---|
| `data/` | The raw UCI file and the four result files the notebooks wrote |
| `fabric/` | The two notebooks, ready to import into Microsoft Fabric |
| `engine/count.py`, `facts.py` | Count 497 figures again in plain Python, without the notebooks |
| `engine/build_report.py`, `measures.py`, `pages.py` | Write the Power BI model and report |
| `report/` | The finished Power BI project: 57 measures, 6 DAX functions, 4 pages |
| `checks/` | The expected figures, the query that reads them from the model, and the tool that compares |
| `kit/` | The theme generator and helpers the page builder uses |
| `docs/` | Rebuild guide and build record |

**Do you need Fabric for this?** No. 35,000 readings fit in Power BI alone. Fabric is here for the test of the limits, where every half hour depends on the one before, and as a base for the next episodes.

## Known limits

One plant, one year, 2018. The test assumes that all work can wait, which is not true for every machine. The rates are examples without fuel adjustment, taxes and
fixed charges. In Malaysia the charge per kW starts at medium voltage, and a plant of this size may be on low voltage, where it does not exist. No savings promise.
The full list is in [docs/BUILD_RECORD.md](docs/BUILD_RECORD.md).

## Licence and contact

Code: MIT. Data: V E, S., Shin, C. and Cho, Y. (2021), *Steel Industry Energy Consumption*, UCI Machine Learning Repository, https://doi.org/10.24432/C52G8C, CC BY 4.0. An independent exercise, no link with the plant's owner.

Built by Yeong Wai Son, Kuala Lumpur · waisonyeong@gmail.com · [Portfolio](https://biventure2025.github.io)
