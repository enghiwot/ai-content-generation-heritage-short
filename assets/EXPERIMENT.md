### Explicit Creative & Technical Iteration Log

# Creative & Technical Experiments Log

This log documents how the narrative pacing, visual prompts, voiceover tone, and assembly parameters evolved across five structured iterations before locking the final release (`output/heritage_short_final.mp4`).

| Exp ID | Date | Focus Area | Hypothesis / Change Tested | Observable Outcome | Decision |
| :--- | :--- | :--- | :--- | :--- | :--- |
| EXP-01 | Nov 2026 | Narrative Pacing & Script Length | Drafted a 7-scene, 75-second script with longer philosophical exposition per scene. | Narration felt rushed against 10s scene windows; emotional climax (*"This too shall pass"*) arrived too late for short-form attention spans. | Discarded. Condensed to a tighter **5-scene, 50-second arc (10s per scene) with deliberate breathing room after the closing line. |
| EXP-02 | Nov 2026 | **Voiceover Tone & Cadence | Tested standard fast TTS cadence (`slow=False`) vs. slowed cadence (`slow=True`) for reflective storytelling. | `slow=True` introduced unnatural robotic syllable stretching; `slow=False` with punctuation pauses (commas/periods) sounded warm and conversational. | Kept `slow=False` and rewrote `storyboard.json` punctuation to control natural breath pauses. |
| EXP-03 | Nov 2026 | **Visual Consistency Strategy** | Tested unconstrained per-scene image prompts vs. a locked visual style prefix (dark atmospheric slate `#141821`, warm amber highlights, minimalist framing). | Unconstrained prompts shifted color temperatures drastically between Scene 2 and Scene 3, breaking visual continuity. | Locked unified visual style and typography layout in `storyboard.json` and the keyframe renderer. |
| EXP-04 | Nov 2026 | **Motion & Camera Framing** | Compared static image slides against a subtle Ken Burns slow zoom (`zoompan=z='min(zoom+0.0015,1.15)'`). | Static frames felt like a slideshow; the subtle 1.5% progressive zoom created gentle forward momentum without distracting from the voiceover. | Kept Ken Burns zoom across all 5 scene clips. |
| EXP-05 | Nov 2026 | **FFmpeg Assembly Method** | Tested `-f concat` demuxer with `concat_list.txt` vs. direct `filter_complex` (`concat=n=5:v=1:a=1`). | Text-file demuxer failed silently on Windows relative paths and dropped audio sync on Scene 4. | Adopted `filter_complex`, guaranteeing frame-accurate audio/video synchronization. |