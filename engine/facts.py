"""Facts of the report from the separate count (count.py). Shares no code with the notebooks or the model.
python3 facts.py <raw csv> ../checks/facts.json"""
import json, sys
import count as C, settings as S
F = []; kw, T, top, tot, mon = C.kw, C.T, C.top, C.tot, C.mon
def add(i, dax, v, tol=1e-6): F.append({"id": i, "dax": dax, "value": round(float(v), 6), "tol": tol, "source": "count.py"})
c = lambda m, *f: f"CALCULATE ( [{m}], {', '.join(f)} )" if f else f"[{m}]"
hours = lambda lo, sel=lambda t: True: sum(p >= lo - 1e-9 and sel(t) for t, p in zip(T, kw)) / 2
add("highest", "[Highest Power]", top); add("average", "[Average Power]", sum(kw) / len(kw)); add("energy", "[Energy]", tot, .01); add("low share", "[Low Share]", sum(p < top * .1 for p in kw) / len(kw)); add("hours", "[Hours]", 8760)
add("top day", "INT ( [Top Day] )", (C.dt.date(2018, 11, 22) - C.dt.date(1899, 12, 30)).days)
for q in range(50, 100, 5): f = f"'Near Share'[Near Share] = {q}"; add(f"near {q}", c("Near Hours", f), hours(top * q / 100)); add(f"near days {q}", c("Near Days", f), len({t.date() for t, p in zip(T, kw) if p >= top * q / 100 - 1e-9}))
for m in range(1, 13): f = f"'Month'[Month Number] = {m}"; add(f"near month {m}", c("Near Hours", f), hours(top * .8, lambda t: t.month == m)); add(f"top month {m}", c("Power", f), mon[m])
for i in range(0, 100, 10): add(f"band {i}", c("Band Hours", f"'Power Band'[From %] = {i}"), sum(top * i / 100 <= p + 1e-9 and (p < top * (i + 10) / 100 - 1e-9 or i == 90) for p in kw) / 2)
for h in range(24):
    for n, wd in (("Weekday Power", True), ("Weekend Power", False)): x = [p for t, p in zip(T, kw) if t.hour == h and (t.weekday() < 5) == wd]; add(f"{n} {h}", c(n, f"Hour[Hour Number] = {h}"), sum(x) / len(x))
for L in S.LIMITS:
    r = C.limit(L); f = f"'Power Limit'[Power Limit] = {L}"; pay = 89 * sum(mon.values()); en = .30 * tot; save = 89 * (sum(mon.values()) - sum(r["mon"].values()))
    for n, v, tol in (("Power With Limit", min(L, top), .01), ("Energy Waiting", r["moved"], .01), ("Waiting Share", r["moved"] / tot, 1e-6), ("Days Waiting", r["days"], 0), ("Usual Wait", r["usual"], 0), ("Longest Wait", r["longest"], 0), ("Saving", save, .5), ("Saving Share", save / (pay + en), 1e-6)): add(f"{L} {n}", c(n, f), v, tol)
    add(f"{L} axis days", c("Days At Limit", f"'Limit Result'[Limit kW] = {L}"), r["days"]); add(f"{L} axis saving", c("Saving At Limit", f"'Limit Result'[Limit kW] = {L}"), save, .5)
    if L in (300, 450, 500):
        for m in range(1, 13): add(f"{L} month {m}", c("Month Power With Limit", f, f"'Month'[Month Number] = {m}"), r["mon"][m], .01)
        for m in (1, 6, 11):
            d = min(t.date() for t, p in zip(T, kw) if t.month == m and p == mon[m])
            for s in range(16, 44, 3): k = next(i for i, t in enumerate(T) if t.date() == d and t.hour * 2 + t.minute // 30 == s); add(f"{L} day {m}/{s}", c("Day Power With Limit", f, f"'Month'[Month Number] = {m}", f"'Time of Day'[Slot] = {s}"), r["after"][k], .02); add(f"{L} day {m}/{s} now", c("Day Power", f"'Month'[Month Number] = {m}", f"'Time of Day'[Slot] = {s}"), kw[k])
for a, b in ((89, 30), (30, 20), (150, 60), (0, 30)):
    f = (f"'kW Rate'[kW Rate] = {a}", f"'kWh Price'[kWh Price] = {b}"); p = a * sum(mon.values()); e = b / 100 * tot; add(f"bill {a}/{b}", c("Bill", *f), p + e, .5); add(f"share {a}/{b}", c("Power Share", *f), p / (p + e))
for m in range(1, 13): add(f"energy charge {m}", c("Energy Charge", f"'Month'[Month Number] = {m}"), .3 * sum(p for t, p in zip(T, kw) if t.month == m) / 2, .01)
k = S.KW_RATE * sum(mon.values()); e = S.KWH_RATE / 100 * tot; add("Malaysia", c("Example Share", "Example[Country Order] = 2"), k / (k + e)); add("one kW", "[Year of One kW]", 1068)
ke = sum(v * S.KOREA_KWH[S.SEASON[m]][["Light_Load", "Medium_Load", "Maximum_Load"].index(b)] for (m, b), v in C.bands.items()); kk = S.KOREA_KW * sum(mon.values()); add("Korea", c("Example Share", "Example[Country Order] = 1"), kk / (kk + ke), 1e-4)
json.dump({"facts": F, "outcomes": {}}, open(sys.argv[2], "w"), indent=1); print(len(F), "facts")
