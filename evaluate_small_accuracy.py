
import re
import unicodedata
from pathlib import Path
from jiwer import wer, cer

BASE_DIR = Path(__file__).parent

REFERENCE_FILE = (
    BASE_DIR / "TamilDataset" / "audio"
    / "Tamil_reference_transcript.txt"
)

HYPOTHESIS_FILE = (
    BASE_DIR / "TamilDataset" / "audio"
    / "Tamil_small_full_transcript.txt"
)

OUTPUT_FILE = (
    BASE_DIR / "TamilDataset" / "audio"
    / "Tamil_small_accuracy_report.txt"
)


def normalize(text):
    text = unicodedata.normalize("NFC", text or "")
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


print("=" * 50)
print("WHISPER SMALL - FULL TAMIL ACCURACY EVALUATION")
print("=" * 50)

if not REFERENCE_FILE.exists():
    raise FileNotFoundError(REFERENCE_FILE)

if not HYPOTHESIS_FILE.exists():
    raise FileNotFoundError(HYPOTHESIS_FILE)

reference = normalize(
    REFERENCE_FILE.read_text(encoding="utf-8-sig")
)

hypothesis = normalize(
    HYPOTHESIS_FILE.read_text(encoding="utf-8-sig")
)

word_error = wer(reference, hypothesis)
char_error = cer(reference, hypothesis)

word_accuracy = max(0, 1 - word_error) * 100
char_accuracy = max(0, 1 - char_error) * 100

report = f"""
WHISPER SMALL - FULL TAMIL ACCURACY REPORT
==========================================

Reference file: {REFERENCE_FILE.name}
Transcript file: {HYPOTHESIS_FILE.name}

Reference words: {len(reference.split())}
Recognized words: {len(hypothesis.split())}

WER: {word_error:.2%}
CER: {char_error:.2%}

Word accuracy: {word_accuracy:.2f}%
Character accuracy: {char_accuracy:.2f}%
==========================================
"""

print(report)

OUTPUT_FILE.write_text(report, encoding="utf-8")

print("Report saved:", OUTPUT_FILE)
