
from functools import lru_cache

from faster_whisper import WhisperModel
import langid
import re


@lru_cache(maxsize=3)
def load_model(model_size: str = "small", compute_type: str = "int8"):
    """Load and cache the local CPU Whisper model."""
    return WhisperModel(
        model_size,
        device="cpu",
        compute_type=compute_type
    )


def detect_language_from_transcript(
    text,
    whisper_language,
    whisper_probability
):
    """
    Detect language using Whisper first.
    Use transcript-based verification when confidence is low.
    """

    text = (text or "").strip()

    if not text:
        return whisper_language, "whisper_no_transcript"

    # Detect Tamil script directly.
    if re.search(r"[\u0B80-\u0BFF]", text):
        return "ta", "tamil_script_detection"

    # Detect Hindi script directly.
    if re.search(r"[\u0900-\u097F]", text):
        return "hi", "hindi_script_detection"

    # Trust Whisper when confidence is sufficient.
    if whisper_probability >= 0.60:
        return whisper_language, "whisper"

    # Avoid unreliable classification of very short text.
    alphabetic_chars = len(re.findall(r"[^\W\d_]", text, re.UNICODE))

    if alphabetic_chars < 15:
        return whisper_language, "whisper_low_confidence"

    try:
        fallback_language, fallback_score = langid.classify(text)

        if fallback_language:
            return fallback_language, "langid_fallback"

    except Exception as error:
        print(f"Language fallback error: {error}")

    return whisper_language, "whisper_low_confidence"


def transcribe_audio(
    audio_path: str,
    model_size="small",
    compute_type="int8",
    language=None
):
    model = load_model(model_size, compute_type)

    segments_iter, info = model.transcribe(
        audio_path,
        language=language,
        task="transcribe",
        beam_size=5,
        vad_filter=False,
        word_timestamps=False,
        condition_on_previous_text=False
    )

    segments = []

    for segment in segments_iter:
        text = (segment.text or "").strip()

        if text:
            segments.append({
                "start": float(segment.start),
                "end": float(segment.end),
                "text": text
            })

    whisper_language = getattr(info, "language", None)

    whisper_probability = float(
        getattr(info, "language_probability", 0.0) or 0.0
    )

    full_transcript = " ".join(
        segment["text"] for segment in segments
    )

    if language:
        final_language = language
        detection_method = "manual_language"

    else:
        final_language, detection_method = (
            detect_language_from_transcript(
                full_transcript,
                whisper_language,
                whisper_probability
            )
        )

    return {
        "language": final_language,
        "whisper_language": whisper_language,
        "language_probability": whisper_probability,
        "language_detection_method": detection_method,
        "duration": float(
            getattr(info, "duration", 0.0) or 0.0
        ),
        "segments": segments
    }
