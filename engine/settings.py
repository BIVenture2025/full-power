"""Every choice in one place. The readings are real; the rates are published; nothing is scaled."""
TOP_SHARE = 80                               # "near full power": at or above this % of the highest half hour of the year
LOW_SHARE = 10                               # "almost idle": below this %
LIMITS = list(range(250, 601, 25))           # power limits tested by the notebook, kW
LIMIT = 450                                  # limit shown first, kW
KW_RATE, KWH_RATE = 89.27, 29.83             # Malaysia, medium voltage general, from 1 July 2025: RM per kW a month (29.43 capacity + 59.84 network), sen per kWh
KOREA_KW = 8320                              # Korea, industrial (B), high voltage A, option II, rates of 2018: won per kW a month
KOREA_KWH = {"Summer": (56.1, 109.0, 191.1), "Spring and autumn": (56.1, 78.6, 109.3), "Winter": (63.1, 109.2, 166.7)}   # light, medium, maximum load band
SEASON = {1: "Winter", 2: "Winter", 3: "Spring and autumn", 4: "Spring and autumn", 5: "Spring and autumn", 6: "Summer", 7: "Summer", 8: "Summer", 9: "Spring and autumn", 10: "Spring and autumn", 11: "Winter", 12: "Winter"}
KOREA_AVG = 113.78                           # won per kWh: the three bands and seasons weighted with the plant's own hours (count.py)
