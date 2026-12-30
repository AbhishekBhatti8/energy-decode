"""PDF renderer for Energyy Decode personalised numerology report payloads.

This renderer is intentionally separate from payment and HTTP delivery. Call it
only after the application has verified entitlement to the paid report.
"""
from __future__ import annotations

from io import BytesIO
from typing import Any

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


INK = colors.HexColor("#263238")
MUTED = colors.HexColor("#65736F")
ACCENT = colors.HexColor("#A47B52")
PALE = colors.HexColor("#F5F1EA")


def _safe(value: Any) -> str:
    text = str(value if value is not None else "—")
    return (text.replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def _page_number(canvas, doc):
    canvas.saveState()
    width, _ = A4
    canvas.setStrokeColor(colors.HexColor("#E6E0D7"))
    canvas.line(18 * mm, 15 * mm, width - 18 * mm, 15 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 10 * mm, "ENERGYY DECODE  |  PERSONAL NUMEROLOGY")
    canvas.drawRightString(width - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def render_personalised_report_pdf(payload: dict[str, Any]) -> bytes:
    """Render a report payload into PDF bytes; does not save files or verify payment."""
    report = payload.get("report") or {}
    details = payload.get("personal_details") or {}
    core = payload.get("core_numbers") or {}
    grid = payload.get("lo_shu") or {}
    friendship = payload.get("friendship_analysis") or {}
    mobile = payload.get("mobile_analysis")
    forecast = payload.get("ten_year_forecast") or {}
    if not details.get("full_name") or not details.get("date_of_birth"):
        raise ValueError("Report payload must include the customer's name and date of birth.")
    if len(forecast.get("years", [])) != 10:
        raise ValueError("The paid report PDF requires a ten-year forecast.")

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4, rightMargin=19 * mm, leftMargin=19 * mm,
        topMargin=19 * mm, bottomMargin=22 * mm,
        title="Energyy Decode - Personalised Numerology Report",
        author="Energyy Decode",
    )
    base = getSampleStyleSheet()
    styles = {
        "brand": ParagraphStyle("Brand", parent=base["Normal"], fontName="Helvetica-Bold",
                                fontSize=10, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=8),
        "cover": ParagraphStyle("Cover", parent=base["Title"], fontName="Helvetica-Bold",
                                fontSize=25, leading=31, textColor=INK, alignment=TA_CENTER,
                                spaceAfter=12),
        "sub": ParagraphStyle("Sub", parent=base["Normal"], fontSize=10, leading=15,
                              textColor=MUTED, alignment=TA_CENTER),
        "h1": ParagraphStyle("Section", parent=base["Heading1"], fontName="Helvetica-Bold",
                             fontSize=16, leading=20, textColor=INK, spaceBefore=8, spaceAfter=9),
        "h2": ParagraphStyle("Subsection", parent=base["Heading2"], fontName="Helvetica-Bold",
                             fontSize=11, leading=14, textColor=ACCENT, spaceBefore=8, spaceAfter=5),
        "body": ParagraphStyle("Body", parent=base["BodyText"], fontSize=9, leading=13,
                               textColor=INK, spaceAfter=5),
        "small": ParagraphStyle("Small", parent=base["BodyText"], fontSize=8, leading=11,
                                textColor=MUTED, spaceAfter=4),
        "center": ParagraphStyle("Center", parent=base["BodyText"], fontSize=10, leading=15,
                                 alignment=TA_CENTER, textColor=INK),
    }
    story = []

    def para(text: Any, style: str = "body"):
        story.append(Paragraph(_safe(text), styles[style]))

    def heading(text: str):
        story.append(Paragraph(_safe(text), styles["h1"]))
        story.append(HRFlowable(width="100%", thickness=0.8, color=ACCENT, spaceAfter=8))

    def table(rows, widths=None):
        data = [[Paragraph(_safe(cell), styles["small"]) for cell in row] for row in rows]
        t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), PALE),
            ("TEXTCOLOR", (0, 0), (-1, 0), INK),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#E6E0D7")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(t)
        story.append(Spacer(1, 7))

    # Cover
    story.append(Spacer(1, 35 * mm))
    para("ENERGYY DECODE", "brand")
    para("Personalised<br/>Numerology Report", "cover")
    para("A reflective guide to your numbers and the decade ahead", "sub")
    story.append(Spacer(1, 18 * mm))
    para(details["full_name"], "center")
    para(f"Date of birth: {details['date_of_birth']}", "center")
    para(f"Report generated: {report.get('generated_date', '—')}", "center")
    story.append(Spacer(1, 12 * mm))
    para("Chaldean name analysis • Birth profile • Lo Shu • Mobile numerology • 10-year Personal Year forecast", "sub")
    story.append(PageBreak())

    heading("1. Your core numerology profile")
    table([
        ["Profile", "Value"],
        ["Moolank / Birth Number", core.get("birth_number", "—")],
        ["Bhagyank / Destiny Number", core.get("destiny_number", "—")],
        ["Chaldean name compound", (core.get("name_number") or {}).get("compound_number", "—")],
        ["Chaldean name root", (core.get("name_number") or {}).get("root_number", "—")],
    ], [65 * mm, 95 * mm])
    para("Name letter values: " + ", ".join(map(str, (core.get("name_number") or {}).get("letter_values", []))), "small")

    heading("2. Lo Shu grid")
    layout = grid.get("layout", [[4, 9, 2], [3, 5, 7], [8, 1, 6]])
    counts = grid.get("counts", {})
    grid_rows = [["Position", "Number", "Occurrences"]]
    for r, row in enumerate(layout, start=1):
        for n in row:
            grid_rows.append([str(r), str(n), str(counts.get(str(n), 0))])
    table(grid_rows, [45 * mm, 55 * mm, 60 * mm])
    para("Missing digits: " + (", ".join(map(str, grid.get("missing", []))) or "None"), "body")
    para("Repeated digits: " + (", ".join(f"{k} × {v}" for k, v in grid.get("repeated", {}).items()) or "None"), "body")
    para(f"Zero occurrences in date: {grid.get('zero_count', 0)}", "body")

    heading("3. Number relationships")
    for label in ("birth_number_chart", "destiny_number_chart"):
        chart = friendship.get(label, {})
        title = "Birth number" if label == "birth_number_chart" else "Destiny number"
        para(title, "h2")
        table([
            ["Category", "Numbers"],
            ["Lucky", ", ".join(map(str, chart.get("lucky", []))) or "—"],
            ["Enemy", ", ".join(map(str, chart.get("enemy", []))) or "—"],
            ["Extreme enemy", ", ".join(map(str, chart.get("extreme_enemy", []))) or "—"],
            ["Neutral", ", ".join(map(str, chart.get("neutral", []))) or "—"],
        ], [55 * mm, 105 * mm])
    para("Common lucky numbers: " + ", ".join(map(str, friendship.get("common_lucky_numbers", []))), "body")
    para("Combined enemy / extreme-enemy numbers: " + ", ".join(map(str, friendship.get("combined_enemy_and_extreme_enemy", []))), "body")
    if friendship.get("source_chart_overlaps"):
        para("Source-chart overlap requires careful interpretation: " + str(friendship["source_chart_overlaps"]), "small")

    if mobile:
        heading("4. Mobile number analysis")
        if mobile.get("mode") == "single_number":
            analysis = mobile.get("analysis", {})
            para("Mobile number: " + str(analysis.get("mobile_number", "—")))
            para(f"Compound total: {analysis.get('compound_total', '—')}  |  Root total: {analysis.get('root_total', '—')}")
            pair_rows = [["Adjacent pair", "Class 3 status"]]
            pair_rows += [[p.get("pair", ""), p.get("status", "")] for p in analysis.get("pairs", [])]
            table(pair_rows, [65 * mm, 95 * mm])
            para("Repeated digits: " + str(analysis.get("repeated_digits", [])))
            para("Zero count: " + str(analysis.get("zero_count", 0)))
        elif mobile.get("mode") == "candidate_comparison":
            para("Candidate comparison (ranked order)", "h2")
            rows = [["Rank", "Mobile number", "Root total", "Bad pairs", "Ashubh Yog"]]
            for candidate in mobile.get("candidates", []):
                drawbacks = candidate.get("drawbacks_to_review", {})
                rows.append([
                    str(candidate.get("suggested_order", "")),
                    str(candidate.get("mobile_number", "")),
                    str(candidate.get("root_total", "")),
                    ", ".join(drawbacks.get("class3_bad_pairs", [])) or "None",
                    ", ".join(drawbacks.get("class2_ashubh_yogs", [])) or "None",
                ])
            table(rows, [13 * mm, 42 * mm, 25 * mm, 40 * mm, 40 * mm])
            para("Ranking is a transparent comparison aid, not a guaranteed outcome score.", "small")
        else:
            para("No mobile number was supplied for this report.")

    if payload.get("house_number"):
        heading("5. House number")
        house = payload["house_number"]
        para(f"Compound number: {house.get('compound_number')}  |  Root number: {house.get('root_number')}")

    heading("6. Your 10-year Personal Year forecast")
    para("Method: calendar-year Personal Year. The following are general traditional numerology themes authored for Energyy Decode, not content from the uploaded course PDFs.", "small")
    rows = [["Year", "Personal Year", "Theme"]]
    for item in forecast.get("years", []):
        rows.append([str(item.get("year", "")), str(item.get("personal_year", "")), str(item.get("theme", ""))])
    table(rows, [25 * mm, 35 * mm, 100 * mm])
    for item in forecast.get("years", []):
        para(f"{item.get('year')} — Personal Year {item.get('personal_year')}: {item.get('theme')}", "h2")
        para("Focus: " + ", ".join(item.get("focus", [])))
        para("Watch points: " + ", ".join(item.get("watch_points", [])))
        para("Reflection: " + str(item.get("reflection", "")))

    heading("7. Methodology and limitations")
    for key, value in (payload.get("methodology") or {}).items():
        para(f"{key.replace('_', ' ').title()}: {value}", "small")
    for item in payload.get("limitations", []):
        para("• " + str(item), "small")
    para("This report is based on traditional numerology beliefs and is intended for personal reflection. It is not scientifically validated and does not diagnose or reliably predict health, legal, financial, relationship or other life outcomes.", "body")

    doc.build(story, onFirstPage=_page_number, onLaterPages=_page_number)
    return buffer.getvalue()
