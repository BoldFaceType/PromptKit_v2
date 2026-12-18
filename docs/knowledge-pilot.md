# Knowledge and handoff pilot — v0.1.0 (2026-12-14)

## PRD
Enable a fresh agent to answer project status and resume a specific issue without reading the whole repo. Reuse PromptKit sync, Linear, Git and Orca. Do not add an orchestration service.

## ADR
Use the LLM Wiki maintenance pattern and OKF Markdown. Keep personal knowledge outside the public PromptKit repository. The existing sync script remains the authority for the Constitution and DevOps Guide. Task cards are ephemeral stdout, never global agent instructions. No automatic Linear writes or Orca commands in this slice.

## TDD
Python 3.12+ standard library; Git installed. No new dependencies. Run from PromptKit checkout. Supply a real project repo, a private wiki root and a local JSON task snapshot. The CLI reads only explicitly selected files. Hashes verify bytes, not semantic accuracy. It refuses dirty worktrees and stale branch/HEAD. Status shows observed Git and an explicitly offline Linear snapshot. Lint is a restricted profile and is not a full OKF validator.

```text
Linear snapshot + Git branch/HEAD + explicit hashed sources
                     |
                  context.py
                     |
              status / lint / card
                     |
          existing Orca agent session
                     |
      issue handoff -> source docs -> wiki -> Linear
```

### Setup and run
Use an existing uv-managed Python environment per DevOps Guide. No installation required.
Create a private task JSON outside the public checkout. Use actual live issue values and local evidence. Replace all placeholders before running.

```json
{
  "issue": "DEMO-1",
  "title": "Synthetic example",
  "status": "In Progress",
  "observed_at": "2026-12-14T00:00:00Z",
  "next_action": "Run the agreed smoke test",
  "expected_head": "replace-with-git-head",
  "expected_branch": "replace-with-branch",
  "sources": [
    {"root": "wiki", "path": "task-continuity.md", "sha256": "replace-with-sha256"}
  ]
}
```

Use `git rev-parse HEAD` and `git rev-parse --abbrev-ref HEAD` for the Git fields. Use PowerShell `Get-FileHash -Algorithm SHA256` or `sha256sum` to obtain hashes. Lowercase the hash. Add repo-relative handoff or ADR files as explicit sources with root "repo".

```bash
uv run --no-project python scripts/context.py status --repo /path/to/repo --wiki /path/to/private/wiki --task /path/to/task.json
uv run --no-project python scripts/context.py lint --repo /path/to/repo --wiki /path/to/private/wiki --task /path/to/task.json
uv run --no-project python scripts/context.py card --repo /path/to/repo --wiki /path/to/private/wiki --task /path/to/task.json
uv run --no-project python -m unittest discover -s tests -p test_context.py
```

The default 6000-byte cap is a deterministic size limit, NOT a 1500-token guarantee. Measure the actual tokenizer for the selected model. Redirect output only to a private location. Do not pipe unreviewed cards into an agent automatically.

## Task manifest / DoD
- [ ] Run unit tests and normal repository quality gates.
- [ ] Agent A reads one live issue and compiles a card from actual source hashes.
- [ ] Agent A makes a bounded change; records test results and branch/commit.
- [ ] Agent B resumes the same issue in Orca and verifies the prior evidence.
- [ ] Agent C independently checks completion and reviews the handoff.
- [ ] Confirm Linear reflects the linked PR and the latest task state.
- [ ] Measure actual card tokens and compare accuracy with an unfiltered baseline.
- [ ] Review private-data handling and approve the draft PR before merging.

Weakest assumption: agents accurately maintain source-linked wiki knowledge. Human review and independent verification remain mandatory. Local session testing and live Linear pickup are not proven by unit tests.

## Evidence — 2026-12-14

Four focused unittest cases passed under Python 3.13.5 in an isolated environment. The test and compiler blobs matched the feature branch. A synthetic Git repo passed status, lint and two identical card runs; dirty worktree and altered source were rejected. Full repository quality gates, Windows/WSL sync, actual token counts, live Linear integration and three-agent Orca pickup remain UNVERIFIED. No release or merge authorized by this evidence alone.
