---
name: voiceover-production
description: Plan, record or synthesize, edit, mix and quality-check documentary narration, dialogue, ambience, sound effects and music. Use for realistic documentary voiceover, clean spoken audio, voice direction, TTS selection, audio cleanup, loudness, intelligibility, subtitles and final audio QC.
---

# Voiceover and documentary audio production

The goal is believable, intelligible narration that serves the story—not a claim of "perfect" audio. Always listen to the result and inspect measurements.

## 1. Lock the script before recording

- Write for speech, not essays: short sentences, concrete verbs, natural contractions where appropriate.
- Verify every factual statement and keep source notes separate from spoken copy.
- Add pronunciation notes for names, places, dates and technical terms.
- Mark pauses, emphasis, emotional intent and delivery pace without over-directing.
- Read aloud once; rewrite lines that are hard to say in one breath.
- Keep the narrator's perspective honest. Never invent quotes, eyewitness audio or documentary evidence.

## 2. Choose a voice path

Choose based on rights, budget, language and creative intent:

1. **Human voice:** best when authenticity, emotion and a distinctive narrator matter. Record in a quiet, treated space with a stable mic distance.
2. **Local TTS:** useful for private drafts and offline workflows. Verify language, pronunciation, model licence and commercial-use terms.
3. **Hosted TTS:** can offer expressive voices and multilingual options, but requires an account/API key and may incur usage charges. Check provider terms, voice-cloning consent and data handling.
4. **Scratch voice:** use a temporary voice to establish timing; replace it before final export.

Never clone or imitate a real person's voice without explicit permission. Do not imply synthetic narration is an authentic archival recording.

## 3. Recording and cleanup

- Record mono voice at 48 kHz where practical; leave headroom and avoid clipping.
- Capture 10–20 seconds of room tone.
- Prefer a clean take over aggressive processing.
- Edit clicks, mouth noises and long gaps manually; preserve natural breaths when they support delivery.
- Apply gentle high-pass filtering only when rumble exists.
- Use noise reduction conservatively; listen for watery or metallic artifacts.
- Use light compression and de-essing only as needed. Avoid crushing dynamics.
- Keep narration centered; use stereo width for ambience/music, not to disguise a weak voice track.

## 4. Mix hierarchy

1. Narration is the anchor and must remain intelligible on phone speakers.
2. Sound effects should clarify actions and transitions, not compete with speech.
3. Music supports mood and is ducked under narration.
4. Ambience creates continuity but should remain subtle.
5. Automate levels by scene; do not rely on one global volume setting.

Use FFmpeg or a DAW for processing. Measure integrated loudness and true peak against the destination platform's current requirements. As a practical starting point for web video, aim near -16 LUFS integrated for stereo and keep true peak at or below -1 dBTP; adjust to platform specs and content. These are targets, not guarantees.

## 5. Timing, captions and sync

- Derive timings from the final voice recording, not the draft script.
- Align cuts, map movements, highlights and on-screen text to meaningful spoken words.
- Generate captions from the final audio, then proofread names, punctuation and line breaks.
- Keep captions readable on mobile and avoid covering faces or essential evidence.
- Export SRT separately as well as burned-in captions when requested.

## 6. Quality-control checklist

Listen on headphones and ordinary speakers. Check:
- no clipping, dropouts, digital clicks or abrupt edits;
- no distracting room noise, hum or pumping;
- every word is understandable at normal playback volume;
- music and effects never mask narration;
- voice tone and loudness are consistent across edits;
- pronunciation, names, dates and numbers are correct;
- captions match the final voice exactly;
- beginning/end fades are intentional;
- final video has the correct audio codec, sample rate and channel layout.

Report the tools, settings and checks actually performed. Never claim a voice is "studio quality" without listening and checking the export.

## 7. Recommended handoff

Deliver:
- final mixed video;
- clean narration stem;
- music and effects stems when available;
- SRT captions;
- script with pronunciation notes;
- source/licence credits for music, effects and archival audio;
- a short QC report with loudness, true peak, sample rate and known limitations.

## Safety and rights

Use only audio you own, recorded with consent, or licensed for the intended use. Check voice, music, sound-effect, archive and TTS commercial terms individually. Keep API keys out of source control and logs. Do not upload confidential recordings to hosted services without authorization.
