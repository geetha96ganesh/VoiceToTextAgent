from services.file_validator import validate_audio_file

def test_supported_wav():
    assert validate_audio_file("sample.wav", 100)[0] is True

def test_reject_unsupported():
    assert validate_audio_file("sample.exe", 100)[0] is False

def test_reject_empty():
    assert validate_audio_file("sample.mp3", 0)[0] is False
