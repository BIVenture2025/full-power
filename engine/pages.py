"""The four pages, built with kit/lib/ds_kit.py. All pages use the Finance profile, palette Ink."""
def pages(D, P):
    s, b, num, lng = P.s, P.b, P.num, P.lng
    K = lambda **k: D.Kit("ink", "finance", base_profile="finance", **k)
    NAV = 392; out = {}
    def slider(k, name, box, table, title, default, alt, group):
        """A number slider with one value. The default is stored in the file."""
        v = k._v(name, "slicer", box, {"queryState": {"Values": {"projections": [{**k.col(table, table), "active": True}]}}},
                 {"data": [{"properties": {"mode": s("Single"), "numericStart": num(default)}}],
                  "general": [{"properties": {"filter": {"filter": {"Approach": 2, "From": [{"Name": "p", "Entity": table, "Type": 0}], "Where": [{"Condition": {"Comparison": {"ComparisonKind": 0,
                              "Left": {"Column": {"Expression": {"SourceRef": {"Source": "p"}}, "Property": table}}, "Right": {"Literal": {"Value": f"{default}L"}}}}}]}}}}],
                  "header": [{"properties": {"show": b(True), "text": s(title), "textSize": num(k.t["size"]["body"]), "fontFamily": s(k.t["text"]), "fontColor": P.color(k.t["ink_2"])}}],
                  "numericInputStyle": [{"properties": {"textSize": num(k.t["size"]["title"]), "fontFamily": s(k.t["strong"]), "fontColor": P.color(k.t["ink"])}}],
                  "slider": [{"properties": {"show": b(True), "color": P.color(k.t["anchor"])}}]}, alt=alt)
        v["visual"]["syncGroup"] = {"groupName": group, "fieldChanges": True, "filterChanges": True}; return v
    def frame():
        k = K(header=80); g = k.grid; g.row("sliders", 80); g.row("cards", k.t["card_px"], section=False); g.row("main", None); return k, g
    limit = lambda k, box: slider(k, "slLimit", box, "Power Limit", "Power limit, kW", 450, "Slider: the power limit in kilowatt.", "Power Limit")
    # ------------------------------------------------ 1 Power
    k, g = frame()
    out["PagePower"] = ("Power", k, k.shell("Headline Power", ("text", "Data: Steel Industry Energy Consumption, UCI 851, CC BY 4.0. One steel plant in Gwangyang, South Korea, 2018, as measured"), nav_width=NAV) + [
        slider(k, "slNear", g.at("sliders", 0, 4), "Near Share", "Near full power means at least this % of the highest", 80, "Slider: what counts as near full power, in percent of the highest half hour.", "Near Share"),
        k.text("why", g.at("sliders", 5, 7), ("text", "Why it matters: many plants pay every month for their highest power, even when they need it for a few hours. So the question is not only how much the plant uses, but what runs at the same time."), "body", colour="ink_2", alt="Why the highest power matters."),
        k.card("kpis", g.at("cards", 0, 12), [("Highest Power", "Highest half hour of the year", "Ref Highest"), ("Near Hours", "Hours near full power", "Ref Near"), ("Low Share", "Time almost idle", "Ref Low"), ("Average Power", "Average power", "Ref Average")],
               "Four figures: highest half hour of the year, hours near full power, share of time almost idle and average power."),
        k.chart("bands", "clusteredColumnChart", g.at("main", 0, 5), k.col("Power Band", "Power Band", "Power, % of the highest half hour"), [k.m("Band Hours", "Hours")], ("text", "Hours at each level of power"), ("text", "Hours in the year"), "Column chart of hours in the year at each level of power.", colours=["anchor"], labels=True, units=1, precision=0, sort=P.by_column("Power Band", "Power Band")),
        k.chart("day", "lineChart", g.at("main", 5, 4), k.col("Hour", "Hour Number", "Hour of the day"), [k.m("Weekday Power", "Weekday"), k.m("Weekend Power", "Weekend")], ("text", "An average day"), ("text", "Average kW by hour"), "Line chart of average power by hour of the day, weekdays and weekend.", colours=["anchor", "ink_3"], legend=True, value_axis=True, units=1, precision=0, sort=P.by_column("Hour", "Hour Number")),
        k.chart("months", "clusteredColumnChart", g.at("main", 9, 3), k.col("Month", "Month"), [k.m("Near Hours", "Hours")], ("text", "Near full power, by month"), "Sub Near", "Column chart of hours near full power by month.", colours=["anchor"], labels=True, units=1, precision=1, sort=P.by_column("Month", "Month"))])
    # ------------------------------------------------ 2 Limit
    k, g = frame()
    out["PageLimit"] = ("Limit", k, k.shell("Headline Limit", ("text", "Limits tested half hour by half hour in Microsoft Fabric. It assumes that all work can wait, which is not true for every machine. Data: UCI 851, CC BY 4.0, 2018"), nav_width=NAV) + [
        limit(k, g.at("sliders", 0, 4)),
        k.text("how", g.at("sliders", 5, 7), ("text", "What if the plant could not go above a limit? The same work is done and the same energy is used. Work that does not fit under the limit waits, and runs as soon as there is room."), "body", colour="ink_2", alt="How the limit works."),
        k.card("kpis", g.at("cards", 0, 12), [("Power With Limit", "Highest half hour with the limit", "Ref With Limit"), ("Waiting Share", "Energy that has to wait", "Ref Waiting"), ("Days Waiting", "Days with work waiting", "Ref Days"), ("Usual Wait", "Usual wait, hours", "Ref Wait")],
               "Four figures: highest half hour with the limit, share of energy that waits, days with work waiting and the usual wait."),
        k.chart("months", "clusteredColumnChart", g.at("main", 0, 4), k.col("Month", "Month"), [k.m("Power", "As measured"), k.m("Month Power With Limit", "With the limit")], ("text", "Highest half hour of each month"), ("text", "kW. Click a month to see its highest day"), "Column chart of the highest half hour of each month, as measured and with the limit.", colours=["ink_3", "anchor"], legend=True, value_axis=True, units=1, precision=0, sort=P.by_column("Month", "Month")),
        k.chart("day", "lineChart", g.at("main", 4, 5), k.col("Time of Day", "Clock Hour", "Hour of the day"), [k.m("Day Power", "As measured"), k.m("Day Power With Limit", "With the limit")], ("text", "The highest day"), "Sub Day", "Line chart of power by half hour on the highest day, as measured and with the limit.", colours=["ink_3", "anchor"], legend=True, value_axis=True, units=1, precision=0, sort=P.by_column("Time of Day", "Clock Hour")),
        k.chart("curve", "lineChart", g.at("main", 9, 3), k.col("Limit Result", "Limit kW", "Power limit, kW"), [k.m("Days At Limit", "Days")], ("text", "A lower limit, more waiting"), ("text", "Days with work waiting, by limit"), "Line chart of days with work waiting by power limit.", colours=["anchor"], value_axis=True, units=1, precision=0, sort=P.by_column("Limit Result", "Limit kW"))])
    # ------------------------------------------------ 3 Cost
    k, g = frame(); at = lambda i: g.at("sliders", i * 4, 4)
    out["PageCost"] = ("Cost", k, k.shell("Headline Cost", ("text", "Rates are examples: enter your own. Without fuel adjustment, taxes and fixed charges. In Malaysia the charge per kW starts at medium voltage; a plant of this size may be on low voltage"), nav_width=NAV) + [
        limit(k, at(0)), slider(k, "slKw", at(1), "kW Rate", "Charge per kW of highest power, RM a month", 89, "Slider: charge for each kilowatt of a month's highest half hour, in ringgit.", "kW Rate"),
        slider(k, "slKwh", at(2), "kWh Price", "Price of energy, sen per kWh", 30, "Slider: price of one kilowatt hour, in sen.", "kWh Price"),
        k.card("kpis", g.at("cards", 0, 12), [("Bill", "Yearly bill, two charges", "Ref Bill"), ("Power Charge", "Set by 12 half hours", "Ref Power Charge"), ("Saving", "Saved with the limit, a year", "Ref Saving"), ("Year of One kW", "One kW more, for a year", "Ref One kW")],
               "Four figures: yearly bill, part set by the highest half hours, yearly saving with the limit and the yearly cost of one more kilowatt.", units={"Bill": 1000, "Power Charge": 1000, "Saving": 1000}, precision=0),
        k.chart("bill", "columnChart", g.at("main", 0, 5), k.col("Month", "Month"), [k.m("Energy Charge", "Energy used"), k.m("Power Charge", "Highest half hour")], ("text", "What each month's bill is made of"), ("text", "RM thousand"), "Stacked column chart of the monthly bill: energy used and highest half hour.", colours=["ink_3", "anchor"], legend=True, value_axis=True, units=1000, precision=0, sort=P.by_column("Month", "Month")),
        k.chart("save", "clusteredColumnChart", g.at("main", 5, 4), k.col("Limit Result", "Limit kW", "Power limit, kW"), [k.m("Saving At Limit", "Saved")], ("text", "What each limit saves"), ("text", "RM thousand a year, at your rates"), "Column chart of the yearly saving by power limit.", colours=["anchor"], value_axis=True, units=1000, precision=0, sort=P.by_column("Limit Result", "Limit kW")),
        k.chart("country", "clusteredColumnChart", g.at("main", 9, 3), k.col("Example", "Country"), [k.m("Example Share", "Share of the bill")], ("text", "Same plant, two countries' rates"), ("text", "Share of the bill set by 12 half hours"), "Column chart of the share of the bill set by the highest half hours at the rates of South Korea and Malaysia.", colours=["anchor"], labels=True, sort=P.by_column("Example", "Country"))])
    # ------------------------------------------------ 4 Guide
    k = K(header=48); g = k.grid; g.row("top", 128); g.row("low", 216, section=False); g.row("made", None, section=False)
    out["PageGuide"] = ("Guide", k, k.shell(("text", "Weekend Project 3 of 10. How to read this report, and what it assumes"), ("text", "Data: Steel Industry Energy Consumption, UCI 851, CC BY 4.0. An independent exercise, no link with the plant's owner"), nav_width=NAV) + [
        k.table("pages", g.at("top", 0, 12), [k.col("Guide Page", "Page"), k.col("Guide Page", "Question", "Question it answers"), k.col("Guide Page", "How to use it")], ("text", "Pages"), None, "Table of the pages and the question each one answers.", sort=P.by_column("Guide Page", "Page")),
        k.table("words", g.at("low", 0, 6), [k.col("Word", "Term"), k.col("Word", "Meaning")], ("text", "Words"), None, "Table of terms and what they mean.", sort=P.by_column("Word", "Term")),
        k.table("assume", g.at("low", 6, 6), [k.col("Assumption", "Assumption"), k.col("Assumption", "Used"), k.col("Assumption", "Basis")], ("text", "What the figures assume"), None, "Table of the assumptions and their basis.", sort=P.by_column("Assumption", "Assumption")),
        k.table("made", g.at("made", 0, 12), [k.col("Build Step", "Part"), k.col("Build Step", "What it does"), k.col("Build Step", "Why it is there")], ("text", "How the figures were made, in Microsoft Fabric"), None, "Table of the parts of Microsoft Fabric that were used and why.", sort=P.by_column("Build Step", "Part"))])
    return out
