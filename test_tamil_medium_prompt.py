
from pathlib import Path
import whisper
import time

BASE_DIR = Path(__file__).parent

AUDIO_FILE = (
    BASE_DIR / "TamilDataset" / "audio" / "Tamil.wav"
)

OUTPUT_FILE = (
    BASE_DIR / "TamilDataset" / "audio"
    / "Tamil_medium_prompt_full_transcript.txt"
)

PROMPT = (
    "தமிழ் மற்றும் ஆங்கிலம் கலந்த வாடிக்கையாளர் சேவை உரையாடல். "
    "வாடிக்கையாளர், இணைய இணைப்பு, WiFi, Airtel Fiber, "
    "internet connection, router, modem, broadband, "
    "work from home, meeting, power, green light, "
    "red light, Gbps, customer, agent, service request, "
    "technical support, troubleshooting."
)

print("=" * 55)
print("WHISPER MEDIUM - TAMIL CRM PROMPT TEST")
print("=" * 55)

if not AUDIO_FILE.exists():
    raise FileNotFoundError(
        f"Audio file not found: {AUDIO_FILE}"
    )

print("\nLoading Whisper Medium model...")
start_time = time.time()

model = whisper.load_model("medium")

print("Model loaded successfully.")
print("\nStarting transcription with initial prompt...")

result = model.transcribe(
    str(AUDIO_FILE),
    language="ta",
    task="transcribe",
    fp16=False,
    beam_size=5,
    initial_prompt=PROMPT,
    verbose=True
)

processing_time = time.time() - start_time

transcript = result["text"].strip()

OUTPUT_FILE.write_text(
    transcript,
    encoding="utf-8"
)

print("\n" + "=" * 55)
print("PROMPT TRANSCRIPTION COMPLETED")
print("=" * 55)

print(f"\nDetected language: {result['language']}")
print(f"Processing time: {processing_time:.2f} seconds")
print(f"Transcript characters: {len(transcript)}")
print(f"\nOutput file: {OUTPUT_FILE}")

print("\nTranscript:")
print("-" * 55)
print(transcript)
print("-" * 55)
