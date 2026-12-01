import os
import json
import subprocess
import sys
from gtts import gTTS
from PIL import Image, ImageDraw

def log_run(stage: str, tool: str, success: bool, latency_ms: float, error: str = ""):
    """Appends structured telemetry to runs.jsonl"""
    import datetime
    log_entry = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "stage": stage,
        "tool": tool,
        "success": success,
        "latency_ms": latency_ms,
        "error": error
    }
    with open("runs.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry) + "\n")

def load_storyboard(path="storyboard.json"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Storyboard contract not found at {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_audio_narration(scenes):
    os.makedirs("assets/audio", exist_ok=True)
    print("\n--- Generating Audio Narration (TTS) ---")
    for scene in scenes:
        scene_id = scene["scene_id"]
        narration = scene["narration"]
        audio_path = f"assets/audio/scene_{scene_id}.mp3"
        
        print(f"Synthesizing audio for Scene {scene_id}: '{narration[:30]}...'")
        tts = gTTS(text=narration, lang="en", slow=False)
        tts.save(audio_path)
    print("[OK] All narration audio files generated.")

def generate_scene_images(storyboard):
    os.makedirs("assets/images", exist_ok=True)
    print("\n--- Verifying Scene Visual Keyframes ---")
    
    for scene in storyboard["scenes"]:
        scene_id = scene["scene_id"]
        img_path = f"assets/images/scene_{scene_id}.png"
        
        # Check if a real image file exists for this scene
        if os.path.exists(img_path):
            print(f"[OK] Found visual artwork for Scene {scene_id}: {img_path}")
        else:
            # Fallback placeholder if image isn't added yet
            print(f"[WARNING] {img_path} not found. Creating styled placeholder...")
            width, height = 1920, 1080
            img = Image.new("RGB", (width, height), color=(15, 23, 42))
            draw = ImageDraw.Draw(img)
            draw.text((100, 100), f"Scene {scene_id}: {scene['title']}", fill=(255, 255, 255))
            img.save(img_path)
def assemble_video(storyboard):
    os.makedirs("output", exist_ok=True)
    os.makedirs("assets/temp", exist_ok=True)
    print("\n--- Assembling Final Video with FFmpeg ---")
    
    scene_clips = []
    for scene in storyboard["scenes"]:
        scene_id = scene["scene_id"]
        duration = scene["duration_sec"]
        img_path = f"assets/images/scene_{scene_id}.png"
        audio_path = f"assets/audio/scene_{scene_id}.mp3"
        temp_clip = f"assets/temp/clip_{scene_id}.mp4"
        
        print(f"Rendering Scene {scene_id} clip ({duration}s)...")
        # Simplified clean filter to avoid Windows quote-parsing errors
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1", "-i", img_path,
            "-i", audio_path,
            "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p",
            "-c:v", "libx264", "-t", str(duration),
            "-c:a", "aac",
            "-shortest", temp_clip
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode != 0:
            print(f"[ERROR] FFmpeg failed on scene {scene_id}: {res.stderr.decode('utf-8')}")
            sys.exit(1)
        scene_clips.append(temp_clip)
        
    # Create concat list for FFmpeg
    concat_list_path = "assets/temp/concat_list.txt"
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for clip in scene_clips:
            f.write(f"file '{os.path.abspath(clip)}'\n")
            
    final_output = "output/heritage_short_final.mp4"
    print("Concatenating scenes into final master video...")
    concat_cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", concat_list_path,
        "-c", "copy",
        final_output
    ]
    res = subprocess.run(concat_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        print(f"[ERROR] FFmpeg concatenation failed: {res.stderr.decode('utf-8')}")
        sys.exit(1)
        
    print(f"[OK] Video assembly complete! Saved to {final_output}")
    log_run("video_assembly", "ffmpeg", True, 0.0, "Successfully built cinematic master")

if __name__ == "__main__":
    print("Starting video build pipeline...")
    storyboard = load_storyboard()
    generate_audio_narration(storyboard["scenes"])
    generate_scene_images(storyboard)
    assemble_video(storyboard)
    print("Pipeline execution finished successfully.")