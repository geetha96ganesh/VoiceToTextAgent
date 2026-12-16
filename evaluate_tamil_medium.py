
from pathlib import Path
from jiwer import wer, cer
import re

print("\n=== TAMIL TRANSCRIPTION ACCURACY EVALUATION ===")

# Reference transcript
reference_path = Path(input(
    "Enter reference transcript path: "
).strip().strip('"'))

# Whisper Medium transcript
medium_path = Path(input(
    "Enter Whisper Medium transcript path: "
).strip().strip('"'))

if not reference_path.exists():
    raise FileNotFoundError(f"Reference file not found: {reference_path}")

if not medium_path.exists():
    raise FileNotFoundError(f"Medium transcript not found: {medium_path}")


def clean_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


reference = clean_text(
    reference_path.read_text(encoding="utf-8")
)

medium = clean_text(
    medium_path.read_text(encoding="utf-8")
)

if not reference or not medium:
    raise ValueError("Reference or hypothesis transcript is empty.")

# Calculate accuracy
medium_wer = wer(reference, medium)
medium_cer = cer(reference, medium)

word_accuracy = max(0, 1 - medium_wer) * 100
character_accuracy = max(0, 1 - medium_cer) * 100

print("\n========== WHISPER MEDIUM RESULTS ==========")
print(f"WER: {medium_wer * 100:.2f}%")
print(f"CER: {medium_cer * 100:.2f}%")
print(f"Word Accuracy: {word_accuracy:.2f}%")
print(f"Character Accuracy: {character_accuracy:.2f}%")

# Save evaluation report
report_path = medium_path.parent / "Tamil_medium_accuracy_report.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write("TAMIL TRANSCRIPTION ACCURACY REPORT\n")
    file.write("=" * 45 + "\n")
    file.write(f"Reference: {reference_path}\n")
    file.write(f"Medium transcript: {medium_path}\n\n")
    file.write(f"WER: {medium_wer * 100:.2f}%\n")
    file.write(f"CER: {medium_cer * 100:.2f}%\n")
    file.write(f"Word Accuracy: {word_accuracy:.2f}%\n")
    file.write(f"Character Accuracy: {character_accuracy:.2f}%\n")

print("\nReport saved:")
print(report_path)

print("\n=== EVALUATION COMPLETED ===")
