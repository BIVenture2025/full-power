"""count.py - a separate count of the main figures from the raw file, in plain Python. Shares no code with the notebooks or the model.
    python3 count.py <raw csv> <facts out json>"""
import csv, datetime as dt, json, statistics as st, sys
from collections import defaultdict
import settings as S
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
half, bands = defaultdict(float), defaultdict(float)
for r in rows:
    day = dt.datetime.strptime(r["date"][:10], "%d/%m/%Y"); sec = int(r["NSM"]) or 86400              # midnight belongs to the end of its day
    a = day + dt.timedelta(seconds=sec - 900); k = float(r["Usage_kWh"])                               # start of the quarter hour
    half[a.replace(minute=a.minute // 30 * 30)] += k; bands[(a.month, r["Load_Type"])] += k
T = sorted(half); kw = [half[t] * 2 for t in T]; tot = sum(half.values()); top = max(kw)
mon = {m: max(half[t] * 2 for t in T if t.month == m) for m in range(1, 13)}
def limit(c):
    wait, after, back = 0.0, [], []
    for p in kw:
        need = p / 2 + wait; run = min(need, c / 2); wait = need - run
        if wait < 1e-9: wait = 0.0
        after.append(run * 2); back.append(wait)
    days, run_, best, waits = set(), 0, 0, []
    for t, w in zip(T, back):
        if w > 0: days.add(t.date()); run_ += 1; best = max(best, run_)
        elif run_: waits.append(run_ / 2); run_ = 0
    if run_: waits.append(run_ / 2)
    moved = sum(max(0, b - a) for a, b in zip(after, kw)) / 2
    m2 = {m: max(a for a, t in zip(after, T) if t.month == m) for m in range(1, 13)}
    return dict(days=len(days), moved=moved, usual=st.median(waits) if waits else 0, longest=best / 2, left=back[-1], mon=m2, spells=len(waits), after=after)
if __name__ == "__main__":
    print("half hours", len(T), "kWh", round(tot, 2), "top", top, T[kw.index(top)], "avg", round(sum(kw) / len(kw), 2))
    for q in (50, 60, 70, 80, 90): print(q, "% hours", sum(p >= top * q / 100 for p in kw) / 2)
    print("low share", sum(p < top * .1 for p in kw) / len(kw))
    k = S.KW_RATE * sum(mon.values()); e = tot * S.KWH_RATE / 100; print("MY kW", round(k), "kWh", round(e), "share", k / (k + e))
    ke = sum(v * S.KOREA_KWH[S.SEASON[m]][["Light_Load", "Medium_Load", "Maximum_Load"].index(b)] for (m, b), v in bands.items()); kk = S.KOREA_KW * sum(mon.values()); print("KR kW", round(kk), "kWh", round(ke), "share", kk / (kk + ke), "avg won", ke / tot)
    for c in S.LIMITS:
        L = limit(c); s = sum(mon.values()) - sum(L["mon"].values()); print(c, {x: round(L[x], 2) for x in ("days", "moved", "usual", "longest", "left", "spells")}, "moved %", round(L["moved"] / tot * 100, 3), "top cut %", round((1 - c / top) * 100), "kW-months saved", round(s), "RM", round(s * S.KW_RATE), "%", round(s * S.KW_RATE / (k + e) * 100, 1))
    wd = defaultdict(list)
    for t, p in zip(T, kw): wd[(t.weekday() < 5, t.hour)].append(p)
    print({h: round(sum(wd[(True, h)]) / len(wd[(True, h)])) for h in range(24)}); near = [t for t, p in zip(T, kw) if p >= .8 * top]; print("near by hour", {h: sum(t.hour == h for t in near) / 2 for h in range(24)}, "days", len({t.date() for t in near}), "by month", {m: sum(t.month == m for t in near) / 2 for m in range(1, 13)})
