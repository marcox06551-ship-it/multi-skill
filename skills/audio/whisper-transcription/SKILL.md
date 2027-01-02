---
name: whisper-transcription
description: Transcribe, translate and align spoken audio using OpenAI Whisper locally. Use for documentary interview transcription, narration timing, subtitles, multilingual speech recognition and transcript cleanup.
---

# Whisper transcription

Whisper is an automatic speech recognition model. It can transcribe multilingual audio, identify language and translate speech into English. It is not a text-to-speech voice generator.

## Source and installation

Upstream: https://github.com/openai/whisper (MIT). This skill describes usage; it does not vendor model weights or Whisper's Python source.

Install in an isolated Python environment after reviewing the upstream project:
```bash
python -m pip install -U openai-whisper
```
FFmpeg must also be installed and available on PATH. Check the current upstream README for supported Python/PyTorch versions and platform-specific setup.

## Basic CLI

```bash
whisper interview.wav --model small --language English --task transcribe --output_format all
```

Choose model size based on hardware, language, accuracy and speed. Larger models usually need more memory and compute. Test a representative sample before processing a long recording.

## Python

```python
import whisper

model = whisper.load_model("small")
result = model.transcribe(
    "interview.wav",
    language="en",
    task="transcribe",
    word_timestamps=True,
    fp16=False,
)
print(result["text"])
for segment in result["segments"]:
    print(segment["start"], segment["end"], segment["text"])
```

Use `fp16=False` on systems where half-precision GPU inference is unavailable. Remove optional arguments only after checking the installed version's API.

## Documentary workflow

1. Preserve the original audio and work on a copy.
2. Listen to the recording and note language, speaker count and difficult sections.
3. Run Whisper on a representative sample to choose a suitable model.
4. Transcribe the full recording and retain timestamps.
5. Review names, dates, numbers, accents, overlapping speech and low-quality sections manually.
6. Keep uncertain words marked as uncertain; never invent a quote to fill a gap.
7. Export SRT/VTT or use timestamps to align narration and visuals.
8. For translation, keep the original transcript alongside the translated version and have a fluent reviewer check meaning.

## Accuracy cautions

Whisper can hallucinate text during silence, music or noisy sections. It can miss speakers, merge voices, normalize numbers incorrectly and mistranscribe names. Automatic transcripts are drafts, not verified evidence. Never use an unreviewed transcript as a verbatim legal, medical or historical quotation.

## Privacy and licensing

Local inference can avoid sending audio to a third-party API, but model downloads and telemetry/dependencies should still be reviewed. Obtain consent for interview recordings and follow applicable privacy law. Preserve the MIT licence when redistributing upstream Whisper code; this repository does not include that code.
