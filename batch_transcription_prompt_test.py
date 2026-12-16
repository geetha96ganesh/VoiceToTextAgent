
import csv
import whisper
from pathlib import Path

BASE_DIR = Path(__file__).parent

MANIFEST = BASE_DIR / "TamilDataset/Extracted/extraction_manifest.csv"
OUTPUT = BASE_DIR / "TamilDataset/Extracted/whisper_results_prompt_test.csv"

# Load Whisper Base
print("Loading Whisper Base model...")
model = whisper.load_model("base")

# Domain vocabulary only; do not include complete sample sentences.
CRM_PROMPT = (
    "Tamil and English CRM conversation. "
    "WiFi, Airtel Fiber, internet connection, "
    "work from home, meeting, router, power, "
    "green light, red light, Gbps, account number, "
    "registered mobile, plan, per month."
)

with open(MANIFEST, "r", encoding="utf-8-sig") as file:
    records = list(csv.DictReader(file))

results = []

print("Total audio clips:", len(records))

for index, record in enumerate(records, start=1):
    audio_path = BASE_DIR / record["audio_file"]

    if not audio_path.exists():
        print("Missing audio:", audio_path)
        continue

    print(f"\nProcessing {index}/{len(records)}")
    print("Segment:", record["segment_id"])
    print("Speaker:", record["speaker_role"])

    try:
        transcription = model.transcribe(
            str(audio_path),
            language="ta",
            task="transcribe",
            fp16=False,
            initial_prompt=CRM_PROMPT
        )

        whisper_text = transcription["text"].strip()

        print("Transcript:", whisper_text)

        results.append({
            "segment_id": record["segment_id"],
            "speaker_role": record["speaker_role"],
            "audio_file": record["audio_file"],
            "reference_transcript": record["transcript"],
            "whisper_transcript": whisper_text
        })

    except Exception as error:
        print("ERROR:", error)

with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as file:
    if results:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

print("\n========== BATCH TEST COMPLETED ==========")
print("Successfully processed:", len(results))
print("Report:", OUTPUT)
