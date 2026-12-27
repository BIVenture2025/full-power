"""The report's measures and DAX functions, each with a description."""
FM = {"kw": '#,0" kW"', "rm": '"""RM""#,0"', "pct1": "0.0%", "pct0": "0%", "int": "#,0", "one": "#,0.0", "hrs": '#,0" h"'}
COLOURS = [("Quiet", "ink"), ("Bar", "ink_3"), ("Muted", "ink_2"), ("Accent", "anchor")]
FUNCTIONS = [
    ("Local.Setting", "( settingName : STRING )", "LOOKUPVALUE ( Setting[Value], Setting[Setting], settingName )", "One value from the settings table. @param settingName the name as stored."),
    ("Local.HoursFrom", "( lowestKw : DOUBLE )", "DIVIDE ( COUNTROWS ( FILTER ( 'Half Hour', 'Half Hour'[kW] >= lowestKw ) ), Local.Setting ( \"Half hours in an hour\" ) ) + 0", "Hours with at least this much power, for the half hours in the filter. @param lowestKw the lowest power that counts, kW."),
    ("Local.AtLimit", "( resultValue : SCALAR NUMERIC EXPR )", "VAR LimitKw = [Limit Chosen]\nRETURN\n\tCALCULATE ( resultValue, 'Limit Result'[Limit kW] = LimitKw )", "One result of the notebook for the limit that is chosen. @param resultValue the result to read."),
    ("Local.WaitText", "( waitHours : DOUBLE )", "IF ( waitHours < 1, FORMAT ( waitHours * Local.Setting ( \"Minutes in an hour\" ), \"0\" ) & \" minutes\", FORMAT ( waitHours, IF ( waitHours = INT ( waitHours ), \"0\", \"0.0\" ) ) & IF ( waitHours = 1, \" hour\", \" hours\" ) )", "A waiting time in words. @param waitHours the wait in hours."),
    ("Local.Ringgit", "( amountRm : DOUBLE )", "\"RM\" & FORMAT ( amountRm, \"#,0\" )", "An amount in ringgit, as text. @param amountRm the amount in ringgit."),
    ("Local.Power", "( powerKw : DOUBLE )", "FORMAT ( powerKw, \"#,0\" ) & \" kW\"", "A power as text. @param powerKw the power in kW."),
]
M = []
def m(name, dax, fmt, folder, doc): M.append((name, dax, fmt, folder, doc))
# ---- inputs
m("Near Share Chosen", "DIVIDE ( SELECTEDVALUE ( 'Near Share'[Near Share], Local.Setting ( \"Near full power, %\" ) ), 100 )", "pct0", "Inputs", "Share of the highest power that counts as near full power.")
m("Limit Chosen", "SELECTEDVALUE ( 'Power Limit'[Power Limit], Local.Setting ( \"Power limit, kW\" ) )", "kw", "Inputs", "The power limit set by the slider.")
m("Rate per kW", "SELECTEDVALUE ( 'kW Rate'[kW Rate], Local.Setting ( \"Charge per kW a month, RM\" ) )", "rm", "Inputs", "Charge for each kW of a month's highest half hour, in ringgit.")
m("Rate per kWh", "DIVIDE ( SELECTEDVALUE ( 'kWh Price'[kWh Price], Local.Setting ( \"Price per kWh, sen\" ) ), 100 )", '"""RM""0.00"', "Inputs", "Price of one kWh, in ringgit.")
# ---- power
m("Power", "MAX ( 'Half Hour'[kW] )", "kw", "Power", "Highest half hour in the filter.")
m("Highest Power", "CALCULATE ( [Power], REMOVEFILTERS () )", "kw", "Power", "Highest half hour of the year.")
m("Highest Time", "VAR HighestKw = [Highest Power]\nRETURN\n\tCALCULATE ( MIN ( 'Half Hour'[Start Time] ), REMOVEFILTERS (), 'Half Hour'[kW] = HighestKw )", "d mmm yyyy hh:nn", "Power", "Start of the highest half hour of the year.")
m("Average Power", "AVERAGE ( 'Half Hour'[kW] )", "kw", "Power", "Average power of the half hours in the filter.")
m("Average Share", "DIVIDE ( [Average Power], [Highest Power] )", "pct0", "Power", "Average power as a share of the highest half hour of the year.")
m("Near Level", "[Near Share Chosen] * [Highest Power]", "kw", "Power", "Power from which the plant counts as near full power.")
m("Near Hours", "Local.HoursFrom ( [Near Level] )", "int", "Power", "Hours near full power.")
m("Near Days", "VAR LowestKw = [Near Level]\nRETURN\n\tCALCULATE ( DISTINCTCOUNT ( 'Half Hour'[Day] ), 'Half Hour'[kW] >= LowestKw ) + 0", "int", "Power", "Days with at least one half hour near full power.")
m("Hours", "Local.HoursFrom ( 0 )", "int", "Power", "Hours in the filter.")
m("Low Level", "DIVIDE ( Local.Setting ( \"Almost idle, %\" ), 100 ) * [Highest Power]", "kw", "Power", "Power below which the plant counts as almost idle.")
m("Low Share", "1 - DIVIDE ( Local.HoursFrom ( [Low Level] ), [Hours] )", "pct0", "Power", "Share of the time the plant is almost idle.")
m("Band Hours", "VAR LowKw = SELECTEDVALUE ( 'Power Band'[From %] ) / 100 * [Highest Power]\nVAR HighKw = SELECTEDVALUE ( 'Power Band'[To %] ) / 100 * [Highest Power]\nRETURN\n\tLocal.HoursFrom ( LowKw ) - Local.HoursFrom ( HighKw )", "int", "Power", "Hours in each band of power.")
m("Weekday Power", "CALCULATE ( [Average Power], Weekday[Day Type] = \"Weekday\" )", "kw", "Power", "Average power on weekdays.")
m("Weekend Power", "CALCULATE ( [Average Power], Weekday[Day Type] = \"Weekend\" )", "kw", "Power", "Average power on Saturday and Sunday.")
m("Energy", "DIVIDE ( SUM ( 'Half Hour'[kW] ), Local.Setting ( \"Half hours in an hour\" ) )", "#,0", "Power", "Energy used, kWh.")
# ---- limit
RES = "Local.AtLimit ( MAX ( 'Limit Result'[{}] ) )"
m("Power With Limit", RES.format("Top kW"), "kw", "Limit", "Highest half hour of the year with the limit.")
m("Cut", "1 - DIVIDE ( [Power With Limit], [Highest Power] )", "pct0", "Limit", "How much lower the highest half hour becomes.")
m("Energy Waiting", RES.format("kWh Waiting"), "#,0", "Limit", "Energy that does not fit under the limit and runs later, kWh.")
m("Waiting Share", "DIVIDE ( [Energy Waiting], CALCULATE ( [Energy], REMOVEFILTERS () ) )", '0.0%;-0.0%;0.0%', "Limit", "Energy that runs later as a share of the year.")
m("Days Waiting", RES.format("Days Touched"), "int", "Limit", "Days on which work has to wait.")
m("Usual Wait", RES.format("Usual Wait Hours"), "0.0", "Limit", "Middle length of a wait, hours.")
m("Longest Wait", RES.format("Longest Wait Hours"), "0.0", "Limit", "Longest time in a row with work waiting, hours.")
m("Month Power With Limit", "VAR LimitKw = [Limit Chosen]\nRETURN\n\tCALCULATE ( MAX ( 'Limit Month'[Top kW] ), 'Limit Month'[Limit kW] = LimitKw )", "kw", "Limit", "Highest half hour of the month with the limit.")
m("Top Day", "VAR HighestKw = CALCULATE ( [Power], REMOVEFILTERS ( 'Time of Day' ) )\nRETURN\n\tCALCULATE ( MIN ( 'Half Hour'[Day] ), REMOVEFILTERS ( 'Time of Day' ), 'Half Hour'[kW] = HighestKw )", "d mmmm yyyy", "Limit", "Day of the highest half hour: of the year, or of the month that is picked.")
m("Day Power", "VAR DayPicked = [Top Day]\nRETURN\n\tCALCULATE ( [Power], 'Half Hour'[Day] = DayPicked )", "kw", "Limit", "Power on the highest day, by half hour.")
m("Day Power With Limit", "VAR DayPicked = [Top Day]\nVAR LimitKw = [Limit Chosen]\nVAR TimePicked = CALCULATE ( MAX ( 'Half Hour'[Start Time] ), 'Half Hour'[Day] = DayPicked )\nVAR ChangedKw = CALCULATE ( MAX ( 'Limit Change'[kW After] ), 'Limit Change'[Limit kW] = LimitKw, 'Limit Change'[Start Time] = TimePicked )\nRETURN\n\tCOALESCE ( ChangedKw, [Day Power] )", "kw", "Limit", "Power on the highest day when work above the limit waits.")
m("Days At Limit", "MAX ( 'Limit Result'[Days Touched] )", "int", "Limit", "Days on which work has to wait, for the limit on the axis.")
# ---- cost
m("Power Charge", "[Rate per kW] * SUMX ( 'Month', [Power] )", "rm", "Cost", "Charge for the highest half hour of each month.")
m("Energy Charge", "[Rate per kWh] * [Energy]", "rm", "Cost", "Charge for the energy used.")
m("Bill", "[Power Charge] + [Energy Charge]", "rm", "Cost", "The two charges together.")
m("Power Share", "DIVIDE ( [Power Charge], [Bill] )", "pct0", "Cost", "Share of the bill set by the highest half hour of each month.")
m("Saving", "[Rate per kW] * ( SUMX ( 'Month', [Power] ) - SUMX ( 'Month', [Month Power With Limit] ) )", "rm", "Cost", "Saved in a year with the limit. The energy is the same, only later.")
m("Saving Share", "DIVIDE ( [Saving], [Bill] )", "pct1", "Cost", "Saving as a share of the bill.")
m("Year of One kW", "[Rate per kW] * Local.Setting ( \"Months a year\" )", "rm", "Cost", "What one kW more in every month's highest half hour costs in a year.")
m("Saving At Limit", "VAR LimitKw = MAX ( 'Limit Result'[Limit kW] )\nRETURN\n\t[Rate per kW] * ( SUMX ( 'Month', [Power] ) - SUMX ( 'Month', CALCULATE ( MAX ( 'Limit Month'[Top kW] ), 'Limit Month'[Limit kW] = LimitKw ) ) )", "rm", "Cost", "Saved in a year, for the limit on the axis.")
m("Example Share", "VAR PowerPart = MAX ( Example[Per kW] ) * SUMX ( 'Month', [Power] )\nVAR EnergyPart = MAX ( Example[Per kWh] ) * [Energy]\nRETURN\n\tDIVIDE ( PowerPart, PowerPart + EnergyPart )", "pct0", "Cost", "Share of the bill set by the highest half hours, at the rates of the country on the row.")
# ---- words
m("Headline Power", "\"The plant is near full power for \" & FORMAT ( [Near Hours], \"#,0\" ) & \" hours a year. For \" & FORMAT ( [Low Share], \"0%\" ) & \" of the time it is almost idle\"", "", "Headlines", "Headline of the Power page; follows the slider.")
m("Ref Highest", "FORMAT ( [Highest Time], \"d mmmm yyyy, hh:nn\" )", "", "Card notes", "When the highest half hour started.")
m("Ref Near", "\"At or above \" & FORMAT ( [Near Share Chosen], \"0%\" ) & \" of the highest, on \" & FORMAT ( [Near Days], \"0\" ) & \" days\"", "", "Card notes", "What counts as near full power, and on how many days.")
m("Ref Low", "\"Below \" & Local.Power ( [Low Level] ) & \", \" & Local.Setting ( \"Almost idle, %\" ) & \"% of the highest\"", "", "Card notes", "What counts as almost idle.")
m("Ref Average", "FORMAT ( [Average Share], \"0%\" ) & \" of the highest half hour\"", "", "Card notes", "Average against the highest.")
m("Sub Near", "\"Hours at or above \" & Local.Power ( [Near Level] )", "", "Titles", "Lowest power that counts as near full power.")
ABOVE = "[Limit Chosen] >= [Highest Power]"
m("Headline Limit", f"IF ( {ABOVE}, \"A limit of \" & Local.Power ( [Limit Chosen] ) & \" is above the highest half hour, so nothing changes. Move the slider\", \"A limit of \" & Local.Power ( [Limit Chosen] ) & \" cuts the highest power by \" & FORMAT ( [Cut], \"0%\" ) & \". \" & IF ( [Waiting Share] < Local.Setting ( \"Smallest share named\" ), \"Almost none\", FORMAT ( [Waiting Share], \"0.0%\" ) ) & \" of the energy waits, usually \" & Local.WaitText ( [Usual Wait] ) )", "", "Headlines", "Headline of the Limit page; follows the slider.")
m("Ref With Limit", "Local.Power ( [Highest Power] ) & \" as measured\"", "", "Card notes", "Highest half hour without a limit.")
m("Ref Waiting", "FORMAT ( [Energy Waiting], \"#,0\" ) & \" kWh run later\"", "", "Card notes", "Energy that runs later.")
m("Ref Days", "\"Of \" & FORMAT ( CALCULATE ( DISTINCTCOUNT ( 'Half Hour'[Day] ), REMOVEFILTERS () ), \"0\" ) & \" days\"", "", "Card notes", "Days in the year.")
m("Ref Wait", "IF ( [Longest Wait] = 0, \"Nothing waits\", \"Hours. Longest: \" & Local.WaitText ( [Longest Wait] ) )", "", "Card notes", "Longest wait in words.")
m("Sub Day", "\"kW by half hour on \" & FORMAT ( [Top Day], \"d mmmm yyyy\" )", "", "Titles", "The day on the chart.")
m("Headline Cost", f"\"At these rates, 12 half hours set \" & FORMAT ( [Power Share], \"0%\" ) & \" of the yearly bill. \" & IF ( {ABOVE}, \"This limit saves nothing\", \"A limit of \" & Local.Power ( [Limit Chosen] ) & \" saves \" & FORMAT ( [Saving Share], \"0.0%\" ) )", "", "Headlines", "Headline of the Cost page; follows the three sliders.")
m("Ref Bill", "Local.Ringgit ( [Energy Charge] ) & \" of it for energy\"", "", "Card notes", "Energy part of the bill.")
m("Ref Power Charge", "FORMAT ( [Power Share], \"0%\" ) & \" of the bill, one half hour a month\"", "", "Card notes", "Share of the bill set by the highest half hours.")
m("Ref Saving", "FORMAT ( [Saving Share], \"0.0%\" ) & \" of the bill, limit \" & Local.Power ( [Limit Chosen] )", "", "Card notes", "Saving against the bill.")
m("Ref One kW", "\"The price of \" & FORMAT ( DIVIDE ( [Year of One kW], [Rate per kWh] ), \"#,0\" ) & \" kWh\"", "", "Card notes", "Energy that costs the same as one kW for a year.")
MEASURES = M
