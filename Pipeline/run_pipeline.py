import json
import os
import sys
from jsonschema import validate, ValidationError

# To exposes a clean pipeline/ module that validates storyboard.json against schema/storyboard.schema.json before invoking build_video.py
# Ensure root modules can be imported
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)

from build_video import load_storyboard, generate_audio_narration, generate_scene_images, assemble_video, log_run

def validate_storyboard_contract(storyboard_path: str, schema_path: str) -> dict:
    with open(storyboard_path, "r", encoding="utf-8") as f:
        storyboard = json.load(f)
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)

    try:
        validate(instance=storyboard, schema=schema)
        print("[OK] Storyboard validated against schema/storyboard.schema.json")
        log_run("schema_validation", "jsonschema", True, 0.0, "Storyboard contract valid")
        return storyboard
    except ValidationError as e:
        print(f"[ERROR] Schema validation failed: {e.message}")
        log_run("schema_validation", "jsonschema", False, 0.0, f"Validation error: {e.message}")
        sys.exit(1)

def main():
    storyboard_path = os.path.join(ROOT_DIR, "storyboard.json")
    schema_path = os.path.join(ROOT_DIR, "schema", "storyboard.schema.json")

    storyboard = validate_storyboard_contract(storyboard_path, schema_path)
    generate_audio_narration(storyboard["scenes"])
    generate_scene_images(storyboard)
    assemble_video(storyboard)

if __name__ == "__main__":
    main()
    