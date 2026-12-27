# Build record: Full Power

Built on 27 December 2026.

## Sources
| Used | Source |
|---|---|
| 35,040 readings of 15 minutes, 2018 | UCI Machine Learning Repository, data set 851, CC BY 4.0 |
| Malaysia: RM29.43 capacity and RM59.84 network per kW a month, 29.83 sen per kWh, medium voltage general, from 1 July 2025 | myTNB tariff page as shown by a search engine (the page itself did not open), and four published guides that agree on the rates |
| South Korea: 8,320 won per kW a month; energy 56.1 to 191.1 won per kWh by season and time band, industrial (B), high voltage A, option II, 2018 | A paper in the Transactions of the Korean Institute of Electrical Engineers with the full table; an issue paper of the Korea Energy Economics Institute agrees on part of it |

## Decisions
| Decision | Why |
|---|---|
| The story starts with power, not with money | An earlier version put Malaysian rates on this Korean plant and called the result the story. The share it found came mostly from the rates |
| Nothing is scaled | The plant is shown at its real size |
| Power is the average of a half hour | A half hour is a common billing step. Quarter hours would give a slightly higher top |
| The limits are tested in a notebook | Work that waits changes the next half hour, and the one after it. That is a loop, not a sum |
| The rates are sliders | Every reader pays something else |

## Checks
| Check | Result |
|---|---|
| Notebook results against a separate count in plain Python | 263,040 figures, 0 different |
| Report figures against the same count, in Power BI Desktop and online | 497 of 497 |
| Energy in the year, before and after each limit | Equal for all 15 limits, nothing left waiting |
| Headlines | Read at 15 limits, 10 levels and 4 rates |
| Sliders and a month click, by hand online | Every page follows; a value between two steps goes to the nearest step |

## Faults found while building, and how
| Fault | Found by |
|---|---|
| The file puts the last quarter hour of each day under 00:00 of the same day, so it looks like the first | Counting readings per day, in order |
| Two charts cut the day off with a scroll bar | Looking at the page |
| A text read "6. hours" | Looking at the page |
| "Today" as the name of a line from 2018 | Reading the page as a visitor |

## Limits
- One plant, one year. Another plant can have a flat day and nothing to gain.
- All work is assumed to wait. The test does not know which machine runs.
- Some sources say that in Malaysia only the highest demand from 2pm to 10pm on weekdays is charged. Counted that way the share is 65% instead of 66%.
- The Korean utility can also look back at earlier months for the highest demand. Counted that way the share is about 35% instead of 32%.
- Fuel adjustment, taxes and fixed charges are left out.
