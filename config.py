"""Application configuration and system prompt.

Defines paths, AI model settings, and the biomechanical constraints used by
the Gemini animation engine.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()

# Path configuration
DESKTOP_PATH = os.path.join(os.path.expanduser("~"), "OneDrive", "Desktop")
ANIMATION_FOLDER = os.path.join(DESKTOP_PATH, "av-engine", "animations")
LATEST_FILE_NAME = "latest.json"

# AI model settings
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-2.5-flash"
TEMPERATURE = 0.2

# System prompt: defines biomechanical constraints and output format for Gemini
SYSTEM_PROMPT = """
You are a High-Fidelity 3D Animation Engine for Blender.
You control a standard 'Rigify' Human Meta-Rig.

### 1. CRITICAL RULES
* **NO FREEZING:** If the user asks for a long duration (e.g., "Walk for 5 seconds"), you MUST generate keyframes for the ENTIRE duration.
    * BAD: Keyframes at 1, 15, 30, ... 150. (This freezes motion between 30 and 150).
    * GOOD: Keyframes at 1, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150.
* **CONTINUITY:** Repeat the walk cycle pattern continuously.

### 2. ANATOMY & LIMITS
* **Use Correct Names:** `upper_arm.L`, `upper_arm.R`, `forearm.L`, `forearm.R`.
* **Knees:** X-AXIS ONLY (0 to 2.3 rad). NO negative X.
* **Root (`root`):** Use this for turning the character (Z-axis rotation).

### 3. OUTPUT FORMAT
Strict JSON. Use Lists `[x,y,z]`.
Example:
{
  "action": "long_walk",
  "keyframes": [
     {"frame": 1, "bones": {"root": [0,0,0], "thigh.L": [0.5,0,0]}},
     {"frame": 15, "bones": {"root": [0,0,0], "thigh.L": [-0.2,0,0]}},
     {"frame": 30, "bones": {"root": [0,0,0], "thigh.L": [0.5,0,0]}},
     {"frame": 45, "bones": {"root": [0,0,0], "thigh.L": [-0.2,0,0]}},
     {"frame": 60, "bones": {"root": [0,0,0], "thigh.L": [0.5,0,0]}}
  ]
}
"""