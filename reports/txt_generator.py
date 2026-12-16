def render_txt_report(data: dict) -> str:
    lines = [
        "VOICE-TO-TEXT TRANSCRIPTION REPORT",
        "=" * 38,
        f"Report ID: {data['report_id']}",
        f"File name: {data['file_name']}",
        f"Processed at: {data['processed_at']}",
        f"Duration (seconds): {data['duration']:.2f}",
        f"Detected language: {data['language'] or 'Unknown'}",
        f"Language probability: {data['language_probability']:.3f}",
        f"Engine: {data['model']}",
        "",
        "TRANSCRIPT",
        "-" * 38,
    ]
    for segment in data["segments"]:
        lines.append(f"[{segment['start']:.2f}s - {segment['end']:.2f}s] {segment['text']}")
    if data.get("notes"):
        lines += ["", "QUALITY NOTES", "-" * 38]
        lines.extend(f"- {note}" for note in data["notes"])
    return "\n".join(lines) + "\n"

def write_txt_report(data: dict, path):
    from pathlib import Path
    path = Path(path)
    path.write_text(render_txt_report(data), encoding="utf-8")
    return path
