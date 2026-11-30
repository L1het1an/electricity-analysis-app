"""Build the official Word Software Verification and Validation Plan (SVVP v1.0)."""

from __future__ import annotations

from pathlib import Path
from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from docx.text.paragraph import Paragraph

TEMPLATE_PATH = Path(
    r"E:\2026_TermMaterials\Technical Project\Templates\Software Verification and Validation Plan.docx"
)
PROJECT_ROOT = Path(r"E:\2026_TermMaterials\Technical Project\electricity-analysis-app")
OUTPUT_DOCX = PROJECT_ROOT / "output" / "Software Verification and Validation Plan.docx"
OUTPUT_MD = PROJECT_ROOT / "docs" / "SVVP" / "SVVP_v1.0.md"

NAVY = RGBColor(0x1F, 0x4E, 0x79)
DARK = RGBColor(0x22, 0x22, 0x22)
GREEN = RGBColor(0x13, 0x73, 0x33)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

# Printable width of A4 portrait with 0.98in margins is 6.30in (9072 twips)
COL_WIDTHS_IN: list[float] = [1.05, 1.05, 1.15, 1.45, 0.45, 1.15]

ENV_ITEMS: list[tuple[str, str]] = [
    ("Operating system: ", "Windows 11 (64-bit, Build 10.0.26200)"),
    ("Web server / App runner: ", "Streamlit Local Server 1.67.0"),
    ("Web browser: ", "Google Chrome / Microsoft Edge (latest stable)"),
    (
        "Backend framework & libraries: ",
        "Python 3.15.0b4, Pandas 3.1.1, NumPy 2.5.5, Matplotlib 3.11.2, "
        "Seaborn 0.13.2, Statsmodels 0.15.0, Scikit-learn 1.9.1, Pytest 9.2.0",
    ),
    (
        "Database / Storage system: ",
        "Normalized Relational CSV files (data/processed/: users.csv, households.csv, "
        "user_households.csv, appliances.csv, measurements.csv) ingested from cp1252 raw CSV "
        "(100,000 rows, 500 European smart homes)",
    ),
    ("Client device: ", "Desktop / Laptop PC (1920x1080 display resolution)"),
]

SCENARIOS: list[dict[str, str]] = [
    {
        "id": "AUTH-01",
        "trace": "UC-01 / FR-01",
        "desc": "Valid Admin login",
        "input": "User: admin\nPwd: [valid admin pwd]",
        "actions": "1. Open login page.\n2. Enter Admin creds.\n3. Click Sign in.",
        "expected": "Admin session created; dashboard & Data management tab visible; all 500 homes accessible.",
        "status": "OK",
        "comments": "Passed in test_auth_service.py & test_ui_auth.py (500 homes visible).",
    },
    {
        "id": "AUTH-02",
        "trace": "UC-01 / FR-01",
        "desc": "Valid User login (multi-home)",
        "input": "User: user_multi\nPwd: [valid user pwd]\n(Homes 1, 2, 3)",
        "actions": "1. Enter User creds.\n2. Click Sign in.",
        "expected": "User session created; Data management tab hidden; only Homes 1, 2, 3 visible.",
        "status": "OK",
        "comments": "Passed in test_auth_service.py & test_ui_auth.py (scoped to 3 homes).",
    },
    {
        "id": "AUTH-03",
        "trace": "UC-01 / FR-01",
        "desc": "Invalid password or unknown user",
        "input": "User: admin\nPwd: WrongPass!\n(or unknown user)",
        "actions": "1. Enter invalid creds.\n2. Click Sign in.",
        "expected": "Stay on login form; uniform error 'Invalid username or password'; no session.",
        "status": "OK",
        "comments": "Passed in test_auth_service.py & test_ui_auth.py (uniform error).",
    },
    {
        "id": "AUTH-04",
        "trace": "UC-01 / FR-01",
        "desc": "Empty credentials & Logout",
        "input": "Empty fields; then valid login + Logout",
        "actions": "1. Submit empty form.\n2. Sign in, then click Log out.",
        "expected": "Warning on empty fields; Log out clears session and returns to login.",
        "status": "OK",
        "comments": "Passed in test_auth_service.py & test_ui_auth.py (session cleared).",
    },
    {
        "id": "RBAC-01",
        "trace": "UC-03, UC-04 / NFR-03",
        "desc": "Unauthorized home access blocked",
        "input": "user_multi (Homes 1-3) requesting Home 99",
        "actions": "1. Query service with unauthorized home_id=99.",
        "expected": "PermissionError raised; access refused; zero rows returned.",
        "status": "OK",
        "comments": "Passed in test_auth_service.py & test_analytics.py (batch & single blocked).",
    },
    {
        "id": "DATA-01",
        "trace": "UC-02 / FR-02, NFR-02",
        "desc": "Valid CSV ingestion & raw fidelity",
        "input": "Raw CSV (cp1252, 100,000 rows, 500 homes)",
        "actions": "1. Sign in as Admin.\n2. Trigger ingestion in Data management.",
        "expected": "5 normalized CSVs written (100k / 500 / 10); raw temp, season & size unaltered.",
        "status": "OK",
        "comments": "Passed in test_repository.py & test_ui_admin_data.py (exact raw fidelity).",
    },
    {
        "id": "DATA-02",
        "trace": "UC-02 / FR-02, NFR-03",
        "desc": "Referential integrity & bad CSV rejected",
        "input": "Missing-column CSV; bad path; orphan FK 9999",
        "actions": "1. Load malformed CSV.\n2. Run integrity check.",
        "expected": "Malformed CSV rejected (tables intact); integrity fails on orphan FK.",
        "status": "OK",
        "comments": "Passed in test_repository.py & test_ui_admin_data.py (orphan FK caught).",
    },
    {
        "id": "VIS-01",
        "trace": "UC-03 / FR-03",
        "desc": "Default daily consumption view",
        "input": "Authorized Home 1",
        "actions": "1. Sign in and open Dashboard directly.",
        "expected": "Renders Daily chart by default with labeled axes (Date, kWh) and KPIs.",
        "status": "OK",
        "comments": "Passed in test_analytics.py & live Streamlit UI verification.",
    },
    {
        "id": "VIS-02",
        "trace": "UC-03 / FR-03",
        "desc": "Granularity switch (Monthly / Yearly)",
        "input": "Home 1; Daily -> Monthly -> Yearly",
        "actions": "1. Switch to Monthly.\n2. Switch to Yearly.",
        "expected": "Accurate monthly & yearly totals matching raw measurement sums.",
        "status": "OK",
        "comments": "Passed in test_analytics.py (totals & counts match raw rows).",
    },
    {
        "id": "VIS-03",
        "trace": "UC-04 / FR-04",
        "desc": "Compare up to 5 homes (valid boundary)",
        "input": "Admin selects up to 5 homes [1..5]",
        "actions": "1. Multi-select 5 homes.\n2. Inspect chart.",
        "expected": "Up to 5 curves plotted on shared axes, each in a distinct color.",
        "status": "OK",
        "comments": "Passed in test_analytics.py (distinct color map verified).",
    },
    {
        "id": "VIS-04",
        "trace": "UC-04 / FR-04",
        "desc": "Compare >5 homes (invalid boundary)",
        "input": "Admin tries to select 6 homes [1..6]",
        "actions": "1. Attempt to add a 6th household.",
        "expected": "Hard cap of 5 enforced; 6th household rejected/blocked.",
        "status": "OK",
        "comments": "Passed in test_analytics.py (comparison limit = 5 enforced).",
    },
    {
        "id": "VIS-05",
        "trace": "UC-05 / FR-05",
        "desc": "Global average benchmark overlay",
        "input": "Selected homes + Global Average ON",
        "actions": "1. Enable benchmark toggle.\n2. Switch granularity.",
        "expected": "All-500-home average curve overlays chart and updates per period.",
        "status": "OK",
        "comments": "Passed in test_analytics.py (covers full 500-home population).",
    },
    {
        "id": "VIS-06",
        "trace": "UC-06 / FR-06",
        "desc": "Appliance filtering (Exclude Fridge & Empty)",
        "input": "Uncheck Fridge; then uncheck all 10",
        "actions": "1. Exclude Fridge.\n2. Deselect all appliances.",
        "expected": "Total drops by exact Fridge sum; empty filter warns gracefully.",
        "status": "OK",
        "comments": "Passed in test_analytics.py (10 categories & empty guard verified).",
    },
    {
        "id": "AI-01",
        "trace": "UC-07 / FR-07, NFR-02",
        "desc": "Dual-baseline training & isolated cleaning",
        "input": "Normalized CSVs; Statsmodels OLS + Sklearn HGB",
        "actions": "1. Open AI Prediction.\n2. Check metrics & disk CSV hash.",
        "expected": "In-memory cleaning (33,213 season fixes); weather OLS R2~0 (p=0.528) reported honestly; disk CSV untouched.",
        "status": "OK",
        "comments": "Passed in test_prediction_service.py (OLS R2=0.757, HGB R2=0.746, disk bytes identical).",
    },
    {
        "id": "AI-02",
        "trace": "UC-07 / FR-07",
        "desc": "Valid prediction inference (both models)",
        "input": "25 C, Size 3, Summer, AC vs. Fridge",
        "actions": "1. Enter valid inputs.\n2. Predict with OLS & HGB.",
        "expected": "Positive kWh predictions (AC ~3.50 > Fridge ~0.30) for both models.",
        "status": "OK",
        "comments": "Passed in test_prediction_service.py (OLS & HGB both verified).",
    },
    {
        "id": "AI-03",
        "trace": "UC-07 / FR-07",
        "desc": "Invalid prediction inputs (boundary)",
        "input": "Temp 150/-50 C; Size 0/25; bad season/model",
        "actions": "1. Submit out-of-range inputs.",
        "expected": "ValueError raised / error displayed; invalid inference blocked.",
        "status": "OK",
        "comments": "Passed in test_prediction_service.py (6 boundary cases passed).",
    },
    {
        "id": "AI-04",
        "trace": "UC-07 / Extra Bonus",
        "desc": "Dual-model prediction curve comparison",
        "input": "Home 1 timeline & -10 C to 40 C sweep",
        "actions": "1. View Actual vs. OLS vs. HGB.\n2. View Temp sweep.",
        "expected": "Both curves render non-negative OLS & HGB series; bad params rejected.",
        "status": "OK",
        "comments": "Passed in test_prediction_service.py (timeline & 51-pt sweep passed).",
    },
    {
        "id": "EXP-01",
        "trace": "UC-08 / FR-08 Bonus",
        "desc": "Monthly & Yearly summary report export",
        "input": "Homes [1, 2]; Monthly/Yearly; empty/Weekly",
        "actions": "1. Select homes & period.\n2. Preview & download CSV.",
        "expected": "UTF-8 CSV with total & per-resident kWh; invalid requests rejected.",
        "status": "OK",
        "comments": "Passed in test_export_service.py (exact per-resident math verified).",
    },
    {
        "id": "NFR-01",
        "trace": "UC-03, UC-08 / NFR-01",
        "desc": "Performance benchmark (500 homes)",
        "input": "Full 100,000-row dataset (500 homes)",
        "actions": "1. Measure 500-home export & full test run.",
        "expected": "500-home summary export <= 2.0 s; responsive UI rendering.",
        "status": "OK",
        "comments": "Passed in test_export_service.py (< 2.0 s; all 61 pytests in 12.25 s).",
    },
]


def set_cell_shading(cell, fill_hex: str) -> None:
    """Apply background shading to a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:shd")):
        tc_pr.remove(old)
    tc_pr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_width_twips(cell, width_twips: int) -> None:
    """Force explicit twip width on a table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:tcW")):
        tc_pr.remove(old)
    tc_pr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{width_twips}" w:type="dxa"/>'))


def configure_fixed_table(table, widths_in: list[float], border_color: str = "BFBFBF") -> None:
    """Enforce exact fixed table width, zero indent, crisp borders, and cell padding."""
    widths_twips = [int(round(w * 1440)) for w in widths_in]
    total_twips = sum(widths_twips)

    tbl = table._tbl
    tbl_pr = tbl.tblPr
    for tag in ("w:tblW", "w:tblInd", "w:tblLayout", "w:tblBorders", "w:tblCellMar"):
        for old in tbl_pr.findall(qn(tag)):
            tbl_pr.remove(old)

    tbl_pr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{total_twips}" w:type="dxa"/>'))
    tbl_pr.append(parse_xml(f'<w:tblInd {nsdecls("w")} w:w="0" w:type="dxa"/>'))
    tbl_pr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tbl_pr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
            f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
            f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
            f"</w:tblBorders>"
        )
    )
    tbl_pr.append(
        parse_xml(
            f'<w:tblCellMar {nsdecls("w")}>'
            f'<w:top w:w="55" w:type="dxa"/>'
            f'<w:bottom w:w="55" w:type="dxa"/>'
            f'<w:left w:w="75" w:type="dxa"/>'
            f'<w:right w:w="75" w:type="dxa"/>'
            f"</w:tblCellMar>"
        )
    )

    # Rebuild tblGrid with exact column widths
    for old_grid in tbl.findall(qn("w:tblGrid")):
        tbl.remove(old_grid)
    new_grid = OxmlElement("w:tblGrid")
    for w_t in widths_twips:
        grid_col = OxmlElement("w:gridCol")
        grid_col.set(qn("w:w"), str(w_t))
        new_grid.append(grid_col)
    tbl_pr.addnext(new_grid)


def set_cell_text(
    cell,
    text: str,
    *,
    width_twips: int,
    bold: bool = False,
    color: RGBColor = DARK,
    size_pt: float = 8.0,
    center: bool = False,
) -> None:
    """Write formatted Calibri text into a table cell with exact width."""
    set_cell_width_twips(cell, width_twips)
    cell.text = ""
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.08
    r = p.add_run(text)
    r.bold = bold
    r.font.name = "Calibri"
    r.font.size = Pt(size_pt)
    r.font.color.rgb = color


def set_heading(p, text: str) -> None:
    """Style a major numbered section heading."""
    p.text = ""
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(15)
    r.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True


def set_body(p, text: str, *, bold: bool = False, color: RGBColor = DARK) -> None:
    """Style a regular body paragraph."""
    p.text = ""
    r = p.add_run(text)
    r.bold = bold
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = color
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(5)


def format_env_item(p, label: str, value: str) -> None:
    """Style an environment bullet item preserving List Paragraph style."""
    p.text = ""
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(3)
    rb = p.add_run(label)
    rb.bold = True
    rb.font.name = "Calibri"
    rb.font.size = Pt(10.5)
    rb.font.color.rgb = DARK
    rv = p.add_run(value)
    rv.font.name = "Calibri"
    rv.font.size = Pt(10.5)
    rv.font.color.rgb = DARK


def insert_para_after(ref_p, text: str, *, bold: bool = False, color: RGBColor = DARK) -> Paragraph:
    """Insert a new styled paragraph immediately after ref_p."""
    new_el = OxmlElement("w:p")
    ref_p._p.addnext(new_el)
    new_p = Paragraph(new_el, ref_p._parent)
    set_body(new_p, text, bold=bold, color=color)
    return new_p


def build_docx() -> None:
    """Populate a copy of the official SVVP Word template with verified results."""
    doc = Document(TEMPLATE_PATH)

    # Cover metadata
    doc.paragraphs[7].text = ""
    r_v = doc.paragraphs[7].add_run("Version 1.0 (Final Validation Report)")
    r_v.font.name = "Calibri"
    r_v.font.size = Pt(14)
    r_v.font.color.rgb = NAVY

    doc.paragraphs[8].text = ""
    r_d = doc.paragraphs[8].add_run("Date: 30/11/2026  |  Household Electricity Consumption Analysis")
    r_d.font.name = "Calibri"
    r_d.font.size = Pt(13)
    r_d.font.color.rgb = DARK

    # Section 1: Test Environment
    set_heading(doc.paragraphs[14], "1. Test Environment")
    set_body(
        doc.paragraphs[15],
        "All verification and validation tests were executed in the following controlled environment:",
    )
    for idx, (label, val) in enumerate(ENV_ITEMS):
        format_env_item(doc.paragraphs[16 + idx], label, val)

    # Section 2: Test Scenarios
    set_heading(doc.paragraphs[23], "2. Test Scenarios")
    set_body(
        doc.paragraphs[24],
        "Each atomic test scenario traces directly back to the SRS Use Cases (UC-01 to UC-08) and "
        "Requirements (FR-01 to FR-08, NFR-01 to NFR-03), covering valid, boundary, and invalid/unauthorized "
        "inputs. All 19 validation scenarios (18 planned + 1 extra bonus) were executed via automated pytest "
        "(61 passing checks in 12.25 s) and live Streamlit verification:",
    )
    for p_idx in (28, 27, 26, 25):
        p_el = doc.paragraphs[p_idx]._element
        p_el.getparent().remove(p_el)

    # Populate Table 0 with strict fixed 6.30in total width
    table = doc.tables[0]
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    configure_fixed_table(table, COL_WIDTHS_IN)
    if len(table.rows) > 1:
        table._tbl.remove(table.rows[1]._tr)

    widths_twips = [int(round(w * 1440)) for w in COL_WIDTHS_IN]
    headers = [
        "Scenario\n(ID & Trace)",
        "Input Data",
        "User Actions",
        "Expected Output",
        "OK/\nKO",
        "Comments & Evidence",
    ]
    for ci, h_text in enumerate(headers):
        cell = table.rows[0].cells[ci]
        set_cell_shading(cell, "1F4E79")
        set_cell_text(
            cell,
            h_text,
            width_twips=widths_twips[ci],
            bold=True,
            color=WHITE,
            size_pt=8.5,
            center=(ci == 4),
        )

    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    tr_pr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    for ri, sc in enumerate(SCENARIOS):
        row = table.add_row()
        r_pr = row._tr.get_or_add_trPr()
        r_pr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        fill = "F4F7FA" if ri % 2 == 1 else "FFFFFF"
        values = [
            f"{sc['id']} ({sc['trace']})\n{sc['desc']}",
            sc["input"],
            sc["actions"],
            sc["expected"],
            sc["status"],
            sc["comments"],
        ]
        for ci, val in enumerate(values):
            cell = row.cells[ci]
            set_cell_shading(cell, "E6F4EA" if ci == 4 else fill)
            set_cell_text(
                cell,
                val,
                width_twips=widths_twips[ci],
                bold=(ci == 4),
                color=GREEN if ci == 4 else DARK,
                size_pt=8.0,
                center=(ci == 4),
            )

    p_sec3 = next(p for p in doc.paragraphs if "3. Success metrics" in p.text)
    p_sec4 = next(p for p in doc.paragraphs if "4. Acceptance criteria" in p.text)

    set_heading(p_sec3, "3. Success Metrics")
    p_formula = insert_para_after(
        p_sec3,
        "Success Rate (%) = (Tests Passed (OK) / Total Tests Executed) × 100% = (19 / 19) × 100% = 100.0%",
        bold=True,
        color=NAVY,
    )
    insert_para_after(
        p_formula,
        "Validation Summary: 19 / 19 planned & bonus functional scenarios passed (OK), 0 failed (KO). "
        "Underlying automated test suite: 61 / 61 pytest checks passed in 12.25 s (0 failures, 0 warnings) "
        "covering data ETL/integrity, authentication & RBAC, visualization/filtering, dual-baseline AI "
        "prediction & comparison curves, bonus summary report export, and 500-home performance (< 2.0 s).",
    )

    set_heading(p_sec4, "4. Acceptance Criteria")
    all_ps = list(doc.paragraphs)
    idx4 = next(i for i, p in enumerate(all_ps) if p._p is p_sec4._p)
    set_body(
        all_ps[idx4 + 1],
        "Release acceptance is evaluated against the three standard thresholds defined in the course SVVP guidelines:",
    )
    format_env_item(
        all_ps[idx4 + 2],
        "[X] Unconditional acceptance by the client (100% success rate): ",
        "All 19 validation scenarios passed (OK); zero critical or major defects; ready for final presentation and deployment.",
    )
    format_env_item(
        all_ps[idx4 + 3],
        "[ ] Conditional acceptance by the client (85% – 99% success rate): ",
        "Minor non-critical issues identified with documented workarounds and an agreed fix schedule.",
    )
    format_env_item(
        all_ps[idx4 + 4],
        "[ ] Rejection by the client (< 85% success rate): ",
        "Critical functional failures, RBAC security flaws, or raw-data integrity violations requiring return to development.",
    )
    insert_para_after(
        all_ps[idx4 + 4],
        "Final Validation Decision: UNCONDITIONAL ACCEPTANCE (100.0% pass rate — 19/19 OK, 61/61 pytest passed).",
        bold=True,
        color=GREEN,
    )

    OUTPUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT_DOCX)
    print(f"Saved SVVP Word deliverable: {OUTPUT_DOCX} ({OUTPUT_DOCX.stat().st_size} bytes)")


def build_markdown() -> None:
    """Write the matching SVVP v1.0 Markdown record in docs/SVVP/."""
    lines = [
        "# Software Verification and Validation Plan (SVVP)",
        "",
        "**Version:** 1.0 (Final Validation Report)  ",
        "**Date:** 2026-11-30  ",
        "**Project:** Household Electricity Consumption Analysis Application  ",
        "",
        "---",
        "",
        "## 1. Test Environment",
        "",
    ]
    for label, val in ENV_ITEMS:
        lines.append(f"- **{label.rstrip(': ')}:** {val}")
    lines += [
        "",
        "## 2. Test Scenarios (19 / 19 OK)",
        "",
        "| Test ID | Traceability | Scenario Description | OK / KO | Evidence |",
        "| :--- | :--- | :--- | :---: | :--- |",
    ]
    for sc in SCENARIOS:
        lines.append(
            f"| **{sc['id']}** | `{sc['trace']}` | {sc['desc']} | **`{sc['status']}`** | {sc['comments']} |"
        )
    lines += [
        "",
        "## 3. Success Metrics",
        "",
        "$$\\text{Success Rate (\\%)} = \\frac{19}{19} \\times 100\\% = 100.0\\%$$",
        "",
        "- **Total Scenarios Executed:** 19 (18 planned + 1 Extra Bonus `AI-04`)",
        "- **Passed (`OK`):** 19 | **Failed (`KO`):** 0",
        "- **Automated Pytest Suite:** `61 passed in 12.25s` (0 failures, 0 warnings)",
        "",
        "## 4. Acceptance Criteria",
        "",
        "- [x] **Unconditional Acceptance (`100%`):** All 19 scenarios pass (`OK`), 0 critical/major defects.",
        "- [ ] **Conditional Acceptance (`85% – 99%`)**",
        "- [ ] **Rejection (`< 85%`)**",
        "",
        "**Final Decision:** **UNCONDITIONAL ACCEPTANCE (100.0%)**",
        "",
    ]
    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved SVVP Markdown record: {OUTPUT_MD}")


if __name__ == "__main__":
    build_docx()
    build_markdown()
