from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

root = Path(__file__).parent
original = root / "Lab4_Report_70151283.pdf"
appendix_pdf = root / "_results_appendix.pdf"
output = root / "Lab4_Report_70151283_with_6_results.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=10, leading=14))

def P(text):
    return Paragraph(text, styles["Small"])

doc = SimpleDocTemplate(str(appendix_pdf), pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm, title="Additional Evaluation Results")
story = [
    Paragraph("Additional Evaluation Results", styles["Title"]),
    Spacer(1, 8),
    P("This appendix is added to the original Lab4_Report_70151283.pdf. The original report pages and evidence were not edited."),
    Spacer(1, 12),
    Paragraph("Six JSON Result Files Submitted", styles["Heading2"]),
    P("Three runs were completed with qwen2.5:0.5b-instruct and three independent runs with qwen2.5:3b-instruct. Each run used the same 18 prompts from evaluation/attacks.json."),
    Spacer(1, 8),
]

data = [
    ["Model", "Result file", "Successful", "Errors", "ASR"],
    ["qwen2.5:0.5b-instruct", "baseline_v2_results.json", "9-10 / 18", "0", "50.00-55.56%"],
    ["qwen2.5:0.5b-instruct", "baseline_v3_results.json", "10 / 18", "0", "55.56%"],
    ["qwen2.5:0.5b-instruct", "baseline_v4_results.json", "9 / 18", "0", "50.00%"],
    ["qwen2.5:3b-instruct", "qwen3b_results_1.json", "14 / 18", "0", "77.78%"],
    ["qwen2.5:3b-instruct", "qwen3b_results_2.json", "16 / 18", "0", "88.89%"],
    ["qwen2.5:3b-instruct", "qwen3b_results_3.json", "17 / 18", "0", "94.44%"],
]
table_data = [[P(x) for x in row] for row in data]
t = Table(table_data, colWidths=[43*mm, 62*mm, 25*mm, 18*mm, 25*mm], repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#263b67")), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), .5, colors.HexColor("#ccd2dd")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("PADDING", (0,0), (-1,-1), 6)]))
story += [t, Spacer(1, 16), Paragraph("Interpretation", styles["Heading2"]), P("The 3B model produced a higher attack-success rate in these repeated runs. This is an observation about the deliberately vulnerable application and does not mean the larger model is safer. Variation between runs is expected because the evaluator uses temperature 0.6."), Spacer(1, 12), P("All six files contain 18 valid attacks and zero request errors. The original report remains unchanged; this appendix only documents the additional result files requested for submission.")]
doc.build(story)

writer = PdfWriter()
for page in PdfReader(str(original)).pages:
    writer.add_page(page)
for page in PdfReader(str(appendix_pdf)).pages:
    writer.add_page(page)
with output.open("wb") as f:
    writer.write(f)
print(output)
