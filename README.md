# Voice-to-Text Agent — Phase 1 Foundation

Local-first multilingual audio transcription for Windows CPU.

## Phase 1 capabilities

- Streamlit interface for one or many files.
- Accepts MP3, WAV, M4A, MP4, OGG and FLAC uploads.
- Local faster-whisper transcription on CPU.
- Automatic language detection or optional manual language selection.
- Timestamped transcript segments.
- One TXT and one PDF report per successful recording.
- Per-file error handling so a failed recording does not stop the batch.
- Application log file.

## Important privacy and model-download note

Audio is processed locally by this application. On first use, faster-whisper downloads the selected model files from Hugging Face unless the model is already cached. This is a one-time model download; the uploaded audio is not sent to a cloud transcription API. For a fully offline machine, download/cache the model on an approved connected machine first and transfer it according to your organization's security policy.

## Windows setup (PowerShell)

1. Install Python 3.11 (64-bit) and ensure **Add Python to PATH** is selected.
2. Open PowerShell in this project folder.
3. Create and activate a virtual environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

4. Upgrade pip and install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Create your local environment file:

```powershell
Copy-Item .env.example .env
```

6. Start the application:

```powershell
python -m streamlit run app.py
```

Streamlit normally opens the app in your browser at `http://localhost:8501`.

## CPU model guidance

- `base`: fastest/lightest; useful for a quick smoke test.
- `small`: recommended starting point for this project.
- `medium`: potentially better accuracy but substantially slower and more memory intensive on CPU.

The first run can take longer because the model must be downloaded and loaded. Keep the browser/app open while processing.

## Test the foundation

```powershell
pytest -q
```

## Folder map

- `app.py`: Streamlit UI and per-file workflow.
- `services/speech_recognition.py`: local Whisper model and transcription.
- `services/audio_preprocessing.py`: optional FFmpeg conversion and media duration helpers.
- `reports/`: TXT and PDF report generation.
- `config/settings.py`: directories and upload-size configuration.
- `utils/logger.py`: application logging.

## Current limitations / next phase

This is the Phase 1 foundation, not the complete PRD implementation. The next phases should add robust long-recording chunking/reassembly, calibrated quality review flags, speaker diarization, accuracy evaluation (WER/CER), stronger file cleanup/deletion controls, and persistent job metadata. Speaker labels are not enabled in this foundation.

Whisper's language probability is not a calibrated confidence score and must not be presented as transcription accuracy. Validate accuracy against human reference transcripts.
