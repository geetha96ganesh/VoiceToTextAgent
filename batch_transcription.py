
import csv
import whisper
from pathlib import Path

BASE_DIR = Path(__file__).parent
MANIFEST = BASE_DIR / "TamilDataset/Extracted/extraction_manifest.csv"
OUTPUT = BASE_DIR / "TamilDataset/Extracted/whisper_results.csv"

print("Loading Whisper Base model...")
model = whisper.load_model("base")

results = []

with open(MANIFEST, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    records = list(reader)

print(f"Total audio clips: {len(records)}")

for index, record in enumerate(records, start=1):

    audio_path = BASE_DIR / record["audio_file"]

    if not audio_path.exists():
        print(f"Missing audio: {audio_path}")
        continue

    print(f"\nProcessing {index}/{len(records)}")
    print("Speaker:", record["speaker_role"])
    print("File:", audio_path.name)

    transcription = model.transcribe(
        str(audio_path),
        language="ta",
        task="transcribe",
        fp16=False
    )

    whisper_text = transcription["text"].strip()

    print("Whisper:", whisper_text)

    results.append({
        "segment_id": record["segment_id"],
        "speaker_role": record["speaker_role"],
        "audio_file": record["audio_file"],
        "reference_transcript": record["transcript"],
        "whisper_transcript": whisper_text
    })

with open(
    OUTPUT,
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    if results:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

print("\n================================")
print("BATCH TRANSCRIPTION COMPLETED")
print("Total processed:", len(results))
print("Report:", OUTPUT)
print("================================")
