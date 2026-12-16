
from pathlib import Path
import subprocess

from faster_whisper import WhisperModel


print("\n=== TAMIL AUDIO GAP DIAGNOSTIC ===")

# Select original audio file
audio_input = input("Enter full path of Tamil.wav: ").strip().strip('"')
source = Path(audio_input)

if not source.exists():
    raise FileNotFoundError(f"Audio file not found: {source}")

# Create isolated 22-52 second audio
clip = source.parent / "Tamil_gap_22_52.wav"

command = [
    "ffmpeg",
    "-y",
    "-ss", "22",
    "-i", str(source),
    "-t", "30",
    "-vn",
    "-ac", "1",
    "-ar", "16000",
    "-c:a", "pcm_s16le",
    str(clip)
]

subprocess.run(command, check=True)

print(f"\nIsolated audio created: {clip}")
print("\nLoading Whisper Medium model...")

model = WhisperModel(
    "medium",
    device="cpu",
    compute_type="int8"
)

print("\nTranscribing isolated Tamil audio...")




segments, info = model.transcribe(
    str(clip),
    language="ta",
    task="transcribe",
    beam_size=5,
    vad_filter=False,
    condition_on_previous_text=False,
    word_timestamps=False,
    no_speech_threshold=None
)

print("\n========== RESULTS ==========")
print("Detected language:", info.language)
print("Language probability:", info.language_probability)

print("\nTRANSCRIPT:")

count = 0

for segment in segments:
    count += 1

    # Convert timestamps back to original audio time
    start = segment.start + 22
    end = segment.end + 22

    print(
        f"[{start:.2f}s - {end:.2f}s] "
        f"{segment.text.strip()}"
    )

print("\nTotal segments:", count)
print("\n=== TEST COMPLETED ===")
