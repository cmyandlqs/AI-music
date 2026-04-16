#!/usr/bin/env python
"""
Convert hex-encoded audio data from music_response.json to MP3 file.
"""

import os
import sys
import json

# Get the directory where the script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(SCRIPT_DIR, "music_response.json")
OUTPUT_FILE = os.path.join(SCRIPT_DIR, "output.mp3")


def hex_to_mp3(input_file: str, output_file: str) -> None:
    """
    Convert hex-encoded audio data to MP3 file.

    Args:
        input_file: Path to JSON file containing hex audio data
        output_file: Path for output MP3 file
    """
    # Load JSON response
    print(f"Reading from: {input_file}")
    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Extract hex audio data
    audio_hex = data.get("data", {}).get("audio", "")

    if not audio_hex:
        print("Error: No audio data found in JSON file.")
        sys.exit(1)

    print(f"Hex data length: {len(audio_hex)} characters")

    # Convert hex string to bytes
    try:
        audio_bytes = bytes.fromhex(audio_hex)
    except ValueError as e:
        print(f"Error: Invalid hex data - {e}")
        sys.exit(1)

    print(
        f"Binary data size: {len(audio_bytes)} bytes ({len(audio_bytes) / 1024 / 1024:.2f} MB)"
    )

    # Verify MP3 header (ID3v2 tag starts with "ID3" = 0x49 0x44 0x33)
    if audio_bytes[:3] == b"ID3":
        print("Detected: MP3 file with ID3v2 tag")
    elif audio_bytes[:2] == b"\xff\xfb" or audio_bytes[:2] == b"\xff\xfa":
        print("Detected: MP3 frame (MPEG audio)")
    else:
        print(f"Warning: Unknown audio format (header: {audio_bytes[:4].hex()})")

    # Write to MP3 file
    with open(output_file, "wb") as f:
        f.write(audio_bytes)

    print(f"Successfully wrote: {output_file}")


def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file '{INPUT_FILE}' not found.")
        sys.exit(1)

    try:
        hex_to_mp3(INPUT_FILE, OUTPUT_FILE)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
