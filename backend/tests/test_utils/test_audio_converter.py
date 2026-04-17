import pytest

from app.services.audio_converter import AudioConverter


def test_hex_to_bytes():
    result = AudioConverter.hex_to_bytes("48656c6c6f")
    assert result == b"Hello"


def test_hex_to_bytes_invalid():
    with pytest.raises(ValueError, match="Invalid hex data"):
        AudioConverter.hex_to_bytes("ZZZ")


def test_bytes_to_hex():
    result = AudioConverter.bytes_to_hex(b"Hello")
    assert result == "48656c6c6f"


def test_validate_mp3_header_id3():
    assert AudioConverter.validate_mp3_header(b"ID3 rest of data") is True


def test_validate_mp3_header_mpeg():
    assert AudioConverter.validate_mp3_header(b"\xff\xfb data") is True


def test_validate_mp3_header_invalid():
    assert AudioConverter.validate_mp3_header(b"\x00\x00 data") is False
