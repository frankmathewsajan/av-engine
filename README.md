# AV Engine

AI-powered 3D animation generator for Blender using Google Gemini. Converts natural language prompts into biomechanically-accurate keyframe data for Rigify character rigs.

## Features

- Natural language motion generation ("walk forward, crouch, then flip")
- Biomechanical constraint enforcement (joint limits, contra-lateral movement)
- Real-time JSON output compatible with Blender Rigify armatures
- Persistent animation library with timestamped saves
- Streamlit web interface with Font Awesome 6 icons

## Prerequisites

- Python 3.12 or higher
- [UV package manager](https://github.com/astral-sh/uv) (recommended) or pip
- Google Gemini API key ([get one here](https://aistudio.google.com/app/apikey))

## Installation

### Using UV (recommended)

```powershell
# Clone or navigate to the project directory
cd av-engine

# Sync dependencies
uv sync

# Create .env file with your API key
echo "GEMINI_API_KEY=your_key_here" > .env
```

### Using pip

```powershell
# Install dependencies
pip install -r requirements.txt

# Create .env file
echo "GEMINI_API_KEY=your_key_here" > .env
```

## Usage

### Running the UI

```powershell
# With UV
uv run streamlit run main.py

# With pip
streamlit run main.py
```

The app will open at `http://localhost:8501`.

### Workflow

1. Enter your motion prompt (e.g., "soldier walking cautiously, then diving for cover")
2. Click "Generate motion"
3. View the generated JSON in the UI or find it in `animations/latest.json`
4. Import the JSON into Blender using your Rigify import script

### Example Prompts

- `walk forward for 5 seconds, turn 180 degrees, walk back`
- `crouch down slowly, then spring up into a backflip`
- `idle stance, raise right hand, wave, lower hand`

## Project Structure

```
av-engine/
├── ai_engine.py        # Gemini API interface
├── config.py           # Settings and biomechanical constraints
├── file_manager.py     # Animation persistence
├── main.py             # Streamlit UI
├── animations/         # Generated JSON files
│   └── latest.json     # Most recent animation (tracked in git)
├── .env                # API key (not tracked)
├── pyproject.toml      # Dependencies
└── README.md
```

## Configuration

### AI Settings

Edit `config.py` to adjust:

- `MODEL_NAME`: Gemini model version (default: `gemini-2.5-flash`)
- `TEMPERATURE`: Creativity parameter (default: `0.2` for deterministic output)

### Biomechanical Constraints

The system prompt in `config.py` defines joint angle limits and movement rules. Modify these to match your Rigify rig's specifications.

## Output Format

Generated JSON structure:

```json
{
  "action": "walk_turn",
  "keyframes": [
    {
      "frame": 1,
      "bones": {
        "thigh.L": [0.5, 0.0, 0.0],
        "shin.L": [0.2, 0.0, 0.0],
        "upper_arm.R": [-0.3, 0.1, 0.0]
      }
    }
  ],
  "_meta_prompt": "walk forward, then turn left",
  "_meta_timestamp": "14:23:45"
}
```

All rotations are Euler angles in radians `[x, y, z]`.

## Troubleshooting

### API Key Not Found

Ensure `.env` exists in the project root with:

```
GEMINI_API_KEY=your_actual_key
```

### Import Errors

Reinstall dependencies:

```powershell
uv sync --reinstall
```

### Font Awesome Icons Not Showing

Icons load from a public CDN. If blocked, the UI remains functional—only icons won't render.

## License

MIT

## Contributing

Pull requests welcome. For major changes, open an issue first to discuss proposed modifications.
