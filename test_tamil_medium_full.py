
from pathlib import Path
from faster_whisper import WhisperModel
import time

print("\n=== FULL TAMIL AUDIO TEST - WHISPER MEDIUM ===")

# Select original Tamil audio
audio_input = input("Enter full path of Tamil.wav: ").strip().strip('"')
audio_path = Path(audio_input)

if not audio_path.exists():
    raise FileNotFoundError(f"Audio file not found: {audio_path}")

print(f"\nAudio file: {audio_path}")

print("\nLoading Whisper Medium model...")
start_time = time.time()

model = WhisperModel(
    "medium",
    device="cpu",
    compute_type="int8"
)

print(f"Model loaded in {time.time() - start_time:.2f} seconds")

print("\nTranscribing complete Tamil audio...")
transcription_start = time.time()

segments, info = model.transcribe(
    str(audio_path),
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
print("Audio duration:", info.duration)

print("\nTRANSCRIPT:")
print("-" * 60)

count = 0
transcript_parts = []

for segment in segments:
    count += 1
    text = segment.text.strip()
    transcript_parts.append(text)

    print(
        f"[{segment.start:.2f}s - {segment.end:.2f}s] "
        f"{text}"
    )

full_transcript = " ".join(transcript_parts)

print("-" * 60)
print("\nTotal segments:", count)
print("Transcription time:", f"{time.time() - transcription_start:.2f} seconds")

# Save transcript to text file
output_path = audio_path.parent / "Tamil_medium_full_transcript.txt"

with open(output_path, "w", encoding="utf-8") as file:
    file.write("WHISPER MEDIUM - FULL TAMIL TRANSCRIPTION\n")
    file.write("=" * 60 + "\n\n")
    file.write(full_transcript)

print("\nTranscript saved to:")
print(output_path)

print("\n=== TEST COMPLETED ===")
