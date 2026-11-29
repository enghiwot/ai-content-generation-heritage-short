# System Architecture

## 1. Overview
The **Heritage Short** pipeline is a deterministic, contract-driven AI media generation workflow. It decouples narrative planning (`storyboard.json`) from asset synthesis (`gTTS`, `Pillow`) and final video encoding (`FFmpeg`), ensuring reproducible, auditable runs.

## 2. End-to-End Pipeline Flow
[storyboard.json] 
       │
       ▼  (Validated against schema/storyboard.schema.json)
[1. Schema Validator] ──(Invalid)──> Abort & Log Error
       │ (Valid)
       ▼
[2. TTS Audio Stage (gTTS)] ──────> assets/audio/scene_1..5.mp3
       │
       ▼
[3. Visual Keyframe Stage] ───────> assets/images/scene_1..5.png
       │
       ▼
[4. FFmpeg Filter-Graph Assembly] > output/heritage_short_final.mp4
       │
       ▼
[5. Structured Telemetry] ────────> runs.jsonl