import csv
from pathlib import Path
import whisper

BASE_DIR = Path(__file__).parent
MANIFEST = BASE_DIR / "TamilDataset/Extracted/extraction_manifest.csv"
OUTPUT = BASE_DIR / "TamilDataset/Extracted/whisper_small_test.csv"

TARGET_SEGMENTS = {"SEG-003", "SEG-004", "SEG-009", "SEG-010"}

print("Loading Whisper Small model...")
model = whisper.load_model("small")
print("Model loaded successfully.")

with open(MANIFEST, "r", encoding="utf-8-sig") as file:
    records = list(csv.DictReader(file))

results = []

prompt = (
    "Tamil and English CRM conversation. WiFi, Airtel Fiber, "
    "internet connection, work from home, meeting, router, "
    "power, green light, red light, Gbps."
)

for record in records:
    if record["segment_id"] not in TARGET_SEGMENTS:
        continue

    audio_path = BASE_DIR / record["audio_file"]

    print(f"\nTranscribing {record['segment_id']}...")

    result = model.transcribe(
        str(audio_path),
        language="ta",
        task="transcribe",
        fp16=False,
        initial_prompt=prompt,
        beam_size=5
    )

    results.append({
        "segment_id": record["segment_id"],
        "speaker_role": record["speaker_role"],
        "reference_transcript": record["transcript"],
        "whisper_transcript": result["text"].strip()
    })

    print("Transcript:", result["text"].strip())

with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "segment_id",
            "speaker_role",
            "reference_transcript",
            "whisper_transcript"
        ]
    )
    writer.writeheader()
    writer.writerows(results)

print("\nSmall model test completed.")
print("Output:", OUTPUT)