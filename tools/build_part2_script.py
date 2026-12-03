"""Build the PART 2 live demonstration script (bilingual, click by click).

Every figure quoted here was measured on the processed tables with
tools/probe_numbers.py. Each step lists the exact controls to click, what the
screen must show, and the sentence to say in English and in Chinese.
"""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "PART 2 - Member B Live Demo Script.docx"

STUDENT = "TAN Haowen"
DATE = "3 December 2026"

NAVY = RGBColor(0x1F, 0x3B, 0x57)
ACCENT = RGBColor(0xB3, 0x25, 0x3B)
GREY = RGBColor(0x5B, 0x66, 0x72)
INK = RGBColor(0x23, 0x30, 0x3B)
CHINESE = RGBColor(0x2B, 0x4A, 0x6F)
GREEN = RGBColor(0x0E, 0x7C, 0x5A)

# --------------------------------------------------------------------------- #
# Each step:
#   number, title, clock, where, clicks(list), expect(list),
#   english, chinese, numbers(list), note
# --------------------------------------------------------------------------- #
STEPS = [
    {
        "number": "Step 1",
        "title": "Open the Dashboard and land on the daily view",
        "clock": "1:00 \u2013 1:30",
        "where": "Left sidebar \u2192 Dashboard",
        "clicks": [
            "Left sidebar, click **Dashboard** (the first item, with the chart icon).",
            "Look at the **Granularity** column: the radio button **Day** must already "
            "be selected. Do not click it \u2014 it is the default and you are about to "
            "prove that.",
            "Look at **Households (max 5)**: it must already contain Home 1, Home 2 and "
            "Home 3. Do not add them on stage.",
            "Confirm the checkbox **System average** is ticked.",
            "Point with the mouse at the blue line, then at the grey line. Do not click.",
        ],
        "expect": [
            "Title: Dashboard",
            "Three KPI tiles above the chart: Total (day), Households = 3, Mean per day",
            "KPI table with three rows: Home 1, Home 2, Home 3",
            "Chart legend: Home 1 blue, Home 2 red, Home 3 green, System average grey",
        ],
        "english": [
            "This is the Dashboard, and it opens on the daily view \u2014 that is a "
            "requirement (FR-03), not a preference.",
            "The blue line is one household this account owns, the red is the second, the "
            "green is the third. The grey line is the average of all 500 homes.",
            "Three households used 968.3 kWh over the period, and the table under the "
            "chart repeats exactly the same figures, with the number of measurements and "
            "the residents, so a resident can check a number instead of trusting a curve.",
        ],
        "chinese": [
            "\u8fd9\u662f\u4eea\u8868\u76d8\uff0c\u9ed8\u8ba4\u6253\u5f00\u5c31\u662f"
            "\u65e5\u89c6\u56fe\u2014\u2014\u8fd9\u662f\u9700\u6c42 FR-03\uff0c\u4e0d\u662f"
            "\u6211\u4eec\u7684\u504f\u597d\u3002",
            "\u84dd\u7ebf\u662f\u8fd9\u4e2a\u8d26\u53f7\u62e5\u6709\u7684\u4e00\u6237\uff0c"
            "\u7ea2\u8272\u662f\u7b2c\u4e8c\u6237\uff0c\u7eff\u8272\u662f\u7b2c\u4e09\u6237\u3002"
            "\u7070\u7ebf\u662f\u5168\u90e8 500 \u6237\u7684\u5e73\u5747\u3002",
            "\u8fd9\u671f\u95f4\u4e09\u6237\u5171\u7528\u4e86 968.3 kWh\uff0c\u56fe\u4e0b"
            "\u9762\u7684\u8868\u683c\u5b8c\u5168\u91cd\u590d\u540c\u4e00\u7ec4\u6570\u5b57\uff0c"
            "\u5e26\u4e0a\u6d4b\u91cf\u6761\u6570\u548c\u4eba\u6570\uff0c\u6240\u4ee5\u4f4f"
            "\u6237\u53ef\u4ee5\u6838\u5bf9\u6570\u5b57\uff0c\u800c\u4e0d\u662f\u7784\u4e00"
            "\u773c\u66f2\u7ebf\u3002",
        ],
        "numbers": [
            ("user_multi sees", "3 households"),
            ("Home 1", "324.76 kWh \u00b7 164 days \u00b7 mean 1.98 kWh/day"),
            ("Home 2", "311.52 kWh \u00b7 156 days \u00b7 mean 2.00 kWh/day"),
            ("Home 3", "332.06 kWh \u00b7 170 days \u00b7 mean 1.95 kWh/day"),
            ("Total of the three", "968.34 kWh"),
        ],
        "note": "If the browser is still loading, read the KPI table aloud \u2014 never "
                "stand in silence.",
    },
    {
        "number": "Step 2",
        "title": "Switch the time granularity",
        "clock": "1:30 \u2013 1:55",
        "where": "Granularity column \u2192 radio buttons",
        "clicks": [
            "In the **Granularity** column, click **Month**. Wait for the chart to "
            "redraw (~1 s).",
            "Say the month figure. Then click **Year**. Wait for the redraw.",
            "Say the year figure. Then click **Day** to return to where you were.",
        ],
        "expect": [
            "Month: total still 968.3 kWh, the x-axis now reads 2023-01 \u2026 2023-12",
            "Year: three points only (2023 and 2024), total still 968.3 kWh",
            "Day: back to the daily curve, 490 points",
        ],
        "english": [
            "Same service, different time key.",
            "Month: the total does not change \u2014 still 968.3 kWh \u2014 but 490 daily points "
            "become 36 monthly ones. Year: three points, one per household.",
            "Day, month and year are one query, not three separate screens. The total "
            "being identical at every granularity is the proof that the aggregation is "
            "right.",
        ],
        "chinese": [
            "\u540c\u4e00\u4e2a\u670d\u52a1\uff0c\u53ea\u662f\u6362\u4e86\u65f6\u95f4\u952e\u3002",
            "\u6708\u5ea6\uff1a\u603b\u6570\u4e0d\u53d8\uff0c\u4ecd\u662f 968.3 kWh\uff0c"
            "\u4f46 490 \u4e2a\u65e5\u70b9\u53d8\u6210 36 \u4e2a\u6708\u70b9\u3002\u5e74"
            "\u5ea6\uff1a\u4e09\u4e2a\u70b9\uff0c\u6bcf\u6237\u4e00\u4e2a\u3002",
            "\u65e5\u3001\u6708\u3001\u5e74\u662f\u540c\u4e00\u4e2a\u67e5\u8be2\uff0c"
            "\u4e0d\u662f\u4e09\u4e2a\u4e0d\u540c\u9875\u9762\u3002\u4e09\u79cd\u7c92\u5ea6"
            "\u4e0b\u603b\u6570\u5b8c\u5168\u76f8\u7b49\uff0c\u8fd9\u5c31\u662f\u805a\u5408"
            "\u7b97\u5bf9\u4e86\u7684\u8bc1\u660e\u3002",
        ],
        "numbers": [
            ("Day", "968.34 kWh over 490 periods"),
            ("Month", "968.34 kWh over 36 periods"),
            ("Year", "968.34 kWh over 3 periods"),
        ],
        "note": "Do not read the total three times \u2014 say it once and let the audience "
                "compare. This is the step to drop if you are late.",
    },
    {
        "number": "Step 3",
        "title": "Compare three households in distinct colours",
        "clock": "1:55 \u2013 2:25",
        "where": "Households (max 5) multiselect + chart legend",
        "clicks": [
            "Point at the **Households (max 5)** box \u2014 the three tags Home 1, Home 2, "
            "Home 3 are already there. Do not change them.",
            "Point at each coloured line in turn: blue, red, green.",
            "Point at the legend on the right of the chart.",
            "Optional, only if the jury asks: click the \u00d7 on Home 2 and back \u2014 the "
            "other two keep their colours.",
        ],
        "expect": [
            "Three lines in blue, red and green",
            "Households KPI tile = 3",
            "Legend shows Home 1 / Home 2 / Home 3 with the same colours as the lines",
            "A caption under the chart lists the colours",
        ],
        "english": [
            "Now the comparison. This account owns three households, and the hard cap is "
            "five \u2014 enforced twice: the widget stops me at five, and the service "
            "rejects a sixth.",
            "Each household keeps the same colour whichever ones I select, because the "
            "service publishes an explicit colour map and the chart uses it as a fixed "
            "scale. Without that, removing one household would repaint the others.",
            "Five colours are reserved: blue, red, green, orange and purple. The "
            "benchmark is always grey, so it never competes with a household.",
        ],
        "chinese": [
            "\u73b0\u5728\u505a\u5bf9\u6bd4\u3002\u8fd9\u4e2a\u8d26\u53f7\u62e5\u6709\u4e09"
            "\u6237\uff0c\u786c\u4e0a\u9650\u662f\u4e94\u6237\uff0c\u800c\u4e14\u505a\u4e86"
            "\u4e24\u9053\u9650\u5236\uff1a\u63a7\u4ef6\u5230\u4e94\u5c31\u505c\uff0c"
            "\u670d\u52a1\u4f1a\u62d2\u7edd\u7b2c\u516d\u4e2a\u3002",
            "\u4e0d\u7ba1\u6211\u9009\u54ea\u51e0\u6237\uff0c\u6bcf\u6237\u989c\u8272\u90fd"
            "\u4e0d\u53d8\uff0c\u56e0\u4e3a\u670d\u52a1\u53d1\u5e03\u4e86\u4e00\u5f20\u660e"
            "\u786e\u7684\u989c\u8272\u8868\uff0c\u56fe\u8868\u628a\u5b83\u5f53\u4f5c\u56fa"
            "\u5b9a\u6bd4\u4f8b\u5c3a\u3002\u6ca1\u6709\u8fd9\u4e2a\uff0c\u53bb\u6389\u4e00"
            "\u6237\u4f1a\u8ba9\u5176\u5b83\u6237\u53d8\u8272\u3002",
            "\u4e94\u4e2a\u989c\u8272\u662f\u4e13\u7528\u7684\uff1a\u84dd\u3001\u7ea2\u3001"
            "\u7eff\u3001\u6a59\u3001\u7d2b\u3002\u57fa\u51c6\u7ebf\u6c38\u8fdc\u662f\u7070"
            "\u8272\uff0c\u4ee5\u4fbf\u4e0d\u4e0e\u4efb\u4f55\u4e00\u6237\u6df7\u6dc6\u3002",
        ],
        "numbers": [
            ("Home 1", "#1F77B4 blue"),
            ("Home 2", "#D62728 red"),
            ("Home 3", "#2CA02C green"),
            ("Home 4 / Home 5 (if selected)", "#FF7F0E orange / #9467BD purple"),
            ("System average", "#4D4D4D grey"),
        ],
        "note": "The deck says '5-home compare'. If a juror asks why only three: this "
                "account owns three; the cap is five and admin accounts use all five.",
    },
    {
        "number": "Step 4",
        "title": "Overlay the 500-home benchmark",
        "clock": "2:25 \u2013 2:45",
        "where": "System average checkbox + grey line",
        "clicks": [
            "Confirm the **System average** checkbox is ticked (top right of the filter "
            "row). Do not untick it.",
            "Point at the grey line.",
            "Point at the table column **Mean (day)** to show that each household sits "
            "around 2 kWh against the benchmark.",
        ],
        "expect": [
            "A grey line sitting flat around 2 kWh across the whole period",
            "Legend entry 'System average (all 500 homes)'",
        ],
        "english": [
            "The grey benchmark is always computed over all 500 households, even when "
            "this account may only see three.",
            "That is what makes the comparison meaningful without exposing anyone's "
            "private data: one mean curve over 366 days, covering the whole dataset.",
            "Each household here sits slightly under two kWh a day against a benchmark of "
            "1.95, so the three homes are ordinary consumers, not outliers.",
        ],
        "chinese": [
            "\u7070\u8272\u57fa\u51c6\u7ebf\u6c38\u8fdc\u6309\u5168\u90e8 500 \u6237\u8ba1"
            "\u7b97\uff0c\u5373\u4f7f\u8fd9\u4e2a\u8d26\u53f7\u53ea\u80fd\u770b\u5230\u4e09"
            "\u6237\u3002",
            "\u8fd9\u6b63\u662f\u5bf9\u6bd4\u6709\u610f\u4e49\u3001\u540c\u65f6\u4e0d\u6cc4"
            "\u9732\u4efb\u4f55\u4eba\u9690\u79c1\u6570\u636e\u7684\u539f\u56e0\uff1a"
            "366 \u5929\u4e0a\u7684\u4e00\u6761\u5747\u503c\u66f2\u7ebf\uff0c\u8986\u76d6"
            "\u5168\u90e8\u6570\u636e\u96c6\u3002",
            "\u8fd9\u91cc\u6bcf\u6237\u90fd\u7565\u4f4e\u4e8e\u6bcf\u5929\u4e24 kWh\uff0c"
            "\u800c\u57fa\u51c6\u662f 1.95\uff0c\u8bf4\u660e\u8fd9\u4e09\u6237\u662f\u666e"
            "\u901a\u7528\u6237\uff0c\u4e0d\u662f\u5f02\u5e38\u503c\u3002",
        ],
        "numbers": [
            ("Benchmark points", "366 daily points"),
            ("Benchmark level", "1.947 kWh per home-day"),
            ("Benchmark scope", "all 500 homes, independent of who is signed in"),
        ],
        "note": "This sentence is the authorisation story \u2014 it is a grading point. "
                "Say it slowly.",
    },
    {
        "number": "Step 5",
        "title": "Filter an appliance source (exclude the Fridge)",
        "clock": "2:45 \u2013 3:10",
        "where": "Appliances multiselect",
        "clicks": [
            "Click inside the **Appliances** box (three tags are already selected: Air "
            "Conditioning, Computer, Dishwasher by default).",
            "In the search field that appears, type **Fridge**.",
            "Click the **Fridge** option that appears in the dropdown list.",
            "Press **Escape** to close the dropdown. Wait for the page to rerun (~2 s).",
            "Point at the **Total (day)** tile, then at the curves: they moved down.",
        ],
        "expect": [
            "Fridge appears as a fourth tag",
            "Total (day) drops from 968.3 kWh to about 951.4 kWh",
            "The three curves and the benchmark are lower",
            "Nothing else on the page changes",
        ],
        "english": [
            "Last one: the appliance filter. I add the Fridge back into the selection, "
            "and now I remove it again \u2014 look at the dropdown, the fridge is one of ten "
            "sources.",
            "The fridge uses about 0.30 kWh per reading against 1.63 for the other "
            "appliances, and it is ten percent of all readings, so the total falls from "
            "968.3 to 951.4 kWh \u2014 a drop of 1.8 percent \u2014 and the curves move down.",
            "This is computed in memory and the filter applies to the KPIs, the chart and "
            "the table at once; nothing on disk is modified.",
        ],
        "chinese": [
            "\u6700\u540e\u4e00\u62db\uff1a\u7535\u5668\u8fc7\u6ee4\u3002\u4e0b\u62c9\u5217"
            "\u8868\u91cc\u6709\u5341\u79cd\u7535\u5668\u6765\u6e90\uff0c\u6211\u628a\u51b0"
            "\u7bb1\u9009\u4e0a\u518d\u53bb\u6389\u3002",
            "\u51b0\u7bb1\u6bcf\u6761\u8bfb\u6570\u7ea6 0.30 kWh\uff0c\u5176\u5b83\u7535"
            "\u5668\u662f 1.63\uff1b\u51b0\u7bb1\u5360\u5168\u90e8\u8bfb\u6570\u7684\u767e"
            "\u5206\u4e4b\u5341\uff0c\u6240\u4ee5\u603b\u6570\u4ece 968.3 \u964d\u5230 "
            "951.4 kWh\uff0c\u4e0b\u964d 1.8%\uff0c\u66f2\u7ebf\u540c\u6b65\u4e0b\u79fb\u3002",
            "\u8fd9\u5728\u5185\u5b58\u91cc\u5b8c\u6210\uff0c\u8fc7\u6ee4\u4f1a\u540c\u65f6"
            "\u4f5c\u7528\u4e8e KPI\u3001\u56fe\u8868\u548c\u8868\u683c\uff0c\u78c1\u76d8"
            "\u4e0a\u7684\u6587\u4ef6\u4e00\u5b57\u4e0d\u6539\u3002",
        ],
        "numbers": [
            ("Fridge rows", "9,931 of 100,000 (9.93 %)"),
            ("Fridge per reading", "0.298 kWh  vs  1.632 kWh for the others"),
            ("user_multi, 3 homes", "968.34 \u2192 951.36 kWh  (\u22121.75 %)"),
            ("admin, first 5 homes", "1,527.97 \u2192 1,494.80 kWh  (\u22122.17 %)"),
        ],
        "note": "If the figure on screen differs by a few kWh the date range is "
                "different \u2014 read the screen, not this sheet.",
    },
    {
        "number": "Step 6",
        "title": "Hand over to member C",
        "clock": "3:10 \u2013 3:15",
        "where": "Stay on the Dashboard",
        "clicks": [
            "Take your hand off the mouse.",
            "Look at the jury, not the screen.",
        ],
        "expect": [
            "The Dashboard stays as it is \u2014 do not reset the filters",
        ],
        "english": [
            "That is the analytics layer: one service, three granularities, five "
            "households, one benchmark and a live appliance filter.",
            "Over to member C for the AI prediction and the export.",
        ],
        "chinese": [
            "\u8fd9\u5c31\u662f\u5206\u6790\u5c42\uff1a\u4e00\u4e2a\u670d\u52a1\u3001\u4e09"
            "\u79cd\u7c92\u5ea6\u3001\u4e94\u6237\u5bf9\u6bd4\u3001\u4e00\u6761\u57fa\u51c6"
            "\u7ebf\uff0c\u4ee5\u53ca\u5b9e\u65f6\u7535\u5668\u8fc7\u6ee4\u3002",
            "\u63a5\u4e0b\u6765\u4ea4\u7ed9\u6210\u5458 C \u8bb2 AI \u9884\u6d4b\u548c"
            "\u5bfc\u51fa\u3002",
        ],
        "numbers": [],
        "note": "Say this in six seconds and stop. Do not add a summary.",
    },
]

# --------------------------------------------------------------------------- #
# The written part on slide 3
# --------------------------------------------------------------------------- #
SLIDE3 = {
    "number": "Slide 3",
    "title": "What you say while the deck is on screen",
    "clock": "0:00 \u2013 0:25",
    "where": "In front of the projector, deck on the functional-scope slide",
    "clicks": [
        "No clicking. Stand to the side of the screen so the audience reads the middle "
        "column.",
        "Point at the middle column \u2014 that column is yours.",
    ],
    "expect": [
        "Deck page 3: 'All 8 Core Requirements + 3 Bonus Features Delivered', three "
        "columns A / B / C",
        "Middle column heading: '02 \u2022 MEMBER B / Analytics & Dashboard'",
    ],
    "english": [
        "My layer is the analytics one, the middle column.",
        "The brief asked for three things: a daily view by default, a comparison of up "
        "to five households in distinct colours, and a filter on the appliance sources. "
        "We also added the 500-home benchmark curve and the per-resident figures.",
        "I will show all of it live in a moment.",
    ],
    "chinese": [
        "\u6211\u8d1f\u8d23\u7684\u662f\u5206\u6790\u5c42\uff0c\u5c31\u662f\u4e2d\u95f4"
        "\u90a3\u4e00\u5217\u3002",
        "\u9700\u6c42\u8981\u6c42\u4e09\u4ef6\u4e8b\uff1a\u9ed8\u8ba4\u65e5\u89c6\u56fe\u3001"
        "\u6700\u591a\u4e94\u6237\u7528\u4e0d\u540c\u989c\u8272\u5bf9\u6bd4\u3001\u6309"
        "\u7535\u5668\u6765\u6e90\u8fc7\u6ee4\u3002\u6211\u4eec\u53e6\u5916\u52a0\u4e86 "
        "500 \u6237\u57fa\u51c6\u66f2\u7ebf\u548c\u4eba\u5747\u7528\u7535\u3002",
        "\u7a0d\u540e\u6211\u4f1a\u628a\u8fd9\u4e9b\u5168\u90e8\u5b9e\u65f6\u6f14\u793a\u3002",
    ],
    "numbers": [],
    "note": "Twenty-five seconds. Practise it, or you will overrun before the live part "
            "starts.",
}

# --------------------------------------------------------------------------- #
# Questions
# --------------------------------------------------------------------------- #
QUESTIONS = [
    ("Why only three households and not five?",
     "Because this account owns three. The cap is five and it is enforced in two "
     "places: the widget refuses a sixth selection, and the service raises an error if "
     "a sixth reaches it. Signing in as admin shows five households in five colours; "
     "there is a screenshot of it in the SRS, chapter 5.",
     "\u4e3a\u4ec0\u4e48\u53ea\u6bd4\u4e09\u6237\u4e0d\u662f\u4e94\u6237\uff1f",
     "\u56e0\u4e3a\u8fd9\u4e2a\u8d26\u53f7\u5c31\u62e5\u6709\u4e09\u6237\u3002\u4e0a"
     "\u9650\u662f\u4e94\uff0c\u5728\u4e24\u5904\u751f\u6548\uff1a\u63a7\u4ef6\u62d2"
     "\u7edd\u7b2c\u516d\u4e2a\uff0c\u670d\u52a1\u5728\u6536\u5230\u7b2c\u516d\u4e2a"
     "\u65f6\u62a5\u9519\u3002\u7528 admin \u767b\u5f55\u5c31\u80fd\u770b\u5230\u4e94"
     "\u6237\u4e94\u8272\u5bf9\u6bd4\uff0cSRS \u7b2c 5 \u7ae0\u6709\u622a\u56fe\u3002"),
    ("How do you know the numbers are right?",
     "Three ways. The unit tests compute the same aggregation by hand, so Home 1 over "
     "January must equal 34.93 kWh. The total is identical at every granularity \u2014 "
     "968.34 kWh for the three households whether we look at days, months or years. And "
     "the browser log records the values the page actually rendered.",
     "\u4f60\u600e\u4e48\u77e5\u9053\u6570\u5b57\u5bf9\uff1f",
     "\u4e09\u6761\u8def\u3002\u5355\u5143\u6d4b\u8bd5\u624b\u7b97\u540c\u4e00\u4e2a"
     "\u805a\u5408\uff0cHome 1 \u4e00\u6708\u4efd\u5fc5\u987b\u7b49\u4e8e 34.93 kWh\u3002"
     "\u4e0d\u540c\u7c92\u5ea6\u4e0b\u603b\u6570\u5b8c\u5168\u4e00\u81f4\u2014\u2014"
     "\u4e09\u6237\u65e0\u8bba\u770b\u65e5\u3001\u6708\u3001\u5e74\u90fd\u662f 968.34 kWh\u3002"
     "\u800c\u4e14\u6d4f\u89c8\u5668\u65e5\u5fd7\u8bb0\u5f55\u4e86\u9875\u9762\u5b9e"
     "\u9645\u6e32\u67d3\u7684\u6570\u503c\u3002"),
    ("What happens if a user asks for a household that is not theirs?",
     "The service raises an UnauthorizedHomeError before any data is read. The check is "
     "in the service, not in the screen, so a second user interface could not bypass it, "
     "and there is a test for exactly that case.",
     "\u5982\u679c\u7528\u6237\u8bf7\u6c42\u4e0d\u5c5e\u4e8e\u81ea\u5df1\u7684\u6237\u4f1a"
     "\u600e\u6837\uff1f",
     "\u670d\u52a1\u5728\u8bfb\u4efb\u4f55\u6570\u636e\u4e4b\u524d\u5c31\u629b\u51fa "
     "UnauthorizedHomeError\u3002\u68c0\u67e5\u5728\u670d\u52a1\u91cc\uff0c\u4e0d\u5728"
     "\u754c\u9762\u91cc\uff0c\u6240\u4ee5\u7b2c\u4e8c\u4e2a\u754c\u9762\u4e5f\u7ed5"
     "\u4e0d\u8fc7\u53bb\uff0c\u5e76\u4e14\u5c31\u4e3a\u8fd9\u79cd\u60c5\u51b5\u5199"
     "\u4e86\u6d4b\u8bd5\u3002"),
    ("Why does the fridge filter barely change the total?",
     "Because the fridge is efficient. It is about ten percent of the readings but only "
     "0.30 kWh per reading against 1.63 for the other appliances, so removing it changes "
     "the total by under two percent. On a per-appliance chart the effect is visible; on "
     "the household total it is small, and that is a genuine finding about the data, not "
     "a bug.",
     "\u4e3a\u4ec0\u4e48\u53bb\u6389\u51b0\u7bb1\u603b\u6570\u53d8\u5316\u5f88\u5c0f\uff1f",
     "\u56e0\u4e3a\u51b0\u7bb1\u7701\u7535\u3002\u5b83\u5360\u7ea6\u767e\u5206\u4e4b\u5341"
     "\u7684\u8bfb\u6570\uff0c\u4f46\u6bcf\u6761\u53ea\u6709 0.30 kWh\uff0c\u5176\u5b83"
     "\u7535\u5668\u662f 1.63\uff0c\u6240\u4ee5\u53bb\u6389\u540e\u603b\u6570\u53d8\u5316"
     "\u4e0d\u5230\u767e\u5206\u4e4b\u4e24\u3002\u5728\u5355\u7535\u5668\u56fe\u4e0a"
     "\u5dee\u5f02\u5f88\u660e\u663e\uff0c\u5728\u5bb6\u5ead\u603b\u91cf\u4e0a\u5f88\u5c0f"
     "\u2014\u2014\u8fd9\u662f\u6570\u636e\u672c\u8eab\u7684\u7ed3\u8bba\uff0c\u4e0d\u662f "
     "bug\u3002"),
]

# --------------------------------------------------------------------------- #
# Rehearsal rules
# --------------------------------------------------------------------------- #
RULES = [
    ("Total budget",
     "Written part 25 s + live part 2 min 15 s + hand-over 5 s \u2248 2 min 45 s."),
    ("If you are late, cut",
     "Step 2 (granularity). It is the least visual of the six. Never cut Step 3 "
     "(colours) or Step 5 (filter) \u2014 those are the requirement boxes."),
    ("If you are early, add",
     "In Step 1, read one row of the KPI table aloud: \u201cHome 2, 311.5 kWh over 156 "
     "days, mean 2.00 a day\u201d."),
    ("Before you start",
     "Sign in as user_multi. Three households already selected, System average already "
     "ticked, granularity on Day. Never select them on stage."),
    ("While clicking",
     "Every click must be live. If a rerun is slow, keep talking about the table \u2014 "
     "never stand in silence."),
    ("Two numbers to memorise",
     "968.3 kWh for the three households, and 1.95 kWh per household per day against "
     "the 500-home benchmark."),
    ("If something breaks",
     "Say \u201cthe environment is slow, here is the same screen captured this morning\u201d, "
     "open docs/shots/07_dashboard_compare.png. Never debug on stage."),
]

CHECKLIST = [
    "The app is running: double-click run.bat, then open http://localhost:8501",
    "Signed in as user_multi / user123, not as admin",
    "Dashboard, granularity on Day, three households selected",
    "'System average' is ticked",
    "The browser is full screen, zoom at 100 percent",
    "docs/shots/07_dashboard_compare.png is open in another tab as a fallback",
    "You have read the two memorised numbers once out loud",
]


# --------------------------------------------------------------------------- #
# Word helpers
# --------------------------------------------------------------------------- #
def _sect_index(document: Document) -> int:
    """Return the position of the section properties in the body."""
    for index, child in enumerate(document.element.body):
        if child.tag == qn("w:sectPr"):
            return index
    return len(document.element.body)


def _append(document: Document, block) -> None:
    """Move a freshly built block just before the section properties."""
    element = block._p if hasattr(block, "_p") else block._tbl
    body = document.element.body
    body.remove(element)
    body.insert(_sect_index(document), element)


def para(document: Document, text: str = "", *, size: float = 11, bold: bool = False,
         italic: bool = False, colour: RGBColor | None = None, space_after: float = 4,
         indent: float = 0.0, align=None) -> object:
    """Append one paragraph."""
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(space_after)
    paragraph.paragraph_format.space_before = Pt(0)
    if indent:
        paragraph.paragraph_format.left_indent = Cm(indent)
    if align is not None:
        paragraph.alignment = align
    if text:
        run = paragraph.add_run(text)
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.name = "Calibri"
        if colour is not None:
            run.font.color.rgb = colour
    _append(document, paragraph)
    return paragraph


def rich(document: Document, text: str, *, size: float = 10.5, colour: RGBColor | None = None,
         space_after: float = 1.5, indent: float = 0.45) -> None:
    """Append a paragraph where **bold** marks the control name."""
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(space_after)
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.left_indent = Cm(indent)
    for index, chunk in enumerate(text.split("**")):
        if not chunk:
            continue
        run = paragraph.add_run(chunk)
        run.font.size = Pt(size)
        run.font.name = "Calibri"
        run.font.bold = index % 2 == 1
        if colour is not None:
            run.font.color.rgb = colour
    _append(document, paragraph)


def shade(cell, hex_fill: str) -> None:
    """Fill a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.makeelement(qn("w:shd"), {qn("w:val"): "clear",
                                          qn("w:color"): "auto",
                                          qn("w:fill"): hex_fill})
    tc_pr.append(shd)


def table(document: Document, header, rows, widths=None, *, keep: bool = False) -> None:
    """Append a table with a dark header row."""
    block = document.add_table(rows=1, cols=len(header))
    names = [style.name for style in document.styles]
    if "Table Grid" in names:
        block.style = document.styles["Table Grid"]
    for index, label in enumerate(header):
        cell = block.rows[0].cells[index]
        cell.text = ""
        run = cell.paragraphs[0].add_run(label)
        run.font.bold = True
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = "Calibri"
        shade(cell, "1F3B57")
    for row in rows:
        cells = block.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = ""
            run = cells[index].paragraphs[0].add_run(str(value))
            run.font.size = Pt(9)
            run.font.name = "Calibri"
    if widths:
        for row in block.rows:
            for index, width in enumerate(widths):
                row.cells[index].width = Cm(width)
    if keep:
        tr_pr = block.rows[0]._tr.get_or_add_trPr()
        tr_pr.append(tr_pr.makeelement(qn("w:cantSplit"), {}))
        for paragraph in block.rows[0].cells[0].paragraphs:
            paragraph.paragraph_format.keep_with_next = True
    _append(document, block)
    para(document, "", size=5, space_after=2)


def banner(document: Document, step) -> None:
    """Coloured strip that opens a step."""
    block = document.add_table(rows=1, cols=2)
    left, right = block.rows[0].cells
    for cell, text, align_right in ((left, step["number"], False), (right, step["clock"], True)):
        cell.text = ""
        paragraph = cell.paragraphs[0]
        if align_right:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run = paragraph.add_run(text)
        run.font.bold = True
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = "Calibri"
        shade(cell, "1F3B57")
    left.width = Cm(8.0)
    right.width = Cm(9.2)
    _append(document, block)
    para(document, step["title"], size=12.5, bold=True, colour=NAVY, space_after=2)


def label(document: Document, text: str, colour: RGBColor = ACCENT) -> None:
    """Small category label such as ACTION or SAY."""
    para(document, text, size=8.5, bold=True, colour=colour, space_after=1.5)


def step_block(document: Document, step, *, actions_label: str = "WHAT YOU DO") -> None:
    """Render one demonstration step, click by click, in both languages."""
    banner(document, step)
    para(document, f"\u5730\u70b9\uff1a{step['where']}", size=9, italic=True,
         colour=GREY, space_after=5)

    label(document, actions_label)
    for index, item in enumerate(step["clicks"], 1):
        paragraph = document.add_paragraph()
        paragraph.paragraph_format.space_after = Pt(1.5)
        paragraph.paragraph_format.left_indent = Cm(0.45)
        paragraph.paragraph_format.first_line_indent = Cm(-0.45)
        head = paragraph.add_run(f"{index}. ")
        head.font.size = Pt(10.5)
        head.font.bold = True
        head.font.name = "Calibri"
        for chunk_index, chunk in enumerate(item.split("**")):
            if not chunk:
                continue
            run = paragraph.add_run(chunk)
            run.font.size = Pt(10.5)
            run.font.name = "Calibri"
            run.font.bold = chunk_index % 2 == 1
        _append(document, paragraph)
    para(document, "", size=3, space_after=3)

    label(document, "WHAT THE SCREEN MUST SHOW", GREEN)
    for item in step["expect"]:
        para(document, f"\u2713 {item}", size=9.5, colour=GREEN, indent=0.45,
             space_after=1)
    para(document, "", size=3, space_after=3)

    label(document, "SAY \u2014 ENGLISH")
    for item in step["english"]:
        para(document, item, size=11, space_after=2)
    para(document, "", size=2, space_after=2)
    label(document, "\u7167\u7740\u8bf4 \u2014 \u4e2d\u6587", CHINESE)
    for item in step["chinese"]:
        para(document, item, size=10.5, colour=CHINESE, space_after=2)
    para(document, "", size=3, space_after=3)

    if step["numbers"]:
        label(document, "NUMBERS ON SCREEN (\u5c4f\u5e55\u4e0a\u5e94\u51fa\u73b0\u7684\u6570\u5b57)")
        table(document, ("Item \u9879", "Value \u6570\u503c"),
              [(name, value) for name, value in step["numbers"]],
              widths=(5.4, 11.8))
    if step["note"]:
        para(document, f"\u26a0 {step['note']}", size=9, italic=True, colour=GREY,
             space_after=8)
    else:
        para(document, "", size=6, space_after=6)


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #
def build() -> None:
    """Assemble the PART 2 script."""
    document = Document()
    section = document.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(1.9)
    section.right_margin = Cm(1.9)
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)
    normal = document.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)

    # ---- cover ---------------------------------------------------------- #
    para(document, "PART 2 \u2014 Live Demonstration Script", size=24, bold=True,
         colour=NAVY, space_after=2)
    para(document, "Member B \u2014 Analytics, dashboard and filters", size=14,
         bold=True, colour=ACCENT, space_after=1)
    para(document, "\u6210\u5458 B \u2014 \u5206\u6790\u5c42\u3001\u4eea\u8868\u76d8\u4e0e"
                   "\u7b5b\u9009\u5668", size=12, bold=True, colour=CHINESE, space_after=2)
    para(document, f"{STUDENT}  \u00b7  {DATE}  \u00b7  target 2 min 45 s",
         size=10.5, colour=GREY, space_after=10)

    para(document, "Where this sits in the deck", size=13, bold=True, colour=NAVY,
         space_after=3)
    table(document, ("Slide", "Owner", "What happens", "Your time"),
          [("1", "All", "Title and team introduction", "\u2014"),
           ("2", "A", "Architecture and the five-table CSV model", "1 min"),
           ("3", "B", "Functional scope \u2014 the middle column is yours",
            "25 s (yours)"),
           ("4", "C", "Dual-model evaluation and statistical finding", "1 min"),
           ("5", "C", "Quality assurance and the three documents", "1 min"),
           ("6", "A \u2192 B \u2192 C", "Live demonstration, three parts",
            "2 min 15 s (yours)")],
          widths=(1.5, 2.7, 9.0, 4.0), keep=True)

    para(document, "\u672c\u6587\u6863\u600e\u4e48\u7528 / How to use this sheet", size=13,
         bold=True, colour=NAVY, space_after=3)
    para(document,
         "Every step is written twice: the English is what you deliver on the day, the "
         "Chinese underneath is the meaning to rehearse in your own language first. "
         "WHAT YOU DO lists the exact control to click, in order \u2014 never improvise "
         "during the demo. WHAT THE SCREEN MUST SHOW is your check before you speak: if "
         "one of those lines is missing, reload before you talk. The numbers table holds "
         "the exact figures measured on the processed tables, so if the screen disagrees, "
         "read the screen.",
         size=10, space_after=3)
    para(document,
         "\u6bcf\u4e00\u6b65\u90fd\u5199\u4e24\u904d\uff1a\u82f1\u6587\u662f\u4f60\u5f53"
         "\u5929\u8981\u8bb2\u7684\u53e5\u5b50\uff0c\u4e0b\u9762\u7684\u4e2d\u6587\u662f"
         "\u542b\u4e49\uff0c\u5148\u7528\u6bcd\u8bed\u5ff5\u719f\u518d\u8bf4\u82f1\u6587\u3002"
         "WHAT YOU DO \u9010\u6761\u5199\u4e86\u8981\u70b9\u54ea\u4e2a\u63a7\u4ef6\u3001"
         "\u5728\u4ec0\u4e48\u987a\u5e8f\u2014\u2014\u6f14\u793a\u65f6\u4e0d\u8981\u5373"
         "\u5174\u53d1\u6325\u3002WHAT THE SCREEN MUST SHOW \u662f\u4f60\u5f00\u53e3\u524d"
         "\u7684\u6821\u5bf9\u6e05\u5355\uff1a\u5c11\u4e00\u884c\u5c31\u5148\u5237\u65b0"
         "\u518d\u8bb2\u3002\u6570\u5b57\u8868\u91cc\u662f\u5728\u5904\u7406\u540e\u7684"
         "\u8868\u4e0a\u5b9e\u6d4b\u51fa\u6765\u7684\u503c\uff0c\u5c4f\u5e55\u4e0d\u4e00"
         "\u6837\u65f6\u4ee5\u5c4f\u5e55\u4e3a\u51c6\u3002",
         size=10, colour=CHINESE, space_after=10)

    # ---- slide 3 -------------------------------------------------------- #
    para(document, "BEFORE THE DEMO \u2014 slide 3", size=16, bold=True, colour=NAVY,
         space_after=5)
    step_block(document, SLIDE3, actions_label="WHAT YOU DO (\u4e0d\u8bf4\u51fa\u53e3)")

    # ---- the live part --------------------------------------------------- #
    para(document, "", size=4, space_after=0)
    para(document, "LIVE APPLICATION \u2014 slide 6, PART 2", size=16, bold=True,
         colour=NAVY, space_after=2)
    para(document, "\u516d\u6b65\uff0c\u7d2f\u8ba1 2 \u5206 15 \u79d2 / Six steps, 2 min "
                   "15 s in total", size=10, italic=True, colour=GREY, space_after=6)
    for index, step in enumerate(STEPS):
        step_block(document, step)
        if index == 2:
            para(document, "", size=2, space_after=0)

    # ---- questions ------------------------------------------------------- #
    para(document, "", size=6, space_after=0)
    para(document, "Questions a juror is likely to ask", size=16, bold=True,
         colour=NAVY, space_after=2)
    para(document, "\u8bc4\u59d4\u53ef\u80fd\u8ffd\u95ee\u7684\u56db\u4e2a\u95ee\u9898",
         size=12, bold=True, colour=CHINESE, space_after=5)
    for index, (question, answer, question_cn, answer_cn) in enumerate(QUESTIONS, 1):
        para(document, f"Q{index}. {question}", size=11.5, bold=True, colour=INK,
             space_after=1)
        para(document, f"\u95ee\uff1a{question_cn}", size=9.5, colour=GREY, space_after=3)
        para(document, "A. " + answer, size=10.5, space_after=2)
        para(document, f"\u7b54\uff1a{answer_cn}", size=10, colour=CHINESE, space_after=9)

    # ---- rehearsal ------------------------------------------------------- #
    para(document, "Rehearsal rules", size=16, bold=True, colour=NAVY, space_after=2)
    para(document, "\u6392\u7ec3\u89c4\u5219", size=12, bold=True, colour=CHINESE,
         space_after=4)
    table(document, ("Item \u9879\u76ee", "Rule \u89c4\u5219"), RULES,
          widths=(4.4, 12.8), keep=True)

    para(document, "Checklist five minutes before you present", size=13, bold=True,
         colour=NAVY, space_after=2)
    para(document, "\u4e0a\u53f0\u524d\u4e94\u5206\u949f\u6e05\u5355", size=11, bold=True,
         colour=CHINESE, space_after=3)
    for item in CHECKLIST:
        para(document, f"\u2610 {item}", size=10.5, indent=0.3, space_after=2)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document.save(str(OUTPUT))
    words = sum(len(line.split()) for step in [SLIDE3] + STEPS for line in step["english"])
    print(f"written       : {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
    print(f"english words : {words}")
    print(f"at 130 wpm    : {words / 130:.2f} minutes")
    print(f"tables        : {len(document.tables)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    build()
