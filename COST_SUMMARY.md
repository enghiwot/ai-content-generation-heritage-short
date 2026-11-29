# Pipeline Cost Summary (`COST_SUMMARY.md`)

All telemetry in `runs.jsonl` tracks execution latency and estimated USD spend per stage. By combining free-tier/open synthesis tools (`gTTS`), local Python rendering (`Pillow`), and local `FFmpeg` encoding, the production pipeline achieves near-zero marginal generation cost.

## Cost Breakdown Per Pipeline Run (1 Complete 50-Second Film)

| Pipeline Stage | Tool / Model Used | Usage Volume per Run | Unit Cost | Cost per Run (USD) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Storyboard & Prompt Design** | Gemini API (Free Tier / Standard) | ~1,200 input + 600 output tokens (1-time setup) | $0.00 (Free tier) / ~$0.0005 | **$0.0000** |
| **2. Audio Narration (TTS)** | `gTTS` (Google Text-to-Speech) | 5 scenes (~65 words total / ~420 chars) | $0.00 (Free library) | **$0.0000** |
| **3. Visual Keyframe Rendering** | `Pillow` (Local Python CPU) | 5 frames @ 1920×1080 PNG | $0.00 (Local compute) | **$0.0000** |
| **4. Video Assembly & Encoding** | `FFmpeg` (`libx264` + `aac`) | 50 seconds @ 24fps (1080p) | $0.00 (Local compute) | **$0.0000** |
| **Total per Full Run** | — | **5 scenes / 50s MP4** | — | **$0.0000** |

----------------------------------------------------------------------------------------

## Cumulative Development & Experimentation Spend

* Total Logged Pipeline Runs (`runs.jsonl`): 6 full/partial test runs during development, debugging, and final verification.
* Total API & Compute Spend Across Entire Project: **$0.00 USD** (zero paid API overages; all smoke tests and retries stayed within free-tier quotas and local CPU execution).
* Projected Cloud Scale Cost (Optional Upgrade): If scaled to paid cloud image generation (e.g., Imagen 3 @ ~$0.03/image × 5 scenes) + paid cloud TTS (~$0.004/run), the unit cost would be **~$0.154 per 50-second video** (**$0.0031 per finished second**).