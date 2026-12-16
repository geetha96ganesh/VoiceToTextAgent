
import json
from pathlib import Path

file_path = Path("TamilDataset/metadata.jsonl")

print("Checking Tamil transcript encoding...\n")

with open(file_path, "r", encoding="utf-8-sig") as file:
    for line in file:
        record = json.loads(line)

        if record.get("language") in ("Tamil", "ta"):
            print("Segment ID:", record.get("segment_id"))
            print("Speaker:", record.get("speaker_role"))
            print("Start:", record.get("start_time"))
            print("End:", record.get("end_time"))
            print("Tamil Transcript:", record.get("transcript"))
            print("-" * 60)
