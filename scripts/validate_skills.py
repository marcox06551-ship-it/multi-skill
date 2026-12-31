#!/usr/bin/env python3
"""Validate curated skill files, provenance, licenses, and local support references."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "manifests/curated-skills.json").read_text(encoding="utf-8"))
sources = json.loads((ROOT / "manifests/sources.json").read_text(encoding="utf-8"))
errors = []
seen_names = set()
seen_paths = set()
imported = [s for s in manifest.get("skills", []) if s.get("status") == "imported"]

for skill in imported:
    name, rel = skill.get("name"), skill.get("path")
    if not name or name in seen_names:
        errors.append(f"missing or duplicate skill name: {name}")
    seen_names.add(name)
    if not rel or rel in seen_paths:
        errors.append(f"missing or duplicate skill path: {rel}")
    seen_paths.add(rel)
    path = ROOT / rel if rel else ROOT / "__missing__"
    if not path.is_file():
        errors.append(f"missing skill file: {rel}")
        continue
    body = path.read_text(encoding="utf-8")
    if not body.startswith("---\\n") or not re.search(r"(?m)^name:\\s*\\S+", body):
        errors.append(f"invalid or missing SKILL.md frontmatter/name: {rel}")
    if not skill.get("source_commit") or not skill.get("source_blob_sha"):
        errors.append(f"missing pinned provenance: {rel}")
    if skill.get("license") not in {"MIT", "Apache-2.0"}:
        errors.append(f"unrecognized or missing license metadata: {rel}")

    # Check local references/assets explicitly named by each imported skill.
    for support in set(re.findall(r"(?<![A-Za-z0-9_-])(?:references|assets)/[A-Za-z0-9_./#-]+", body)):
        support = support.split("#", 1)[0].rstrip(".,)")
        if support and not (path.parent / support).is_file():
            errors.append(f"missing local support file: {rel} -> {support}")

source_repos = {s.get("repository") for s in sources.get("sources", [])}
for skill in imported:
    if skill.get("source_repository") not in source_repos:
        errors.append(f"source repository missing from sources manifest: {skill.get('path')}")

for source in sources.get("sources", []):
    license_file = source.get("license_file")
    if not license_file or not (ROOT / license_file).is_file():
        errors.append(f"missing license file: {license_file}")
    notice_file = source.get("notice_file")
    if notice_file and not (ROOT / notice_file).is_file():
        errors.append(f"missing notice file: {notice_file}")

if errors:
    raise SystemExit("Validation failed:\\n" + "\\n".join(errors))
print(f"Validation passed: {len(imported)} imported skills, {len(sources['sources'])} sources, local references present.")
