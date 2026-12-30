---
name: chatterbox-narration-repair
description: Generate and repair long-form local TTS narration, check chunk continuity and final-render audio.
---

# Narration repair

Use an authorized voice or a synthetic voice supplied by the chosen TTS system. Resolve its installed executable, version and supported settings in the current environment; avoid copying another user's voice reference or machine configuration.

1. Divide the script into semantically complete short beats. Keep a manifest of text, chunk ID, settings and duration. Generate a representative sample before processing the full script.
2. Inspect all audio for missing final words, unusual duration ceilings, anomalous speaking speed, loud tails and abrupt cutoffs. Transcribe or listen to flagged segments and compare against the supplied script.
3. Retain original chunks while regenerating only failing portions. Split long chunks further, use consistent speaker settings and stitch with short fades and natural gaps.
4. Assemble the full narration; check continuity and loudness against the delivery target. Use only authorized music or original sound design. Verify the exported video as well as the source audio.
5. Report timing, clipping checks, repaired regions and unverified pronunciation. Avoid claiming that a generated voice matches a particular real person.
