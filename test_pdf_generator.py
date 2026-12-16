
from reports.pdf_generator import write_pdf_report

sample_data = {
    "report_id": "VTA-TEST-002",
    "file_name": "tamil_test.mp3",
    "processed_at": "2026-12-08 21:30:00",
    "duration": 15.5,
    "language": "ta",
    "language_probability": 0.98,
    "model": "faster-whisper/small",
    "segments": [
        {
            "start": 0.0,
            "end": 5.0,
            "text": "வணக்கம்! உங்கள் பெயர் என்ன?"
        },
        {
            "start": 5.0,
            "end": 10.0,
            "text": "என் பெயர் கீதா. நான் நலமாக இருக்கிறேன்."
        },
        {
            "start": 10.0,
            "end": 15.5,
            "text": "உங்களுக்கு எப்படி உதவ முடியும்?"
        }
    ],
    "notes": [
        "Tamil PDF rendering test completed."
    ]
}

output = "outputs/tamil_final_test.pdf"

write_pdf_report(sample_data, output)

print("SUCCESS: PDF report generated!")
print("File:", output)
