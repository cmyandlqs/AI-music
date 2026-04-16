#!/usr/bin/env python
"""
MiniMax Music Generation Script

Generates music based on lyrics and a prompt from files.
"""

import os
import sys
import json
import urllib.request
from dotenv import load_dotenv

# Get the directory where the script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Load environment variables from .env file
load_dotenv(os.path.join(SCRIPT_DIR, ".env"))

# Configuration - only API_KEY and settings from .env, prompt/lyrics from files
API_KEY = os.environ.get("MINIMAX_API_KEY", "")
MODEL = os.environ.get("MUSIC_MODEL", "music-2.6")
PROMPT_FILE = os.path.join(SCRIPT_DIR, "prompt_music.txt")  # Music prompt file path
LYRICS_FILE = os.path.join(SCRIPT_DIR, "lyrics_music.txt")  # Lyrics file path (optional)
AUTO_GEN_LYRICS = os.environ.get("MUSIC_AUTO_GEN_LYRICS", "false").lower() == "true"
INSTRUMENTAL = os.environ.get("MUSIC_INSTRUMENTAL", "false").lower() == "true"
CUSTOM_MODE = os.environ.get("MUSIC_CUSTOM_MODE", "false").lower() == "true"

# API endpoint
MUSIC_API_URL = "https://api.minimaxi.com/v1/music_generation"


def load_text_from_file(filepath: str) -> str:
    """Load text from file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().strip()


def generate_music(
    model: str,
    prompt: str,
    lyrics: str = "",
    auto_gen_lyrics: bool = False,
    instrumental: bool = False,
    custom_mode: bool = False,
) -> dict:
    """
    Call the MiniMax Music Generation API.

    Args:
        model: Model name (e.g., music-2.0, music-2.6, music-2.6-free)
        prompt: Music style, mood, and scenario description
        lyrics: Song lyrics with structure tags
        auto_gen_lyrics: Auto-generate lyrics from prompt
        instrumental: Generate instrumental music (no vocals)
        custom_mode: Use custom mode

    Returns:
        API response as dictionary
    """
    if not API_KEY:
        raise ValueError("API_KEY is not set. Please set MINIMAX_API_KEY in your .env file.")

    payload = {
        "model": model,
        "prompt": prompt,
    }

    if lyrics:
        payload["lyrics"] = lyrics

    if auto_gen_lyrics:
        payload["auto_gen_lyrics"] = True

    if instrumental:
        payload["instrumental"] = True

    if custom_mode:
        payload["custom_mode"] = True

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        MUSIC_API_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
        },
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_response(response: dict, output_file: str = "music_response.json"):
    """Save API response to a file."""
    output_path = os.path.join(SCRIPT_DIR, output_file)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(response, f, indent=2, ensure_ascii=False)
    print(f"Response saved to: {output_path}")


def main():
    # Load prompt from file
    if not os.path.exists(PROMPT_FILE):
        print(f"Error: Prompt file '{PROMPT_FILE}' not found.")
        print(f"Please create '{PROMPT_FILE}' with your music prompt text.")
        sys.exit(1)

    prompt = load_text_from_file(PROMPT_FILE)
    if not prompt:
        print(f"Error: Prompt file '{PROMPT_FILE}' is empty.")
        sys.exit(1)

    # Load lyrics from file if not using auto_gen_lyrics or instrumental
    lyrics = ""
    if not AUTO_GEN_LYRICS and not INSTRUMENTAL:
        if not os.path.exists(LYRICS_FILE):
            print(f"Error: Lyrics file '{LYRICS_FILE}' not found.")
            print(f"Please create '{LYRICS_FILE}' with your lyrics, or set MUSIC_AUTO_GEN_LYRICS=true")
            sys.exit(1)
        lyrics = load_text_from_file(LYRICS_FILE)
        if not lyrics:
            print(f"Error: Lyrics file '{LYRICS_FILE}' is empty.")
            sys.exit(1)

    print(f"Generating music with model: {MODEL}")
    print(f"Prompt file: {PROMPT_FILE}")
    if lyrics:
        print(f"Lyrics file: {LYRICS_FILE} ({len(lyrics)} characters)")
    if AUTO_GEN_LYRICS:
        print("Mode: Auto-generate lyrics from prompt")
    if INSTRUMENTAL:
        print("Mode: Instrumental (no vocals)")
    print("-" * 50)

    try:
        response = generate_music(
            model=MODEL,
            prompt=prompt,
            lyrics=lyrics,
            auto_gen_lyrics=AUTO_GEN_LYRICS,
            instrumental=INSTRUMENTAL,
            custom_mode=CUSTOM_MODE,
        )
        print("API Response:")
        print(json.dumps(response, indent=2, ensure_ascii=False))

        save_response(response)

    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.read().decode('utf-8')}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
