
import whisper
from pathlib import Path

print("Loading Whisper Base model...")

model = whisper.load_model("base")

print("Whisper Base loaded successfully!")

audio_file = Path(
    "TamilDataset/Extracted/Customer/SEG-001.wav"
)

if not audio_file.exists():
    raise FileNotFoundError(
        f"Audio file not found: {audio_file}"
    )

print("Processing Tamil customer audio...")

result = model.transcribe(
    str(audio_file),
    language="ta",
    task="transcribe",
    fp16=False
)

print("\n========== TRANSCRIPTION ==========")
print("Language:", result["language"])
print("Tamil Text:", result["text"])
print("===================================")
