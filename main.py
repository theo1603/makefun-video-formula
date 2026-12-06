"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one compact, repeatable formula for AI animation video to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.
Deterministic: the same text on every run.

The entry (994 characters) is an original formula: a prompt template,
three locks (character, sound, quality), an 8-step workflow ending in
a drift check (frame 1 vs the character sheet: drift means re-roll,
never patch), a tool chain, and the formula applied scene by scene
to the Milo story.
"""

import os

ENTRY = """LOCKED-3 FORMULA: one character, one sound, one look, every scene.

TEMPLATE: "[CHAR] in [PLACE], [ACTION], [MOOD]; [STYLE], [LIGHT], [CAMERA]; seed [N], ref [IMG], 9:16, 24fps, motion [M]."

CHARACTER: sheet (species, colours, eyes, outfit, size) + seed 42 + same ref image in every prompt; copy it, never re-describe.
SOUND: one voice per character (ElevenLabs clone, fixed voice ID); SFX bed + theme, mixed -14 LUFS.
QUALITY: 9:16, 24fps, Pixar-style 3D, warm light, motion 5/10, one LUT.

WORKFLOW: 1 beat sheet 2 sheet+seed+ref 3 stills, keep best 4 img-to-video per scene 5 audio first, cut to it 6 grade once, reuse LUT 7 end-frame of scene N = start-frame of N+1 8 frame 1 vs sheet: drift = re-roll.
CHAIN: Midjourney (stills) > Runway Gen-4 (video) > ElevenLabs (voice) > CapCut (edit) > Topaz (upscale).

MILO: S1 rain walk, lantern unlit, rain SFX + piano. S2 lantern gold, rain to sparkles, same meow voice. S3 friends, one umbrella, theme swells. Carry: same seed, ref, voice, LUT."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
