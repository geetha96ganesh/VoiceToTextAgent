
import csv
import re
import unicodedata
from pathlib import Path
from jiwer import wer, cer

BASE_DIR = Path(__file__).parent

INPUT_FILE = (
    BASE_DIR /
    "TamilDataset/Extracted/whisper_results_prompt_test.csv"
)

OUTPUT_FILE = (
    BASE_DIR /
    "TamilDataset/Extracted/accuracy_prompt_report.csv"
)

def normalize(text):
    text = unicodedata.normalize("NFC", text or "")
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

results = []

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        reference = normalize(row["reference_transcript"])
        hypothesis = normalize(row["whisper_transcript"])

        if not reference:
            continue

        word_error = wer(reference, hypothesis)
        char_error = cer(reference, hypothesis)

        results.append({
            "segment_id": row["segment_id"],
            "speaker_role": row["speaker_role"],
            "WER": round(word_error, 4),
            "CER": round(char_error, 4),
            "Word_Accuracy_Percentage": round(
                max(0, 1 - word_error) * 100, 2
            )
        })

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    if results:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

if results:
    average_wer = sum(r["WER"] for r in results) / len(results)
    average_cer = sum(r["CER"] for r in results) / len(results)

    print("\n======= ACCURACY REPORT =======")
    print("Total evaluated:", len(results))
    print(f"Average WER: {average_wer:.2%}")
    print(f"Average CER: {average_cer:.2%}")
    print(
        f"Average word accuracy: "
        f"{max(0, 1-average_wer):.2%}"
    )
    print("Report:", OUTPUT_FILE)
else:
    print("No valid reference transcripts found.")
