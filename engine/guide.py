"""Words of the Guide page. Numbers come from settings.py, so they cannot drift from the calculation."""
import settings as S
GUIDE_PAGES = [("Power", "How much of the year does the plant need its full power?", "Move the slider to change what counts as near full power."),
               ("Limit", "What would wait if the plant had a power limit?", "Set a limit. Click a month to see its highest day."),
               ("Cost", "What does the highest power cost?", "Set your own two rates. The start values are Malaysia's, as an example.")]
WORDS = [("Power, kW", "How much electricity the plant takes at one moment. Here: the average of a half hour"), ("Energy, kWh", "Power added up over time. 100 kW for one hour is 100 kWh"),
         ("Highest half hour", "The half hour with the most power, in a month or in the year"), ("Near full power", f"At or above {S.TOP_SHARE}% of the highest half hour of the year. The slider changes it"),
         ("Almost idle", f"Below {S.LOW_SHARE}% of the highest half hour of the year"), ("Power limit", "The plant may not go above it. Work that does not fit waits for a later half hour"),
         ("Usual wait", "Half of the waits are shorter, half are longer")]
ASSUMPTIONS = [("Plant", "One steel plant, South Korea, 2018", "UCI 851, CC BY 4.0, 35,040 readings"),
    ("Size", "As measured, not scaled", "Highest half hour 587 kW"),
    ("Limit", "All work can wait", "Not true for every machine"),
    ("Malaysia, example", f"RM{S.KW_RATE} per kW, {S.KWH_RATE} sen per kWh", "Medium voltage general, July 2025"),
    ("Korea, example", f"{S.KOREA_KW:,} won per kW, energy by time band", "Industrial (B), option II, 2018"),
    ("Left out", "Fuel adjustment, taxes, fixed charges", "They differ by country and month")]
STEPS = [("Lakehouse", "Keeps the raw file and the clean tables", "Later episodes can use the same place"),
    ("Notebook 1: load and check", "Moves the midnight readings to the right day, checks all 35,040 readings", "The source file puts them under the wrong day"),
    ("Notebook 2: test the limits", f"Plays the year again under {len(S.LIMITS)} power limits, half hour by half hour", "Waiting work carries over to the next half hour. A report formula cannot do that easily"),
    ("Pipeline", "Runs both notebooks in order, and stops when a check fails", "One click repeats everything"),
    ("This report", "Reads a copy of the results", "The public link does not depend on Fabric")]
