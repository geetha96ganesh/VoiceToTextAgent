
import csv
from pathlib import Path

file_path = Path(
    "TamilDataset/Extracted/whisper_results.csv"
)
Get-ChildItem -Force | Select-Object Name, Mode
with open(file_path, "r", encoding="utf-8-sig") as file:
    records = list(csv.DictReader(file))

for record in records[:3]:

    print("\n" + "=" * 70)
    print("SEGMENT:", record["segment_id"])
    print("SPEAKER:", record["speaker_role"])

    print("\nREFERENCE TRANSCRIPT:")py -3.13 compare_transcripts.py
    print(record["reference_transcript"])

    print("\nWHISPER TRANSCRIPT:")
    print(record["whisper_transcript"])

    print("=" * 70)
