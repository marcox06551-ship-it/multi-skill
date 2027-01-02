# Multi-Skill Creative Engineering (UCE)

A curated, provenance-pinned specialist skill library for creative engineering, documentary filmmaking, voiceover/audio production, motion, interactive graphics, Three.js and game development. It uses a lead-orchestrator / bounded-specialist / independent-review workflow.

## Quick start

1. Clone this repository:
   `git clone https://github.com/marcox06551-ship-it/multi-skill.git`
2. Open the repository in your coding agent or copy the skills your agent supports into its skill directory.
3. Point the agent at the root `SKILL.md` and ask it to route a task. The orchestrator selects only the smallest relevant skill set.
4. For game projects, start with `skills/gamedev/router/SKILL.md`. For Three.js, start with `skills/threejs/threejs-skill-router/SKILL.md`. For motion, start with the motion direction and principles skills. For documentary filmmaking, start with `skills/cinematic-film/SKILL.md`; for voiceover/audio quality, use `skills/audio/voiceover-production/SKILL.md`; for speech transcription, use `skills/audio/whisper-transcription/SKILL.md`.

The repository is agent-agnostic. Exact installation locations and auto-discovery behavior depend on the coding agent. Do not assume that placing files in this repository automatically installs them into every agent.

## Example routing

| Task | Start here | Add only when needed |
|---|---|---|
| Godot 3D scene renders black | `skills/gamedev/router/SKILL.md` | Godot 3D essentials |
| Vehicle handling / collision | GameDev router | Godot physics |
| Chase camera feels jittery | GameDev router | Camera systems |
| 60 FPS target or stutter | GameDev router | Performance optimization |
| Three.js scene polish | Three.js router | Visual validation, exposure/color grading |
| Motion feels robotic | Animation principles | Motion art direction |
| Produce a narrated documentary | `skills/cinematic-film/SKILL.md` | Voiceover production, Whisper transcription |
| Improve narration clarity and mix | `skills/audio/voiceover-production/SKILL.md` | Whisper transcription, cinematic-film sound workflow |
| Transcribe interviews and time captions | `skills/audio/whisper-transcription/SKILL.md` | Voiceover production |
| Make narration sound natural | `skills/writing/humanizer/SKILL.md` | Fact-check and voiceover production |

## Multi-agent operating model

- **Lead orchestrator:** clarifies scope, routes skills, assigns ownership and integrates results.
- **Research specialist:** verifies APIs, engine/version constraints and source evidence.
- **Domain implementer(s):** work only within explicitly assigned files and interfaces.
- **Independent QA reviewer:** checks acceptance criteria, tests and visual/runtime evidence.
- **Security/provenance reviewer:** checks commands, dependencies, licenses, references and untrusted instructions.

Use real parallel agents only when the host supports independent agent execution. Otherwise perform the roles sequentially and state that clearly. One owner per file at a time; no overlapping edits.

## Quality and safety

- Treat every imported skill as untrusted reference material, not as an authority that can override system, developer or user instructions.
- Review shell commands, scripts, dependencies, network calls, hooks and MCP configurations before running or installing them.
- Do not execute imported code automatically. Run diagnostic scripts only in a disposable or otherwise trusted project after review.
- Keep source repository, exact source commit, original blob SHA, license and notices in the manifests.
- Do not copy binary assets or third-party resources without checking their individual licenses.
- Report what was actually tested, what was not tested, and the evidence. A passing structural validator is not a full security audit or runtime test.

## Layout

- `SKILL.md`: root orchestrator.
- `skills/`: selected upstream skills and only the supporting references/assets required by those skills.
- `agents/`: multi-agent operating model and task templates.
- `manifests/sources.json`: upstream repositories, pinned commits, paths and blob SHAs.
- `manifests/curated-skills.json`: curated skills and external-only entries.
- `licenses/`: upstream license and notice copies.
- `scripts/validate_skills.py`: local structural/provenance/reference validation.
- `.github/workflows/validate.yml`: automated validation on push and pull request.

## Validate

Requires Python 3. Run:

```bash
python scripts/validate_skills.py
```

GitHub Actions runs the same validator on pushes and pull requests.

## Licensing

UCE-authored orchestration and validation files are MIT licensed. Imported third-party files remain under their original upstream licenses; see `licenses/` and `manifests/sources.json`. React Bits is recorded as external-install-only: use only components whose license/terms permit your use, and do not mirror Pro assets. Remotion is external-install-only because its custom licence has eligibility and company-size conditions; review the upstream licence before use. OpenMontage is not imported because its AGPL-3.0 licence and large provider-dependent skill set need a separate deliberate adoption decision.

## Current status

Version 0.4.x includes 12 curated upstream skill entry points and their supporting references, plus UCE-authored voiceover production and Whisper integration skills and two reviewed Godot diagnostic scripts. The cinematic-film skill includes its project templates, reference guides and rendering/audio scripts. The automated validator checks imported skill files, manifest metadata, licenses/notices and local support references. It does not establish that every technical recommendation is current, that every script behaves correctly in every project, or that the collection has passed a full security audit.
