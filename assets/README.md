# The Heritage Short: End-to-End AI Content Generation Pipeline

An automated, contract-driven Python and FFmpeg video generation pipeline built for the 10 Academy AI Engineering Challenge. Centered around the family wisdom *"This too shall pass,"* the pipeline transforms a deterministic JSON storyboard into a synchronized 50-second cinematic short film (`output/heritage_short_final.mp4`).

---

## Repository Structure

```text
├── build_video.py            # End-to-end orchestration: TTS, visual rendering, FFmpeg assembly
├── storyboard.json           # Deterministic 5-scene contract (narration, prompts, timings)
├── runs.jsonl                # Immutable telemetry log (timestamps, latency, status, errors)
├── DESIGN.md                 # System architecture, narrative arc, and visual consistency plan
├── FAILURES.md               # Engineering blockers, API deprecations, and FFmpeg fixes
├── EXPERIMENTS.md            # Creative and technical iteration log across pipeline versions
├── AUDIENCE.md               # User-testing sessions, viewer feedback, and resulting edits
├── COST_SUMMARY.md           # Granular token/API/compute cost breakdown per run and total
├── ETHICS_AND_CONSENT.md     # Family story consent, AI disclosure labels, and likeness policy
├── requirements.txt          # Pinned Python dependencies
└── output/
    └── heritage_short_final.mp4  # Final rendered 50-second master video

Prerequisites
Python 3.10+

FFmpeg installed and accessible in your system PATH (verify with ffmpeg -version).

API Key (optional if using fallback/local TTS): GEMINI_API_KEY set in your environment.

Quick Start (Single-Command Execution)
1. Clone the repository and enter the directory:
git clone [https://github.com/enghiwot/ai-content-generation-heritage-short.git](https://github.com/enghiwot/ai-content-generation-heritage-short.git)
cd ai-content-generation-heritage-short
2. Create a virtual environment and install dependencies:
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
3. Set your API key (PowerShell):
$env:GEMINI_API_KEY="your_api_key_here"
4. Run the full pipeline end-to-end:
python build_video.py
Expected Output
. Synthesizes 5 narration tracks into assets/audio/scene_1.mp3 … scene_5.mp3

. Generates 5 consistent 1920×1080 scene keyframes into assets/images/scene_1.png … scene_5.png

. Compiles and concatenates all clips via FFmpeg filter_complex into output/heritage_short_final.mp4 (50 seconds, 1080p, 24fps, H.264/AAC)

. Appends structured run telemetry to runs.jsonl