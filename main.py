#!/usr/bin/env python3
"""LOCK-3: the best AI video formula for animation.

Writes the complete formula as plain text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No arguments, stdlib only, deterministic.
"""

import os

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FORMULA = """LOCK-3: Best AI Video Formula for Animation
Lock Character, Sound & Quality -- rerun it tomorrow, get the same film.

THE FORMULA IN ONE LINE
  Same character sheet + same seed + same voice + same style line,
  pasted into every scene prompt, rendered at one fixed setting,
  checked against one checklist before the next scene starts.

1. THE PROMPT TEMPLATE (copy it verbatim; fill only the bracketed slots)
   ------------------------------------------------------------------
   [CHARACTER BLOCK -- never reworded, see section 4]
   [ACTION -- one verb phrase, one shot, 4-6 seconds of story]
   [SETTING -- place, time of day, weather, light]
   [CAMERA -- one move only: static, slow push-in, or slow pan]
   [STYLE LINE -- see section 6]
   [SOUND CUE -- see section 5]
   Negative prompt (same every scene):
   "no extra limbs, no extra characters, no face change, no text,
   no watermark, no flicker, no morphing, no color shift"

2. TOOL CHAIN AND EXACT SETTINGS
   -------------------------------
   Image lock: Midjourney v6 (or SDXL + PixarXL) for the character
     sheet and the first frame of every scene; --ar 9:16 --v 6.0.
   Video: Runway Gen-3 Alpha (or Pika 1.5 / Luma Dream Machine) --
     image-to-video from the locked first frame, never text-to-video
     for a returning character.
   Character lock: IPAdapter FaceID / reference image, strength 0.75,
     same reference PNG in every scene.
   Motion: AnimateDiff v3, motion scale 0.55, 24 fps, 4-second clips.
   Upscale: Topaz Video AI, 1080x1920, denoise 0.2, no sharpening.
   Sound: ElevenLabs (one voice ID per character, stability 0.45,
     similarity 0.8) + Epidemic Sound for music; mix in DaVinci
     Resolve, loudness -14 LUFS.
   Edit: DaVinci Resolve, one timeline, one colour grade (LUT
     "Warm Lantern" saved once, applied to every clip).

3. WORKFLOW, STEP BY STEP
   -----------------------
   Step 1. Write the character sheet (section 4) and freeze it.
     Nothing in it changes after this point.
   Step 2. Generate the character sheet image and one reference
     PNG; pick the best and name it milo_ref.png.
   Step 3. Record or pick each voice once (section 5); save the
     voice IDs in a voices.txt you never edit again.
   Step 4. Write the style line (section 6) and the negative
     prompt; save both in style.txt.
   Step 5. For each scene: write the scene prompt from the
     template, generate the first frame, check it against the
     character sheet (same scarf, same eyes, same proportions).
   Step 6. Image-to-video the approved first frame with the fixed
     seed (seed 4177, see section 4). One take; if the motion
     breaks, regenerate the same prompt, never rewrite it.
   Step 7. Sound pass: lay the rain bed, the piano, then the
     voice; duck music -6 dB under any voice line.
   Step 8. Grade with the saved LUT, upscale, export 1080x1920,
     24 fps, H.264, one file per scene.
   Step 9. Run the checklist (section 9). A scene that fails any
     line goes back to Step 5 with the same prompt and seed.

4. LOCK 1 -- CHARACTER (the character sheet, fixed seed, reference image)
   ----------------------------------------------------------------------
   Character sheet (paste this block into every prompt, word for word):
   "Milo, a small orange tabby cat with big green eyes and a blue
   knitted scarf, soft round face, short whiskers, Pixar-style 3D."
   Fixed seed: 4177 for every generation, every scene, every tool
   that takes a seed. A different seed is a different cat.
   Reference image: milo_ref.png (front 3/4 portrait, blue scarf
   visible, neutral expression) is attached to every image and
   video call at strength 0.75. No scene is rendered without it.
   Continuity rule: the scarf, the eye colour and the ear shape are
   the three checkpoints; if any one drifts, the frame is rejected.

5. LOCK 2 -- SOUND (one voice per character, stated sound design, music plan)
   ---------------------------------------------------------------------------
   One voice per character: Milo's voice is ElevenLabs voice ID
   "milo-warm-01" (warm, gentle, slightly high, slow pace); every
   other character gets its own ID, listed in voices.txt. A voice
   is never swapped mid-film.
   Sound design (same bed in every scene, levels fixed):
   rain, soft and constant, -24 dB; footsteps or cloth, -30 dB;
   the lantern's glow hum, -32 dB, only when the lantern is lit.
   Music plan: one piano theme, 72 BPM, in C major, looped across
   all scenes; it rises +3 dB in the scene where the lantern lights
   and falls back for the final scene. No second track is ever
   introduced.
   Mix rule: voice on top (-18 dB), music under (-24 dB), rain
   lowest (-30 dB in the final mix). Same numbers every scene.

6. LOCK 3 -- VISUAL QUALITY (resolution, one style, smooth motion)
   ----------------------------------------------------------------
   Resolution: 1080x1920 (9:16 vertical) for every frame and clip;
   nothing is ever rendered at another size and cropped later.
   One style, written as the style line pasted into every prompt:
   "Pixar-style 3D animation, soft warm lighting, gentle depth of
   field, clean shapes, saturated warm palette, no photorealism."
   Motion settings that stay smooth: 24 fps, motion scale 0.55,
   camera moves only slow push-in or slow pan (max 5% frame drift
   per second), no whip pans, no jump cuts inside a clip.
   Quality gate: no flicker between frames, no morphing of the
   scarf or face, no colour shift scene to scene (checked against
   the saved LUT, not by eye alone).

7. APPLIED SCENE BY SCENE -- "Milo the Orange Cat and the Rain Lantern"
   ----------------------------------------------------------------------
   Scene 1 -- Milo walks alone through gentle rain, lantern unlit.
   Prompt: [CHARACTER BLOCK] "walks slowly down a quiet cobbled
   lane at dusk, gentle rain falling, an unlit paper lantern
   swinging from his paw" [CAMERA: slow push-in] [STYLE LINE]
   [SOUND CUE: soft rain, faint piano, no voice] -- seed 4177,
   9:16, 24 fps, 4 seconds.
   Scene 2 -- The lantern lights up warm gold; rain turns to sparkles.
   Prompt: [CHARACTER BLOCK] "stops and lifts the paper lantern,
   which lights up warm gold; the raindrops around him turn to
   golden sparkles" [CAMERA: static, slow push-in] [STYLE LINE]
   [SOUND CUE: rain softens, piano rises +3 dB, lantern hum
   enters, Milo's warm meow, voice milo-warm-01] -- seed 4177,
   9:16, 24 fps, 4 seconds.
   Scene 3 -- Milo shares the light with his friends under one big umbrella.
   Prompt: [CHARACTER BLOCK] "shares the glowing lantern with two
   friends, a small grey mouse and a brown rabbit, all three under
   one big red umbrella in the rain" [CAMERA: slow pan across the
   group] [STYLE LINE] [SOUND CUE: rain, piano theme full, Milo's
   warm meow, friends' soft voices, their own voice IDs] --
   seed 4177, 9:16, 24 fps, 4 seconds. Friends use the same
   character-sheet rule as Milo (their own sheet, their own seed,
   their own reference image) and appear only in this scene.

8. CARRYING CONSISTENCY FROM ONE SCENE TO THE NEXT
   ------------------------------------------------
   The handover packet: after each scene, save its last frame as
   next_scene_start.png and attach it as the first frame of the
   following scene's image-to-video call. The next scene opens
   exactly where the last one ended.
   The frozen list (never edited after Step 1-4): character sheet,
   seed 4177, milo_ref.png, voices.txt, style.txt, negative prompt,
   LUT "Warm Lantern", piano theme at 72 BPM. If a scene needs a
   change, change the scene's ACTION line only -- never the frozen
   list, or every scene after it drifts.
   The 10-second rule: before starting a new scene, watch the last
   10 seconds of the previous one and read the character sheet
   aloud; if the cat on screen and the cat on the sheet disagree,
   fix the previous scene first.

9. RERUN CHECKLIST (run it before calling any scene done)
   ------------------------------------------------------
   [ ] Same Milo in every frame: orange tabby, big green eyes,
       blue knitted scarf -- all three, every scene.
   [ ] Same seed (4177) and same reference image in every call.
   [ ] Same style line, same negative prompt, same 9:16, 24 fps.
   [ ] One voice per character, same voice ID in every line.
   [ ] Rain bed, piano theme and mix levels identical across scenes.
   [ ] No flicker, no morphing, no colour shift; LUT applied.
   [ ] Last frame of each scene matches the first frame of the next.
   [ ] Export is 1080x1920, H.264, one file per scene.
   If every box is ticked, the formula worked: another creator can
   rerun it tomorrow, with the same sheet, seed and settings, and
   get the same film.

LOCK-3 in short: lock the cat, lock the voice, lock the look --
then change only the action, one scene at a time.
"""


def main():
    out_dir = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
