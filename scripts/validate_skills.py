#!/usr/bin/env python3
"""Validate curated skill manifest paths and provenance."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "manifests/curated-skills.json").read_text(encoding="utf-8"))
sources = json.loads((ROOT / "manifests/sources.json").read_text(encoding="utf-8"))
errors = []
for skill in manifest.get("skills", []):
    if skill.get("status") != "imported":
        continue
    path = skill.get("path")
    if not path or not (ROOT / path).is_file():
        errors.append(f"missing skill file: {path}")
    if not skill.get("source_commit") or not skill.get("source_blob_sha"):
        errors.append(f"missing pinned provenance: {path}")
for source in sources.get("sources", []):
    for key in ("license_file",):
        if not (ROOT / source[key]).is_file():
            errors.append(f"missing license file: {source[key]}")
    if source.get("notice_file") and not (ROOT / source["notice_file"]).is_file():
        errors.append(f"missing notice file: {source['notice_file']}")
if errors:
    raise SystemExit("Validation failed:\n" + "\n".join(errors))
print(f"Validation passed: {sum(s.get('status') == 'imported' for s in manifest['skills'])} imported skills, {len(sources['sources'])} sources.")
