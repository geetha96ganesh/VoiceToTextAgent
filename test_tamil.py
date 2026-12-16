
from fpdf import FPDF

text = "வணக்கம்! உங்கள் பெயர் என்ன?"

print("Tamil text:", text)
print("Unicode values:", [hex(ord(c)) for c in text])

pdf = FPDF()
pdf.add_page()

pdf.add_font(
    "Tamil",
    fname="assets/fonts/NotoSansTamil-Regular.ttf"
)

pdf.set_font("Tamil", size=18)

pdf.set_text_shaping(
    use_shaping_engine=True,
    direction="ltr",
    script="taml",
    language="tam"
)

pdf.multi_cell(0, 15, text)
pdf.output("outputs/tamil_utf8_test.pdf")

print("PDF generated successfully.")
