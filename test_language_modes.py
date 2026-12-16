
import csv
import re
import unicodedata
import whisper
from pathlib import Path
from jiwer import wer, cer

BASE_DIR = Path(__file__).parent
MANIFEST = BASE_DIR / "TamilDataset/Extracted/extraction_manifest.csv"

def normalize(text):
    text = unicodedata.normalize("NFC", text or "")
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def evaluate(name, reference, hypothesis):
    ref = normalize(reference)
    hyp = normalize(hypothesis)

    print(f"\n{name} Accuracy:")
    print(f"WER: {wer(ref, hyp):.2%}")
    print(f"CER: {cer(ref, hyp):.2%}")

# Load SEG-001
with open(MANIFEST, "r", encoding="utf-8-sig") as file:
    records = list(csv.DictReader(file))

record = next(
    (r for r in records if r["segment_id"] == "SEG-001"),
    None
)

if record is None:
    raise ValueError("SEG-001 not found")

audio_path = BASE_DIR / record["audio_file"]

if not audio_path.exists():
    raise FileNotFoundError(audio_path)

reference = record["transcript"]

print("Audio:", audio_path)
print("Reference:", reference)
print("\nLoading Whisper Base...")

model = whisper.load_model("base")

# Test 1: Tamil forced
print("\n========== TEST 1: TAMIL ==========")

result1 = model.transcribe(
    str(audio_path),
    language="ta",
    task="transcribe",
    fp16=False
)

print("Transcript:", result1["text"])
evaluate("TEST 1", reference, result1["text"])

# Test 2: Automatic detection
print("\n========== TEST 2: AUTO ==========")

result2 = model.transcribe(
    str(audio_path),
    language=None,
    task="transcribe",
    fp16=False
)

print("Detected language:", result2["language"])
print("Transcript:", result2["text"])
evaluate("TEST 2", reference, result2["text"])

# Test 3: Mixed Tamil-English prompt
print("\n========== TEST 3: MIXED PROMPT ==========")

result3 = model.transcribe(
    str(audio_path),
    language="ta",
    task="transcribe",
    fp16=False,
    initial_prompt=(
        "என்னோட WiFi work ஆகல. "
        "Airtel Fiber connection, work from home, "
        "meeting, router, internet, power, "
        "green light, red light, Gbps."
    )
)

print("Detected language:", result3["language"])
print("Transcript:", result3["text"])
evaluate("TEST 3", reference, result3["text"])

print("\n========== COMPARISON COMPLETED ==========")
