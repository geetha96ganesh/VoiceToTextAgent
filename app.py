import streamlit as st
from pathlib import Path
from datetime import datetime
import uuid

from config.settings import settings
from services.file_validator import validate_audio_file
from services.speech_recognition import transcribe_audio
from reports.txt_generator import write_txt_report
from reports.pdf_generator import write_pdf_report
from utils.logger import get_logger

logger = get_logger(__name__)

st.set_page_config(page_title="Voice-to-Text Agent", page_icon="🎙️", layout="wide")
st.title("🎙️ Voice-to-Text Agent")
st.caption("Local-first multilingual transcription • Phase 1 foundation")

with st.sidebar:
    st.header("Local model settings")
    model_size = st.selectbox("Whisper model", ["base", "small", "medium"], index=1,
                              help="Small is a practical CPU starting point. Medium may be more accurate but slower.")
    language = st.selectbox("Language", ["Auto-detect", "Tamil", "English", "Hindi", "Telugu",
                                         "Malayalam", "Kannada", "Bengali", "Marathi", "Arabic", "Spanish"],
                            index=0)
    compute_type = st.selectbox("CPU compute type", ["int8", "int8_float32", "float32"], index=0)
    st.info("Audio is processed on this computer. The selected Whisper model may be downloaded once when first used.")

st.markdown("### Upload recordings")
uploads = st.file_uploader(
    "Select one or more audio/video recordings",
    type=["mp3", "wav", "m4a", "mp4", "ogg", "flac"],
    accept_multiple_files=True
)

if uploads:
    st.write(f"**{len(uploads)} file(s) selected**")
    if st.button("Start transcription", type="primary"):
        settings.ensure_directories()
        progress = st.progress(0)
        status = st.empty()
        results = []
        for index, uploaded in enumerate(uploads, start=1):
            status.info(f"Processing {uploaded.name} ({index}/{len(uploads)})...")
            valid, message = validate_audio_file(uploaded.name, uploaded.size)
            if not valid:
                st.error(f"{uploaded.name}: {message}")
                results.append({"file": uploaded.name, "error": message})
                progress.progress(index / len(uploads))
                continue

            safe_stem = Path(uploaded.name).stem
            unique = uuid.uuid4().hex[:8]
            input_path = settings.upload_dir / f"{safe_stem}_{unique}{Path(uploaded.name).suffix.lower()}"
            input_path.write_bytes(uploaded.getbuffer())

            try:
                forced_language = None if language == "Auto-detect" else {
                    "Tamil": "ta", "English": "en", "Hindi": "hi", "Telugu": "te",
                    "Malayalam": "ml", "Kannada": "kn", "Bengali": "bn",
                    "Marathi": "mr", "Arabic": "ar", "Spanish": "es"
                }[language]
                result = transcribe_audio(
                    str(input_path),
                    model_size=model_size,
                    compute_type=compute_type,
                    language=forced_language
                )
                report_id = f"VTA-{datetime.now():%Y%m%d}-{unique.upper()}"
                report_data = {
                    "report_id": report_id,
                    "file_name": uploaded.name,
                    "processed_at": datetime.now().isoformat(timespec="seconds"),
                    "duration": result["duration"],
                    "language": result["language"],
                    "language_probability": result["language_probability"],
                    "segments": result["segments"],
                    "language_detection_method": result["language_detection_method"],
                    "whisper_language": result["whisper_language"],
                    "model": f"faster-whisper/{model_size}",
                    "notes": ["Language probability is a model estimate, not a calibrated transcription-accuracy score."]
                }
                txt_path = settings.output_dir / f"{safe_stem}_transcript_{unique}.txt"
                pdf_path = settings.output_dir / f"{safe_stem}_transcript_{unique}.pdf"
                write_txt_report(report_data, txt_path)
                write_pdf_report(report_data, pdf_path)
                results.append({"file": uploaded.name, "data": report_data,
                                "txt": txt_path, "pdf": pdf_path})
                st.success(f"Completed: {uploaded.name}")
            except Exception as exc:
                logger.exception("Transcription failed for %s", uploaded.name)
                results.append({"file": uploaded.name, "error": str(exc)})
                st.error(f"Failed: {uploaded.name} — {exc}")
            finally:
                try:
                    input_path.unlink(missing_ok=True)
                except OSError:
                    logger.warning("Could not remove temporary upload: %s", input_path)
            progress.progress(index / len(uploads))

        st.session_state["results"] = results
        status.success("Batch processing finished. Failed files did not stop the batch.")

if "results" in st.session_state:
    st.markdown("---")
    st.subheader("Processing results")
    for item in st.session_state["results"]:
        with st.expander(item["file"], expanded=bool(item.get("error"))):
            if item.get("error"):
                st.error(item["error"])
                continue
            data = item["data"]
            c1, c2, c3 = st.columns(3)
            c1.metric("Detected language", data["language"] or "Unknown")
            c2.metric("Duration", f'{data["duration"]:.1f} sec')
            c3.metric("Segments", len(data["segments"]))
            st.caption(f'Report ID: {data["report_id"]} · Model: {data["model"]}')
            for segment in data["segments"]:
                st.markdown(f"**[{segment['start']:.2f}s – {segment['end']:.2f}s]** {segment['text']}")
            st.download_button("Download TXT", item["txt"].read_bytes(),
                               file_name=item["txt"].name, mime="text/plain")
            st.download_button("Download PDF", item["pdf"].read_bytes(),
                               file_name=item["pdf"].name, mime="application/pdf")

st.markdown("---")
st.caption("Phase 1 foundation: local upload, Whisper transcription, language detection, timestamps and per-file TXT/PDF reports.")
