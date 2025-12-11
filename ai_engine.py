"""AI engine for generating Blender animation data via Google Gemini.

This module interfaces with the Gemini API to produce biomechanically-aware
keyframe sequences for Rigify character rigs.
"""

from __future__ import annotations

import json_repair
from google import genai
from google.genai import types

from config import MODEL_NAME, SYSTEM_PROMPT, TEMPERATURE


def generate_motion_data(api_key: str, user_prompt: str) -> dict:
    """Generate animation keyframes from a natural language prompt.

    Args:
        api_key: Google Gemini API key.
        user_prompt: User's motion description (e.g., "walk forward, then turn").

    Returns:
        Parsed JSON dict containing action name and keyframe list.

    Raises:
        Exception: If the API call or JSON parsing fails.
    """
    client = genai.Client(api_key=api_key)
    full_content = f"{SYSTEM_PROMPT}\n\nUSER REQUEST: {user_prompt}"
    
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=full_content,
            config=types.GenerateContentConfig(
                temperature=TEMPERATURE,
                response_mime_type="application/json",
            ),
        )

        raw_text = response.text
        decoded_data = json_repair.loads(raw_text)
        return decoded_data

    except Exception as exc:
        raise Exception(f"AI generation failed: {exc}") from exc