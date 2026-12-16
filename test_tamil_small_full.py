
from pathlib import Path
import whisper
import time

BASE_DIR = Path(__file__).parent

AUDIO_FILE = BASE_DIR / "TamilDataset" / "audio" / "Tamil.wav"

OUTPUT_FILE = (
    BASE_DIR
    / "TamilDataset"
    / "audio"
    / "Tamil_small_full_transcript.txt"
)

print("=" * 55)
print("WHISPER SMALL - FULL TAMIL TRANSCRIPTION")
print("=" * 55)

if not AUDIO_FILE.exists():
    raise FileNotFoundError(f"Audio file not found: {AUDIO_FILE}")

print("\nLoading Whisper Small model...")

start_time = time.time()

model = whisper.load_model("small")

print("Model loaded successfully.")

print("\nStarting Tamil transcription...")

result = model.transcribe(
    str(AUDIO_FILE),
    language="ta",
    task="transcribe",
    fp16=False,
    beam_size=5,
    verbose=True
)

transcription_time = time.time() - start_time

transcript = result["text"].strip()

OUTPUT_FILE.write_text(
    transcript,
    encoding="utf-8"
)

print("\n" + "=" * 55)
print("TRANSCRIPTION COMPLETED")
print("=" * 55)

print(f"\nDetected language: {result['language']}")
print(f"Processing time: {transcription_time:.2f} seconds")
print(f"Transcript characters: {len(transcript)}")
print(f"\nOutput file: {OUTPUT_FILE}")

print("\nTranscript:")
print("-" * 55)
print(transcript)
print("-" * 55)
