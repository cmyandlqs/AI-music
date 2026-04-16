#!/usr/bin/env python
"""
MiniMax Lyrics Generation Script

Generates song lyrics based on a prompt from file.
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

# Configuration - only API_KEY from .env, prompt from file
API_KEY = os.environ.get("MINIMAX_API_KEY", "")
print(API_KEY)
PROMPT_FILE = os.path.join(SCRIPT_DIR, "prompt_lyrics.txt")  # Prompt file path
STYLE_TAGS = os.environ.get("LYRICS_STYLE_TAGS", "")
MODEL = os.environ.get("LYRICS_MODEL", "")

# API endpoint
LYRICS_API_URL = "https://api.minimaxi.com/v1/lyrics_generation"


def load_prompt_from_file(filepath: str) -> str:
    """Load prompt text from file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Prompt file not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().strip()


def generate_lyrics(prompt: str, style_tags: str = "", model: str = "") -> dict:
    """
    Call the MiniMax Lyrics Generation API.

    Args:
        prompt: Description of the song theme, style, or editing direction
        style_tags: Style tags like "Pop, Summer Vibe, Romance"
        model: Optional model name

    Returns:
        API response as dictionary
    """
    if not API_KEY:
        raise ValueError("API_KEY is not set. Please set MINIMAX_API_KEY in your .env file.")

    payload = {
        "mode": "write_full_song",
        "prompt": prompt
    }

    if style_tags:
        payload["style_tags"] = style_tags

    if model:
        payload["model"] = model

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        LYRICS_API_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
        },
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_lyrics(lyrics: str, output_file: str = "generated_lyrics.txt"):
    """Save generated lyrics to a file."""
    output_path = os.path.join(SCRIPT_DIR, output_file)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(lyrics)
    print(f"Lyrics saved to: {output_path}")


def main():
    # Load prompt from file
    if not os.path.exists(PROMPT_FILE):
        print(f"Error: Prompt file '{PROMPT_FILE}' not found.")
        print(f"Please create '{PROMPT_FILE}' with your prompt text.")
        sys.exit(1)

    prompt = load_prompt_from_file(PROMPT_FILE)
    if not prompt:
        print(f"Error: Prompt file '{PROMPT_FILE}' is empty.")
        sys.exit(1)

    print(f"Generating lyrics...")
    print(f"Prompt file: {PROMPT_FILE}")
    if STYLE_TAGS:
        print(f"Style tags: {STYLE_TAGS}")
    print("-" * 50)

    try:
        response = generate_lyrics(prompt, STYLE_TAGS, MODEL)
        print("API Response:")
        print(json.dumps(response, indent=2, ensure_ascii=False))

        # Extract and save lyrics if present
        if "lyrics" in response:
            save_lyrics(response["lyrics"])
        elif "data" in response and "lyrics" in response["data"]:
            save_lyrics(response["data"]["lyrics"])
        else:
            print("Warning: No 'lyrics' field found in response")

    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.read().decode('utf-8')}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
