
import json
import wave
import csv
from pathlib import Pathpy -3.13 extract_audio.py

# Project folders
BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "TamilDataset"
METADATA_FILE = DATASET_DIR / "metadata.jsonl"
OUTPUT_DIR = DATASET_DIR / "Extracted"

# Convert HH:MM:SS.mmm to seconds
def time_to_seconds(time_value):
    hours, minutes, seconds = time_value.split(":")
    return (
        int(hours) * 3600
        + int(minutes) * 60
        + float(seconds)
    )

# Load Tamil metadata
records = []

with open(METADATA_FILE, "r", encoding="utf-8-sig") as file:
    for line in file:
        if not line.strip():
            continue

        record = json.loads(line)

        if record.get("language") in ("Tamil", "ta"):
            records.append(record)

print(f"Total Tamil segments found: {len(records)}")

# Prepare output folders
customer_dir = OUTPUT_DIR / "Customer"
agent_dir = OUTPUT_DIR / "Agent"

customer_dir.mkdir(parents=True, exist_ok=True)
agent_dir.mkdir(parents=True, exist_ok=True)

manifest = []

# Extract individual audio segments
for record in records:

    segment_id = record["segment_id"]
    speaker_role = record.get("speaker_role", "")
    audio_file = record["audio_file"]

    start_seconds = time_to_seconds(record["start_time"])
    end_seconds = time_to_seconds(record["end_time"])

    source_audio = DATASET_DIR / audio_file

    if not source_audio.exists():
        print(f"Audio not found: {source_audio}")
        continue

    # Identify speaker
    role = speaker_role.casefold()

    if role.startswith("customer"):
        output_folder = customer_dir
    elif role.startswith("agent"):
        output_folder = agent_dir
    else:
        print(f"Unknown speaker role: {speaker_role}")
        continue

    output_file = output_folder / f"{segment_id}.wav"

    # Read original WAV and extract segment
    with wave.open(str(source_audio), "rb") as source:

        sample_rate = source.getframerate()
        total_frames = source.getnframes()

        start_frame = round(start_seconds * sample_rate)
        end_frame = round(end_seconds * sample_rate)

        if start_frame < 0 or end_frame > total_frames:
            print(f"Invalid timestamps: {segment_id}")
            continue

        if end_frame <= start_frame:
            print(f"Invalid duration: {segment_id}")
            continue

        source.setpos(start_frame)
        audio_frames = source.readframes(
            end_frame - start_frame
        )

        # Write extracted WAV
        with wave.open(str(output_file), "wb") as output:
            output.setparams(source.getparams())
            output.writeframes(audio_frames)

    manifest.append({
        "segment_id": segment_id,
        "speaker_role": speaker_role,
        "audio_file": str(output_file.relative_to(BASE_DIR)),
        "start_time": record["start_time"],
        "end_time": record["end_time"],
        "transcript": record.get("transcript", "")
    })

    print(f"Extracted: {output_file.name} | {speaker_role}")

# Save extraction details
manifest_file = OUTPUT_DIR / "extraction_manifest.csv"

with open(manifest_file, "w", newline="", encoding="utf-8-sig") as file:
    if manifest:
        writer = csv.DictWriter(
            file,
            fieldnames=manifest[0].keys()
        )
        writer.writeheader()
        writer.writerows(manifest)

print("\nAudio extraction completed!")
print(f"Total extracted: {len(manifest)}")
print(f"Customer clips: {len(list(customer_dir.glob('*.wav')))}")
print(f"Agent clips: {len(list(agent_dir.glob('*.wav')))}")
print(f"Output folder: {OUTPUT_DIR}")
