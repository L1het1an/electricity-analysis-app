"""Build the PART 2 (member B) live demonstration script.

Every figure quoted in this document was measured on the processed tables with
tools/probe_numbers.py, so the presenter can read the numbers with confidence.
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

# --------------------------------------------------------------------------- #
# The script: (step title, clock, action, english, chinese, numbers, risk)
# --------------------------------------------------------------------------- #
STEPS = [
    (
        "Step 1 \u2014 the default daily view",
        "1:00 \u2013 1:30",
        "You are already signed in as user_multi, on the Dashboard. Point at the "
        "Granularity control, then at the chart.",
        "This is the Dashboard. It opens on the daily view, because the brief requires "
        "it \u2014 FR-03. The blue line is a household this account owns. The grey line is "
        "the average of all 500 homes. Right here, the three households together used "
        "968.3 kWh over the period, and the table below repeats the same figures.",
        "\u8fd9\u662f\u4eea\u8868\u76d8\uff0c\u9ed8\u8ba4\u65e5\u89c6\u56fe\uff0c\u9700\u6c42"
        "\u6587\u6863 FR-03 \u5c31\u8fd9\u4e48\u8981\u6c42\u7684\u3002\u84dd\u7ebf\u662f"
        "\u8fd9\u4e2a\u8d26\u53f7\u62e5\u6709\u7684\u6237\uff0c\u7070\u7ebf\u662f\u5168\u90e8 "
        "500 \u6237\u7684\u5e73\u5747\u3002\u8fd9\u91cc\u4e09\u6237\u5408\u8ba1\u7528\u4e86 "
        "968.3 kWh\uff0c\u4e0b\u9762\u7684\u8868\u683c\u91cd\u590d\u4e86\u540c\u4e00\u7ec4"
        "\u6570\u5b57\u3002",
        ["user_multi sees 3 households", "Home 1: 324.76 kWh / 164 days / mean 1.98",
         "Home 2: 311.52 kWh / 156 days / mean 2.00",
         "Home 3: 332.06 kWh / 170 days / mean 1.95",
         "Total across the three: 968.34 kWh"],
        "If the browser is slow, keep talking about the table instead of waiting "
        "silently.",
    ),
    (
        "Step 2 \u2014 switching the granularity",
        "1:30 \u2013 1:55",
        "Click Month, wait for the chart, then click Year, then come back to Day.",
        "Same service, different time key. Month: the total does not change \u2014 still "
        "968.3 kWh \u2014 but there are 36 points instead of 490. Year: three points, one per "
        "household. Day, month and year are one query, not three separate screens.",
        "\u540c\u4e00\u4e2a\u670d\u52a1\uff0c\u6362\u4e00\u4e2a\u65f6\u95f4\u952e\u3002"
        "\u6708\u5ea6\uff1a\u603b\u6570\u4e0d\u53d8\uff0c\u4ecd\u662f 968.3 kWh\uff0c"
        "\u4f46 490 \u4e2a\u70b9\u53d8\u6210 36 \u4e2a\u3002\u5e74\u5ea6\uff1a\u4e09"
        "\u4e2a\u70b9\uff0c\u6bcf\u6237\u4e00\u4e2a\u3002\u65e5\u3001\u6708\u3001\u5e74"
        "\u5c31\u662f\u4e00\u4e2a\u67e5\u8be2\uff0c\u4e0d\u662f\u4e09\u4e2a\u4e0d\u540c"
        "\u9875\u9762\u3002",
        ["Day: 968.34 kWh over 490 periods",
         "Month: 968.34 kWh over 36 periods",
         "Year: 968.34 kWh over 3 periods",
         "The total is identical \u2014 that is the proof that the aggregation is correct"],
        "Do not read the total three times; say it once and let the audience compare.",
    ),
    (
        "Step 3 \u2014 comparing households in distinct colours",
        "1:55 \u2013 2:25",
        "The three households are already selected. Point at each colour, then at the "
        "legend.",
        "Now the comparison. This account owns three households, and the hard cap is "
        "five \u2014 enforced twice: the widget stops me at five, and the service rejects a "
        "sixth. Each household keeps the same colour whichever ones I select, because "
        "the service publishes an explicit colour map and the chart uses it as a fixed "
        "scale. Without that, filtering one household out would repaint the others.",
        "\u73b0\u5728\u505a\u5bf9\u6bd4\u3002\u8fd9\u4e2a\u8d26\u53f7\u62e5\u6709\u4e09"
        "\u6237\uff0c\u786c\u4e0a\u9650\u662f\u4e94\u6237\uff0c\u505a\u4e86\u4e24\u9053"
        "\u9650\u5236\uff1a\u63a7\u4ef6\u5230\u4e94\u5c31\u505c\uff0c\u670d\u52a1\u62d2"
        "\u7edd\u7b2c\u516d\u4e2a\u3002\u4e0d\u7ba1\u6211\u9009\u54ea\u51e0\u6237\uff0c"
        "\u6bcf\u6237\u989c\u8272\u90fd\u4e0d\u53d8\uff0c\u56e0\u4e3a\u670d\u52a1\u53d1"
        "\u5e03\u4e86\u4e00\u5f20\u660e\u786e\u7684\u989c\u8272\u8868\uff0c\u56fe\u8868"
        "\u628a\u5b83\u5f53\u4f5c\u56fa\u5b9a\u6bd4\u4f8b\u5c3a\u3002\u6ca1\u6709\u8fd9"
        "\u4e2a\uff0c\u53bb\u6389\u4e00\u6237\u4f1a\u8ba9\u5176\u5b83\u6237\u53d8\u8272\u3002",
        ["Colour map: Home 1 blue #1F77B4, Home 2 red #D62728, Home 3 green #2CA02C",
         "Home 4 orange #FF7F0E, Home 5 purple #9467BD",
         "System average: grey #4D4D4D",
         "Cap = 5, enforced in the widget and in the service"],
        "If a juror asks why only three, answer: this account owns three; the cap is "
        "five, and admin accounts can compare five.",
    ),
    (
        "Step 4 \u2014 the benchmark curve",
        "2:25 \u2013 2:45",
        "Confirm that 'System average' is ticked, and point at the grey line.",
        "The grey benchmark is always computed over all 500 households, even when this "
        "account may only see three. That is what makes the comparison meaningful "
        "without exposing anyone's private data. It is one mean curve over 366 days, "
        "covering the whole dataset.",
        "\u7070\u8272\u57fa\u51c6\u7ebf\u6c38\u8fdc\u6309\u5168\u90e8 500 \u6237\u7b97\uff0c"
        "\u5373\u4f7f\u8fd9\u4e2a\u8d26\u53f7\u53ea\u80fd\u770b\u4e09\u6237\u3002\u8fd9"
        "\u6837\u5bf9\u6bd4\u624d\u6709\u610f\u4e49\uff0c\u53c8\u4e0d\u6cc4\u9732\u4efb"
        "\u4f55\u4eba\u7684\u9690\u79c1\u6570\u636e\u3002\u5b83\u662f 366 \u5929\u4e0a"
        "\u7684\u4e00\u6761\u5e73\u5747\u66f2\u7ebf\uff0c\u8986\u76d6\u5168\u90e8\u6570"
        "\u636e\u96c6\u3002",
        ["366 daily points", "Mean per home-day: 1.947 kWh",
         "The benchmark never depends on who is signed in"],
        "This sentence is the authorisation story \u2014 say it clearly, it is a grading "
        "point.",
    ),
    (
        "Step 5 \u2014 appliance filtering",
        "2:45 \u2013 3:10",
        "Open the Appliances multiselect, type 'Fridge', click it to remove it, and let "
        "the page rerun.",
        "Last one: the appliance filter. I remove the Fridge. The fridge uses about "
        "0.30 kWh per reading against 1.63 for the other appliances, and it is ten "
        "percent of all readings, so the total drops from 968.3 to 951.4 kWh \u2014 a fall "
        "of 1.8 percent \u2014 and the curves move down. This runs in memory: nothing on "
        "disk is modified.",
        "\u6700\u540e\u4e00\u62db\uff1a\u7535\u5668\u8fc7\u6ee4\u3002\u6211\u53bb\u6389"
        "\u51b0\u7bb1\u3002\u51b0\u7bb1\u6bcf\u6761\u8bfb\u6570\u7ea6 0.30 kWh\uff0c"
        "\u5176\u5b83\u7535\u5668\u662f 1.63\uff0c\u800c\u4e14\u51b0\u7bb1\u5360\u5168"
        "\u90e8\u8bfb\u6570\u7684\u767e\u5206\u4e4b\u5341\uff0c\u6240\u4ee5\u603b\u6570"
        "\u4ece 968.3 \u964d\u5230 951.4 kWh\uff0c\u4e0b\u964d 1.8%\uff0c\u66f2\u7ebf"
        "\u4e0b\u79fb\u3002\u8fd9\u5728\u5185\u5b58\u91cc\u7b97\uff0c\u78c1\u76d8\u6587"
        "\u4ef6\u4e0d\u52a8\u3002",
        ["Fridge: 9,931 rows of 100,000 (9.93 %)",
         "Fridge: 0.298 kWh per reading  vs  1.632 for the others",
         "user_multi 3 homes: 968.34 \u2192 951.36 kWh (\u22121.75 %)",
         "admin 5 homes: 1527.97 \u2192 1494.80 kWh (\u22122.17 %)"],
        "If the number on screen differs slightly, read what is on screen, not this "
        "sheet \u2014 the date range may be different.",
    ),
    (
        "Step 6 \u2014 hand over to member C",
        "3:10 \u2013 3:15",
        "Leave the dashboard as it is. Keep your hand off the mouse.",
        "That is the analytics layer: one service, three granularities, five "
        "households, one benchmark and a live appliance filter. Over to member C for "
        "the AI prediction and the export.",
        "\u8fd9\u5c31\u662f\u5206\u6790\u5c42\uff1a\u4e00\u4e2a\u670d\u52a1\u3001\u4e09"
        "\u79cd\u7c92\u5ea6\u3001\u4e94\u6237\u5bf9\u6bd4\u3001\u4e00\u6761\u57fa\u51c6"
        "\u7ebf\uff0c\u4ee5\u53ca\u5b9e\u65f6\u7535\u5668\u8fc7\u6ee4\u3002\u63a5\u4e0b"
        "\u6765\u4ea4\u7ed9\u6210\u5458 C \u8bb2 AI \u9884\u6d4b\u548c\u5bfc\u51fa\u3002",
        [], "Say this in six seconds and stop. Do not add a summary.",
    ),
]

# --------------------------------------------------------------------------- #
# Slide 3 delivery (the written part before the live demo)
# --------------------------------------------------------------------------- #
SLIDE3 = (
    "Slide 3 \u2014 what you say when the deck is on screen",
    "0:00 \u2013 0:25",
    "Stand to the side of the screen. Do not read the slide; the audience can read.",
    "My layer is the analytics one. The brief asked for three things: a daily view by "
    "default, a comparison of up to five households in distinct colours, and a filter "
    "on the appliance sources. We also added the benchmark curve and the per-resident "
    "figures. I will show all of it live in a moment.",
    "\u6211\u8d1f\u8d23\u7684\u662f\u5206\u6790\u5c42\u3002\u9700\u6c42\u8981\u6c42\u4e09"
    "\u4ef6\u4e8b\uff1a\u9ed8\u8ba4\u65e5\u89c6\u56fe\u3001\u6700\u591a\u4e94\u6237"
    "\u7528\u4e0d\u540c\u989c\u8272\u5bf9\u6bd4\u3001\u6309\u7535\u5668\u6765\u6e90\u8fc7"
    "\u6ee4\u3002\u6211\u4eec\u53e6\u5916\u52a0\u4e86\u57fa\u51c6\u66f2\u7ebf\u548c\u4eba"
    "\u5747\u7528\u7535\u3002\u7a0d\u540e\u6211\u4f1a\u5168\u90e8\u5b9e\u65f6\u6f14\u793a\u3002",
    ["8 core requirements + 3 bonus features are delivered",
     "Your three: temporal views, 5-home compare, benchmark + filter"],
    "This is 25 seconds. Practise it so you do not overrun before the live part.",
)

# --------------------------------------------------------------------------- #
# Questions
# --------------------------------------------------------------------------- #
QUESTIONS = [
    ("Why only three households and not five?",
     "Because this account owns three. The cap is five and it is enforced in two "
     "places: the widget refuses a sixth selection, and the service raises an error if "
     "a sixth reaches it. Signing in as admin shows the five-colour comparison.",
     "There is a screenshot of the five-household comparison in the SRS, chapter 5.",
     "\u4e3a\u4ec0\u4e48\u53ea\u6bd4\u4e09\u6237\u4e0d\u662f\u4e94\u6237\uff1f",
     "\u56e0\u4e3a\u8fd9\u4e2a\u8d26\u53f7\u5c31\u62e5\u6709\u4e09\u6237\u3002\u4e0a"
     "\u9650\u662f\u4e94\uff0c\u5728\u4e24\u5904\u751f\u6548\uff1a\u63a7\u4ef6\u62d2"
     "\u7edd\u7b2c\u516d\u4e2a\uff0c\u670d\u52a1\u5728\u6536\u5230\u7b2c\u516d\u4e2a"
     "\u65f6\u62a5\u9519\u3002\u7528 admin \u767b\u5f55\u5c31\u80fd\u770b\u5230\u4e94"
     "\u8272\u5bf9\u6bd4\uff0cSRS \u7b2c 5 \u7ae0\u6709\u622a\u56fe\u3002"),
    ("How do you know the numbers are right?",
     "Three ways. The unit tests compute the same aggregation by hand, so Home 1 over "
     "January must equal 34.93 kWh. The total is identical at every granularity \u2014 "
     "968.34 kWh for the three households whether we look at days, months or years. And "
     "the browser log records the values the page actually rendered.",
     "That last point is the one to stress: the identity of the total is a much stronger "
     "check than any single figure.",
     "\u4f60\u600e\u4e48\u77e5\u9053\u6570\u5b57\u5bf9\uff1f",
     "\u4e09\u6761\u8def\u3002\u5355\u5143\u6d4b\u8bd5\u624b\u7b97\u540c\u4e00\u4e2a"
     "\u805a\u5408\uff0cHome 1 \u4e00\u6708\u4efd\u5fc5\u987b\u7b49\u4e8e 34.93 kWh\u3002"
     "\u4e0d\u540c\u7c92\u5ea6\u4e0b\u603b\u6570\u5b8c\u5168\u4e00\u81f4\u2014\u2014"
     "\u4e09\u6237\u65e0\u8bba\u770b\u65e5\u3001\u6708\u3001\u5e74\u90fd\u662f 968.34 kWh\u3002"
     "\u800c\u4e14\u6d4f\u89c8\u5668\u65e5\u5fd7\u8bb0\u5f55\u4e86\u9875\u9762\u5b9e"
     "\u9645\u6e32\u67d3\u7684\u6570\u503c\u3002"),
    ("What happens if a user asks for a household that is not theirs?",
     "The service raises an UnauthorizedHomeError before any data is read. The check is "
     "in the service, not in the screen, so a second user interface could not bypass it. "
     "There is a test for exactly that case.",
     "This is the answer that shows you understand where security belongs.",
     "\u5982\u679c\u7528\u6237\u8bf7\u6c42\u4e0d\u5c5e\u4e8e\u81ea\u5df1\u7684\u6237\u4f1a"
     "\u600e\u6837\uff1f",
     "\u670d\u52a1\u5728\u8bfb\u4efb\u4f55\u6570\u636e\u4e4b\u524d\u5c31\u629b\u51fa "
     "UnauthorizedHomeError\u3002\u68c0\u67e5\u5728\u670d\u52a1\u91cc\uff0c\u4e0d\u5728"
     "\u754c\u9762\u91cc\uff0c\u6240\u4ee5\u7b2c\u4e8c\u4e2a\u754c\u9762\u4e5f\u7ed5"
     "\u4e0d\u8fc7\u53bb\u3002\u6211\u4eec\u5c31\u4e3a\u8fd9\u79cd\u60c5\u51b5\u5199\u4e86"
     "\u6d4b\u8bd5\u3002"),
    ("Why does the fridge filter barely change the total?",
     "Because the fridge is efficient. It is about ten percent of the readings but only "
     "0.30 kWh per reading against 1.63 for the other appliances, so removing it changes "
     "the total by under two percent. On the per-appliance chart the difference is "
     "visible; on the household total it is small \u2014 and that is a genuine finding "
     "about the data, not a bug.",
     "Admitting the modest effect is more convincing than pretending it is dramatic.",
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
     "Written part 25 s + live part 2 min 15 s + hand-over 5 s = about 2 min 45 s. "
     "The whole team target is under 5 minutes for the spoken part."),
    ("What to cut when running late",
     "Drop Step 2 (granularity). It is the least visual of the six. Never drop Step 3 "
     "(colours) or Step 5 (filter) \u2014 those are the requirement boxes."),
    ("What to add when running early",
     "Expand Step 1: read one row of the KPI table aloud \u2014 \u201cHome 2: 311.5 kWh over "
     "156 days, mean 2.00 a day\u201d."),
    ("Before you start",
     "Sign in as user_multi. Confirm the three households are already selected and "
     "'System average' is ticked. Do not select them on stage."),
    ("During the demo",
     "Every click must be live. If a rerun is slow, keep talking about the table \u2014 "
     "never stand in silence."),
    ("Two numbers to memorise",
     "968.3 kWh across the three households, and 2.00 kWh per household per day "
     "against a 500-home benchmark."),
    ("If something breaks",
     "Say \u201cthe environment is slow, here is the same screen captured this morning\u201d "
     "and open docs/shots/07_dashboard_compare.png. Never debug on stage."),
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
         indent: float = 0.0) -> object:
    """Append one paragraph."""
    paragraph = document.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(space_after)
    paragraph.paragraph_format.space_before = Pt(0)
    if indent:
        paragraph.paragraph_format.left_indent = Cm(indent)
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


def shade(cell, hex_fill: str) -> None:
    """Fill a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.makeelement(qn("w:shd"), {qn("w:val"): "clear",
                                          qn("w:color"): "auto",
                                          qn("w:fill"): hex_fill})
    tc_pr.append(shd)


def table(document: Document, header, rows, widths=None, *, keep: bool = False) -> None:
    """Append a table with a dark header row, optionally kept off a page break."""
    block = document.add_table(rows=1, cols=len(header))
    block.style = document.styles["Table Grid"] if "Table Grid" in [
        style.name for style in document.styles] else None
    for index, label in enumerate(header):
        cell = block.rows[0].cells[index]
        cell.text = ""
        run = cell.paragraphs[0].add_run(label)
        run.font.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = "Calibri"
        shade(cell, "1F3B57")
    for row in rows:
        cells = block.add_row().cells
        for index, value in enumerate(row):
            cells[index].text = ""
            run = cells[index].paragraphs[0].add_run(str(value))
            run.font.size = Pt(9.5)
            run.font.name = "Calibri"
    if widths:
        for row in block.rows:
            for index, width in enumerate(widths):
                row.cells[index].width = Cm(width)
    if keep:
        rows_element = block.rows[0]._tr
        tr_pr = rows_element.get_or_add_trPr()
        tr_pr.append(tr_pr.makeelement(qn("w:cantSplit"), {}))
        for paragraph in block.rows[0].cells[0].paragraphs:
            paragraph.paragraph_format.keep_with_next = True
    _append(document, block)
    para(document, "", size=5, space_after=2)


def step_block(document: Document, step) -> None:
    """Render one demonstration step with its script and its numbers."""
    title, clock, action, english, chinese, numbers, risk = step
    para(document, f"{title}", size=13, bold=True, colour=NAVY, space_after=1)
    para(document, f"clock {clock}", size=9.5, italic=True, colour=GREY, space_after=4)

    para(document, "ACTION", size=8.5, bold=True, colour=ACCENT, space_after=1)
    para(document, action, size=10, italic=True, colour=GREY, space_after=5)

    para(document, "SAY \u2014 English", size=8.5, bold=True, colour=ACCENT, space_after=1)
    para(document, english, size=11.5, space_after=3)
    para(document, "\u4e2d\u6587\uff1a" + chinese, size=10, colour=CHINESE, space_after=5)

    if numbers:
        para(document, "NUMBERS ON SCREEN", size=8.5, bold=True, colour=ACCENT,
             space_after=2)
        for item in numbers:
            para(document, "\u2022 " + item, size=9.5, indent=0.35, space_after=1)
        para(document, "", size=4, space_after=3)

    if risk:
        para(document, f"[{risk}]", size=9, italic=True, colour=GREY, space_after=10)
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
         bold=True, colour=ACCENT, space_after=2)
    para(document, f"{STUDENT}  \u00b7  {DATE}  \u00b7  target 2 min 45 s",
         size=10.5, colour=GREY, space_after=10)

    para(document, "Where this sits in the deck", size=13, bold=True, colour=NAVY,
         space_after=3)
    table(document, ("Slide", "Owner", "What happens", "Your time"),
          [("1", "All", "Title and team introduction", "\u2014"),
           ("2", "A", "Architecture and the five-table CSV model", "1 min"),
           ("3", "All", "Functional scope, three columns", "25 s (yours)"),
           ("4", "C", "Dual-model evaluation and statistical finding", "1 min"),
           ("5", "C", "Quality assurance and the three documents", "1 min"),
           ("6", "A \u2192 B \u2192 C", "Live demonstration, three parts",
            "2 min 15 s (yours)")],
          widths=(1.6, 2.6, 8.2, 4.0))

    para(document, "How to read this sheet", size=13, bold=True, colour=NAVY,
         space_after=3)
    para(document,
         "ACTION is what you do with the mouse and is never spoken. SAY \u2014 English is "
         "the sentence to deliver; the Chinese line underneath is the meaning, so you can "
         "rehearse the idea in your own language first. NUMBERS ON SCREEN lists the exact "
         "figures the page will show: they were measured on the processed tables, so if "
         "the screen disagrees with this sheet, read the screen. The grey bracketed note "
         "is a stage direction.",
         space_after=10)

    # ---- slide 3 -------------------------------------------------------- #
    para(document, "BEFORE THE DEMO \u2014 slide 3", size=16, bold=True, colour=NAVY,
         space_after=5)
    step_block(document, SLIDE3)

    # ---- the live part --------------------------------------------------- #
    para(document, "\u2500" * 62, size=8, colour=GREY, space_after=4)
    para(document, "LIVE APPLICATION \u2014 slide 6, PART 2", size=16, bold=True,
         colour=NAVY, space_after=5)
    for step in STEPS:
        step_block(document, step)

    # ---- questions ------------------------------------------------------- #
    para(document, "Questions a juror is likely to ask", size=16, bold=True,
         colour=NAVY, space_after=5)
    for index, (question, answer, extra, question_cn, answer_cn) in enumerate(
            QUESTIONS, 1):
        para(document, f"Q{index}. {question}", size=11.5, bold=True, colour=INK,
             space_after=1)
        para(document, "\u95ee\uff1a" + question_cn, size=9.5, colour=GREY, space_after=3)
        para(document, "A. " + answer, size=10.5, space_after=2)
        para(document, "\u7b54\uff1a" + answer_cn, size=10, colour=CHINESE, space_after=2)
        para(document, f"[{extra}]", size=9, italic=True, colour=GREY, space_after=10)

    # ---- rehearsal ------------------------------------------------------- #
    para(document, "", size=1, space_after=0)
    para(document, "Rehearsal rules", size=16, bold=True, colour=NAVY, space_after=5)
    table(document, ("Item", "Rule"), RULES, widths=(4.4, 12.8), keep=True)

    para(document, "", size=8, space_after=6)
    para(document, "Checklist five minutes before you present", size=13, bold=True,
         colour=NAVY, space_after=3)
    for item in [
        "\u2610 The app is running: double-click run.bat, then open http://localhost:8501",
        "\u2610 Signed in as user_multi / user123, not as admin",
        "\u2610 Dashboard, granularity on Day, three households selected",
        "\u2610 'System average' is ticked",
        "\u2610 The browser is in full screen, zoom at 100 percent",
        "\u2610 docs/shots/07_dashboard_compare.png is open in another tab as a fallback",
        "\u2610 You have read the two memorised numbers once out loud",
    ]:
        para(document, item, size=10.5, indent=0.3, space_after=2)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document.save(str(OUTPUT))
    english_words = len(SLIDE3[3].split()) + sum(len(step[3].split()) for step in STEPS)
    print(f"written : {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
    print(f"english words : {english_words}")
    print(f"at 130 wpm    : {english_words / 130:.2f} minutes")
    print(f"tables        : {len(document.tables)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    build()
