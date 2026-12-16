
import csv
import wave
from pathlib import Path
from array import array
import math

BASE_DIR = Path(__file__).parent
MANIFEST = BASE_DIR / "TamilDataset/Extracted/extraction_manifest.csv"

TARGET_SEGMENTS = {"SEG-003", "SEG-004", "SEG-009", "SEG-010"}

with open(MANIFEST, "r", encoding="utf-8-sig") as file:
    records = list(csv.DictReader(file))

for record in records:
    if record["segment_id"] not in TARGET_SEGMENTS:
        continue

    audio_path = BASE_DIR / record["audio_file"]

    print("\n================================")
    print("Segment:", record["segment_id"])
    print("Speaker:", record["speaker_role"])
    print("File:", audio_path.name)

    if not audio_path.exists():
        print("ERROR: Audio file not found")
        continue

    try:
        with wave.open(str(audio_path), "rb") as audio:
            channels = audio.getnchannels()
            sample_rate = audio.getframerate()
            frames = audio.getnframes()
            sample_width = audio.getsampwidth()
            duration = frames / sample_rate

            raw = audio.readframes(frames)

            print("Duration:", round(duration, 2), "seconds")
            print("Sample rate:", sample_rate, "Hz")
            print("Channels:", channels)
            print("Sample width:", sample_width, "bytes")

            if sample_width == 2:
                samples = array("h")
                samples.frombytes(raw)

                if samples:
                    if samples.itemsize == 2:
                        peak = max(abs(x) for x in samples)
                        rms = math.sqrt(
                            sum(x * x for x in samples) / len(samples)
                        )

                        print("Peak level:", peak)
                        print("RMS level:", round(rms, 2))

    except Exception as error:
        print("Audio inspection error:", error)

print("\n========== INSPECTION COMPLETED ==========")
