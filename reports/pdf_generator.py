
from pathlib import Path
from fpdf import FPDF

BASE_DIR = Path(__file__).resolve().parents[1]

FONT_PATH = BASE_DIR / "assets" / "fonts" / "NotoSansTamil-Regular.ttf"


def contains_tamil(text):
    return any("\u0B80" <= char <= "\u0BFF" for char in str(text))


def write_pdf_report(data: dict, path):

    if not FONT_PATH.exists():
        raise FileNotFoundError(f"Tamil font not found: {FONT_PATH}")

    path = Path(path)

    if not path.is_absolute():
        path = BASE_DIR / path

    path.parent.mkdir(parents=True, exist_ok=True)

    pdf = FPDF(format="A4")
    pdf.set_margins(18, 18, 18)
    pdf.set_auto_page_break(auto=True, margin=18)

    pdf.add_font("Tamil", fname=str(FONT_PATH))
    pdf.add_page()

    segments = data.get("segments", [])
    notes = data.get("notes", [])

    has_tamil = any(
        contains_tamil(segment.get("text", ""))
        for segment in segments
    ) or any(contains_tamil(note) for note in notes)

    if has_tamil:
        pdf.set_text_shaping(
            use_shaping_engine=True,
            direction="ltr",
            script="taml",
            language="tam"
        )

    # Report title
    pdf.set_font("Helvetica", size=17)
    pdf.cell(
        0, 14,
        "Voice-to-Text Transcription Report",
        align="C",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.ln(8)

    # Metadata
    metadata = [
        ("Report ID", data.get("report_id", "")),
        ("File name", data.get("file_name", "")),
        ("Processed at", data.get("processed_at", "")),
        ("Duration", f'{float(data.get("duration") or 0):.2f} seconds'),
        ("Detected language", data.get("language") or "Unknown"),
        ("Language probability", f'{float(data.get("language_probability") or 0):.3f}'),
        ("Engine", data.get("model", "")),
    ]

    for label, value in metadata:
        pdf.set_font("Helvetica", size=9)
        pdf.set_fill_color(232, 238, 245)

        pdf.cell(42, 9, str(label), border=1, fill=True)
        pdf.cell(
            132, 9, str(value),
            border=1,
            new_x="LMARGIN",
            new_y="NEXT"
        )

    pdf.ln(10)

    # Transcript heading
    pdf.set_font("Helvetica", size=13)
    pdf.cell(
        0, 10, "Transcript",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.ln(2)

    # Multilingual transcript
    for segment in segments:
        start = float(segment.get("start", 0))
        end = float(segment.get("end", 0))
        text = str(segment.get("text", ""))

        if contains_tamil(text):
            pdf.set_font("Tamil", size=10)
        else:
            pdf.set_font("Helvetica", size=10)

        timestamp = f"[{start:.2f}s - {end:.2f}s] "

        pdf.multi_cell(0, 8, timestamp + text)
        pdf.ln(2)

    # Quality notes
    if notes:
        pdf.ln(5)

        pdf.set_font("Helvetica", size=13)
        pdf.cell(
            0, 10, "Quality notes",
            new_x="LMARGIN",
            new_y="NEXT"
        )

        for note in notes:
            note = str(note)

            if contains_tamil(note):
                pdf.set_font("Tamil", size=10)
            else:
                pdf.set_font("Helvetica", size=10)

            pdf.multi_cell(0, 8, "- " + note)

    pdf.output(str(path))

    return path
