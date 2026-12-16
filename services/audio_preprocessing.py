"""Audio preprocessing helpers.

faster-whisper uses PyAV to decode common audio/video formats. This module
provides optional FFmpeg conversion for files that need normalization.
"""
from pathlib import Path
import subprocess

def convert_to_wav(source: str, destination: str, sample_rate: int = 16000):
    command = [
        "ffmpeg", "-y", "-i", str(source), "-vn",
        "-ac", "1", "-ar", str(sample_rate), "-c:a", "pcm_s16le", str(destination)
    ]
    completed = subprocess.run(command, capture_output=True, text=True)
    if completed.returncode != 0:
        raise RuntimeError(f"FFmpeg conversion failed: {completed.stderr[-1500:]}")
    return str(destination)

def get_audio_duration(source: str):
    """Return duration using PyAV; raises a useful error if media cannot be read."""
    import av
    with av.open(str(source)) as container:
        if container.duration is not None:
            return float(container.duration / av.time_base)
        audio_streams = [s for s in container.streams if s.type == "audio"]
        if audio_streams and audio_streams[0].duration is not None:
            stream = audio_streams[0]
            return float(stream.duration * stream.time_base)
    return 0.0
