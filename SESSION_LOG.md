# Session Log

Per-session decisions and technical debt (Shutdown Protocol, `AGENTS.md` §6).
Distinct from `CHANGELOG.md`, which records shipped code only.

## Session Shutdown - 2026-02-05 (PromptKit v2.0.2 Deployment)

### Decisions Made
1.  **Deployment Path:** Isolated version 2.0.2 in `C:\Dev\projects\PromptKit_v2` to preserve version 0.1.0.
2.  **SSoT Strategy:** Implemented "Remote Governance" via GitHub Actions. The repo is now the master source; `git pull` updates the local "brains."
3.  **Agent Roster:** Swapped **Cursor** for **OpenCode**, **Codex CLI**, **Theia AI**, and **GitHub Copilot CLI** based on verified configuration paths.
4.  **Sync Mechanism:** Verified that the local `sync_agents.py` correctly scaffolds directories and injects rules.
5.  **Reference Memory:** DevOps Guide v2.0.2 location saved as `C:\Dev\notes\DevOps Guide v2.0.2.md`.

### Technical Debt Added
1.  **Binary Bloat:** Committing auto-generated agent config files (`CLAUDE.md`, etc.) to the repository. This is intentional for SSoT but may cause minor noise in Git diffs.
2.  **Path Dependencies:** Agent paths are assumed to be project-relative. If tools require global paths, the sync script will need expansion.
3.  **Python Requirement:** Syncing requires a local Python 3.12+ environment.

---
*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-06-13

### Decisions Made
1.  **Compact Constitution:** Rewrote `promptkit/AGENTS.md` into a compact operating constitution around KISS, Rule of One, VCR, VSA, Q2 priorities, RepoReady, and current tool targets.
2.  **RepoReady Scope:** Added Task Manifests and removed the broad `documented` requirement from the compact RepoReady definition.
3.  **Tool Focus:** Dropped Gemini CLI and OpenWebUI from the Optimize For list; retained Claude Code, Codex, LM Studio/Ollama, GitHub, Linear, Google Workspace, local inference, automation, APIs/CLIs, and AI-103 blocks.
4.  **Generated Sync:** Ran `scripts/sync_agents.py` so generated agent files match the source constitution.

### Technical Debt Added
1.  **Generated Diff Noise:** Sync updated multiple generated agent config files and produced CRLF-to-LF normalization warnings.
2.  **Sync Script Drift:** `sync_agents.py` still targets `.gemini/GEMINI.md` even though Gemini CLI was removed from the Optimize For list.
3.  **README Drift:** README still contains older positioning around Gemini/Cursor-era tooling and may need a compact refresh.

---
*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-06-27

### Decisions Made
1.  **Sync Script Verified:** Ran `scripts/sync_agents.py` twice; confirmed it correctly injects `promptkit/AGENTS.md` into all repo-local targets (no diffs, already in sync with HEAD).
2.  **Global Target Confirmed Intentional:** Confirmed the `~/.claude/CLAUDE.md` target (added in `75e69dd`, v2.0.5) is a deliberate feature, not drift or injection — verified via `git log -p`.

### Technical Debt Added
1.  **Cross-Project Scope Risk:** `sync_agents.py` unconditionally overwrites the user's *global* `~/.claude/CLAUDE.md` with this repo's constitution. On a persistent (non-sandboxed) machine, this clobbers any global Claude Code instructions and leaks PromptKit_v2's rules into every other project's sessions. No backup/merge step exists before the overwrite. Consider gating the global write behind a flag or diffing before overwrite.

---
*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-08-30

### Decisions Made
1.  **Codex Plugin Installed:** Installed the OpenAI Codex Claude Code plugin (`openai/codex-plugin-cc`) via `/plugin marketplace add` → `/plugin install` → `/reload-plugins` → `/codex:setup`.
2.  **Bash Shim, Not Global Install:** The plugin's setup script shells out to a literal `codex` binary and didn't see the existing `npx`-based `$PROFILE` alias. Fixed with a bash shim at `C:\Dev\_bin\codex` (`exec npx --yes @openai/codex "$@"`), preserving the DevOps Guide's Zero Global Installs rule instead of `npm install -g`.
3.  **DevOps Guide Updated:** Documented the shim pattern in `DevOps Guide v2.0.7.md` as a new Section 2 worked example, plus a clarifying note in the Rule 1A exceptions section (the shim is Rule-1-compliant, not an exception — kept distinct from the Prime Agent/WSL2 exception).
4.  **Full Command Verification:** Tested all 8 plugin commands (`setup`, `review`, `adversarial-review`, `status`, `result`, `cancel`, `transfer`, `rescue`) against real PromptKit_v2 working-tree state, read-only (no edits made to this repo).
5.  **Upstream Bugs Confirmed, Not Duplicated:** Found two real Windows/Git-Bash bugs (`cancel`'s `taskkill /PID` mangled by MSYS path conversion; `transfer`'s no-arg transcript auto-detection, plus Claude Code's own permission classifier blocking the `--source` workaround). Both already deeply tracked upstream — added confirming-repro comments to existing issues ([#525](https://github.com/openai/codex-plugin-cc/issues/525), [#514](https://github.com/openai/codex-plugin-cc/issues/514)) instead of filing duplicates.
6.  **Memory Saved:** Recorded the shim pattern, both bugs, and upstream links in `codex-plugin-setup.md` so future sessions don't rediscover them.

### Technical Debt Added
1.  **Cancel/Transfer Still Broken:** Both remain broken on Windows/Git Bash pending upstream fixes (#525, #469/#514) — not patched locally since it's plugin-owned code that would be overwritten on update.
2.  **Untrusted Project:** PromptKit_v2 is not yet a trusted project in `~/.codex/config.toml`, so project-local Codex hooks/exec policies stay disabled here.
3.  **Guide/Shim Outside Git:** `C:\Dev\DevOps Guide v2.0.7.md` and the new `C:\Dev\_bin\codex` shim live outside any git repository — this session's edits there have no commit/diff history.

---
*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-09-01

Five PRs merged (#3–#7). DevOps Guide v2.0.7 → v2.1.2; sync fan-out 7 → 12 targets.

### Decisions Made
1.  **DevOps Guide consolidated to a single SSoT.** Found the guide forked four ways on disk — and the copy the Constitution's own DevOps link pointed at was 3,407 bytes stale, missing Rule 1A and the Codex shim example entirely, so every agent following that link read a ruleset unaware of the only sanctioned Rule 1 exception. Canonical is now `promptkit/skills/devops/SKILL_DevOps_Guide.md`; strays became redirect stubs or generated copies. **Resolves last session's debt item #3** (guide now lives in git; the `_bin\codex` shim still does not).
2.  **Fixed `.codex/config.toml` — silently invalid TOML since v2.0.5 (75e69dd).** `sync_agents.py` had been injecting an HTML comment header plus Markdown prose into a TOML file, so it failed to parse at line 1 for ~5 months. Removed from targets (Codex reads `AGENTS.md` for instructions anyway); added a `check_target()` guard that refuses any non-Markdown target, so this class of corruption can't recur silently.
3.  **`sync_agents.py` generalized to multi-document.** Single `SOURCE`/`TARGETS` pair → a `DOCUMENTS` list of source→targets mappings, plus `--dry-run`, non-zero exit on failure, and `@args` forwarding in the `.ps1` wrapper (which had been silently ignoring `--dry-run` and doing real writes).
4.  **Canonical sync targets set to Claude, Codex, OpenCode, Prime Agent.** Each wired to its own verified native global path (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.config/opencode/AGENTS.md`, `~/.prime/agent/AGENTS.md`), plus a tool-agnostic `~/AGENTS.md` home-root copy. All paths confirmed via Context7 + primary-source docs before adding — which is what caught OpenCode's move from `sst/opencode` to `anomalyco/opencode`.
5.  **New Constitution Rule 11 — Documentation Verification.** Formalizes the discipline the above depended on: check Context7 against assumptions first, when available.
6.  **Guide hardened with new rules.** Rule 8 (`uvx` for Python CLIs), Rule 9 (every install states its reversal), Rule 2 elevation exception, honest `npx` version-drift framing, `_bin` vs `_cache` boundary, and a verification block that can actually fail — the previous one printed green unconditionally, so a missing tool rendered as a pass.
7.  **`marimo-team/skills` installed** to Claude Code, Codex, and OpenCode (10 skills). Codex pickup confirmed working by user at session end.
8.  **Session gotchas recorded durably.** Five installer gotchas into the guide's Troubleshooting; four environment/workflow ones into `windows-agent-workflow-gotchas.md` memory — split by scope so the Install Ruleset stays about installs.

### Technical Debt Added
1.  **Marimo sync gap (deliberate).** Marimo's AI assistant has no AGENTS.md equivalent — instructions live in `marimo.toml`'s `[ai].rules` string, alongside real settings a blind overwrite would destroy. Syncing it needs a TOML-aware merge (`tomlkit`, not currently a dependency). Documented inline in `sync_agents.py`; not implemented.
2.  **Gemini CLI gap (deliberate).** `~/.gemini/GEMINI.md` is Gemini's own auto-accumulated memory log (44 KB of real session history), not a static instructions file — excluded from sync so it isn't clobbered. Gemini only receives the Constitution at project level via `.gemini/GEMINI.md`.
3.  **Data loss: `C:\Dev\notes\DevOps Guide v2.0.3.md`.** Overwritten in place with a redirect stub before checking its hard-link count; it shared an inode with a Claude Desktop upload cache file, so the original v2.0.3 content is gone from both names and is not recoverable. Superseded content, low consequence — but the cause is now Rule-documented under Troubleshooting.
4.  **`~/.qwen/skills/` left empty.** Pre-existing directory (2026-07-04) that a botched skills install polluted; the 10 unwanted folders were removed surgically, leaving the directory itself empty rather than restored to a prior state.
5.  **`~/.agents/.skill-lock.json` inconsistency (pre-existing).** Lists a `microsoft-foundry` skill that isn't present on disk. Not caused this session and not touched, since editing it risked the real `superpowers` entry alongside it.
6.  **CRLF churn on every sync.** Each `sync_agents.py` run dirties five generated Constitution targets with CRLF-only diffs that carry no content change, adding noise to every commit. A `.gitattributes` `eol` rule would settle it.
7.  **`_bin` hygiene not actioned.** Rule 4 now explicitly bans installers and partial downloads in `C:\Dev\_bin`, but the directory still holds ~1.6 GB of them plus one abandoned `.crdownload` — the rule was written, the cleanup wasn't done.
8.  **Global-config overwrite risk (carried forward from 2026-06-27, now larger).** That session flagged `sync_agents.py` unconditionally overwriting the user's global `~/.claude/CLAUDE.md` with no backup or merge step. Still true, and the blast radius grew this session: the script now also overwrites `~/.codex/AGENTS.md`, `~/.config/opencode/AGENTS.md`, `~/.prime/agent/AGENTS.md`, and `~/AGENTS.md`. One of those (`~/.config/opencode/AGENTS.md`) did in fact replace pre-existing hand-written content this session. Mitigations exist but are partial — `--dry-run` shows what would change, and `check_target()` blocks non-Markdown targets — neither backs anything up. Gating global writes behind a flag, or diffing before overwrite, remains unimplemented.

---
*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-09-02

### Decisions Made
1.  **Renamed `CHILL_LOOP_CANVAS.md` → `SESSION_LOG.md` via `git mv`.** Confirmed the file's entire body already was the decisions/debt ledger (no separate content to strip), so a straight rename beat the redirect-stub pattern used for the DevOps Guide strays — nothing else ever pointed at the old name for real content. Constitution §5/§6 (`promptkit/AGENTS.md`) repointed at `SESSION_LOG.md` and re-synced to all targets.
2.  **Added Constitution §12 — Sub-Agents.** Directs using sub-agents for parallelizable research, exploration, or independent implementation slices, per the existing §7 safe concurrency pattern.
3.  **Merged `claude/run-injectable-script-QpEck` straight to `main` via git, not a PR.** `gh auth status` confirmed `GH_TOKEN`/`GITHUB_TOKEN` are invalid for the GitHub API in this session (GraphQL and REST both refused with "GitHub access is not enabled for this session — an org admin must connect the Claude GitHub App"), while `git push` over HTTPS uses a separate, working credential path. Verified the branch was a clean fast-forward of `origin/main` (0 behind, 1 ahead) before merging, at explicit user request.
4.  **Ran `make check` as a merge gate anyway.** It failed on 8 pre-existing `ruff` E501 errors in `scripts/sync_agents.py` — confirmed byte-identical to the copy already on `main` (untouched by this session's diff), so treated as pre-existing debt rather than a merge blocker.

### Technical Debt Added
1.  **No PR/CI trail for the `main` merge.** Repo convention is PR-based (per prior sessions' `quality_gate.yml`/`sync_constitution.yml` mentions), but this merge went straight to `main` with only local `make check` as a gate, since PR creation is blocked in this session. Should get a real PR (open/closed after the fact, or the next session's branch) if CI coverage on this diff matters.
2.  **GitHub API non-functional this session (carried forward risk, now confirmed at the token level).** `gh auth status` reports the token invalid; every `gh`/REST/GraphQL call is refused regardless of read vs. write. Blocks PR creation, listing, and merging from any agent session until an org admin connects the Claude GitHub App. `git push`/`fetch` over HTTPS are unaffected (separate credential).
3.  **`scripts/sync_agents.py` ruff debt untouched (8 × E501, line-too-long).** Pre-existing, not introduced this session, still failing `make check` on `main`.

---
*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-09-14

Session split across two repos: landed the `BoldFaceType/mm` GGUF import hardening stack, then recorded the session's gotchas in the DevOps Guide. Note: `gh` worked normally this session (7 PRs created, listed, viewed) — the 2026-09-02 token-level GitHub API block is no longer observed.

### Decisions Made
1.  **mm GGUF hardening landed as 7 stacked PRs, not merged (#3–#9).** Fetched the handoff `mm-stack.bundle` into a fresh clone; verified every gate on Windows 11 / node 22.20 *before* pushing anything (syntax 16 files, unit 42/42, browser 14/14); pushed the 7 branches bottom-up and opened each PR against its parent so every diff carries one concern. User chose "push + open PRs, stop for review" — the merge decision is theirs. Reviewer warning surfaced in PR #4: a `Q4_K_M` file will list fine and mostly refuse to load — intended, not a regression.
2.  **Two Windows harness defects fixed on `chore/verification-harness`; stack rebased before any push.** The ESM hook built the three.js stub path via `pathToFileURL(new URL(...).pathname)` → `C:\C:\...` ENOENT (3 of 6 test files unrunnable); and the npm script's single-quoted glob passed literally through cmd, so `node --test` matched 0 files and **exited 0** — a silent green gate. Both are one-liners on the harness branch; six child branches rebased on top (SHAs rewritten pre-push, so no force push ever needed).
3.  **DevOps Guide v2.1.3: five session gotchas recorded under Known gotchas, each verified against the observed failure before writing.** `URL.pathname` is not a filesystem path on Windows; single-quoted npm-script globs match zero tests and exit 0 on cmd; an npx-cached package is not an importable library; playwright's missing-browser remedy satisfied by `PLAYWRIGHT_EXECUTABLE` (chromium-1228, zero downloads); stacked rebase dedup warnings are benign. CHANGELOG `[2.1.6]` — renumbered from `[2.1.5]` after a fetch-first push rejection and rebase conflict with the remote's 2026-09-02 entry.
4.  **Playwright installed out-of-repo, per Rule 1.** `npm i playwright@1.63.0 --no-save --no-package-lock` into the parent handoff dir; ancestor `node_modules` resolution satisfied the runner's `createRequire("playwright")` while keeping all 7 branches byte-identical to the bundle. Reversal: delete that `node_modules`.
5.  **DevOps Guide gotcha-regroup plan approved in principle, parked unexecuted.** Five topic categories chosen interactively; user deferred the run ("I'll decide whether to run it later"). Full plan parked in Claude memory (`promptkit_v2.md` → Parked Plans) and listed as debt below.

### Technical Debt Added
1.  **mm PRs #3–#9 open and unmerged; CI results unchecked at wrap-up.** `verify.yml` runs on every pushed branch (expected green — the author's tree passed the same gates). Merge bottom-up through the stack; order documented in PR #9.
2.  **Parked: Known-gotchas regroup into 5 topics.** If executed: guide v2.1.4 (Supersedes 2.1.3), CHANGELOG `[2.1.7]`, sync + on-disk verification, commit `docs(devops-guide): regroup Known gotchas into five topics (v2.1.4)`, push. Plan text in Claude memory `promptkit_v2.md` → Parked Plans.
3.  **Playwright lib/build version gap (1.63.0 vs chromium-1228).** Worked for all 14 browser gates but is not guaranteed; if browser gates flake on this machine, `npx playwright install chromium` or pin lib and build versions together.

---

*Updated via Session Shutdown Protocol.*

## Session Shutdown - 2026-11-17

Single-repo session (PromptKit_v2), but the work was mostly outside it: stood up a marimo-on-OpenCode stack on Windows 11, then recorded the one environment decision it forced into the DevOps Guide.

### Decisions Made
1.  **browse 0.1.1 installed user-space after reading the installer first.** `irm https://opencode.ai/browse/install.ps1 | iex` was downloaded and read (301 lines, SHA-256 `7C548316FC616A333B49D405C786EB63BBD60E8C78A3ED535159B86AF70458D1`) before execution: it verifies SHA-256 + size against the release manifest (SHA-512 SRI when pinned) and installs to `%USERPROFILE%\.local\bin` with no admin, so it clears Rules 2, 6 and 9. Install reported `failed to start the browse relay: Access is denied (os error 5)` — the older relay under `~/.claude/skills/browse/dist/` held the endpoint; the MCP server took the endpoint over cleanly on next start (relay 0.1.1, `http://127.0.0.1:19988`, pid 18596). Its tools appeared without an OpenCode restart.
2.  **marimo-pair installed with explicit scope, avoiding the documented `--all` trap.** `npx skills add marimo-team/marimo-pair -g -a opencode -s marimo-pair -y`. That repo ships two skills, so `-s marimo-pair` was pinned and `retro-marimo-pair` deliberately skipped; `--all` was not used. Verified on disk at `~/.agents/skills/marimo-pair` (real directory, valid frontmatter) rather than trusting the installer summary, per the existing gotcha.
3.  **jq installed as a genuine prerequisite.** Both marimo-pair scripts hard-require `jq` and `curl`; `curl` already shipped with Git Bash and `jq` was absent from every PATH. `winget install --id jqlang.jq --scope user` (1.8.2, hash verified by winget). Verified by *running* both scripts, not by `--version`.
4.  **opencode-marimo plugin installed from a checkout, because the npm package does not exist.** `opencode-marimo` and `@koaning/opencode-marimo` both 404 on the registry, and upstream HEAD is literally "Prepare opencode-marimo for npm publishing", so the README's `"package": "opencode-marimo"` cannot work today. Cloned to `C:\Dev\projects\opencode-marimo`; `bun install` (340 packages), `bun run build` (dist/gui-experimental.cjs), `bun run typecheck` exit 0. Source read before wiring: injects the session's notebook URL into agent context, injects `MARIMO_TOKEN` into shell env so the token never enters the transcript, hooks `session.deleted`/`session.archived`, and spawns only marimo. Added `plugins: [{ package: "C:\\Dev\\projects\\opencode-marimo" }]` to `~/.config/opencode/opencode.json` (backup `opencode.json.bak-20261117-052007`). `options.command` was deliberately omitted so the source's documented `uvx marimo` fallback applies, since `marimo` is not on PATH.
5.  **PATH ordering left alone; explicit Git Bash interpreter instead.** `(Get-Command bash).Source` returns `C:\WINDOWS\system32\bash.exe` (PATH entry 3), `C:\Program Files\Git\bin` is not on the Windows PATH at all, and WSL bash cannot read `C:/Users/...` (verified directly). Reordering to make the skill work verbatim would change `bash` machine-wide for every tool, so the decision was to invoke the scripts via `C:\Program Files\Git\bin\bash.exe`. Recorded in DevOps Guide **v2.2.1** (Supersedes 2.2.0, reviewed 2026-11-17) as a Known Gotcha plus a Troubleshooting entry, then synced to all three generated copies. User's stated reason: marimo is used heavily, but Docker/WSL tooling must not be destabilised for one skill's convenience.
6.  **Install Record written into the project, not just the transcript.** `C:\Dev\projects\opencode-marimo\INSTALL_RECORD.md` (195 lines): component table, what was done, verification evidence, the PATH decision record, per-component reversal, and caveats. Left untracked in the upstream checkout deliberately, so `git pull` never conflicts with it.

### Technical Debt Added
1.  **browse is installed but not paired.** The Chrome extension (`mfnicocicmmlkpjnaffgihfjhdgjkdjg`) is not installed in Chrome or Edge, so `browse status` reports `pairingState: not-seen` and no browser is connected. The Web Store page was opened; pairing is automatic once the extension loads, fallback is `browse pair`.
2.  **Plugin load is unverified.** Static checks all pass (typecheck, JSON schema, both exports, `uvx marimo 0.25.2`, both skill scripts exit 0), but nothing confirms the Desktop side pane until OpenCode Desktop restarts — deliberately not done, because the running session hosts this agent. Verify `/marimo` and `logs\<timestamp>\main.log` after restart.
3.  **Version pin mismatch: `@opencode/plugin@2.2.5` vs Desktop 2.3.0.** Upstream pins 2.2.5 and declares "2.2.5+"; typecheck passes against it. If the pane silently fails to appear this is the first thing to bump, then rebuild.
4.  **The new gotcha's Docker wording overstates the risk.** Docker Desktop's engine starts via its own service and `wsl.exe` and never resolves `bash` from PATH, so the real exposure is tooling that calls bare `bash` expecting Linux semantics. A tightening edit was proposed; the user wrapped up before deciding. Wording is still as written. **Resolved 2026-11-29:** reworded in guide v2.2.1 so Docker Desktop is no longer the named exposure (commit 186766b).
5.  **No `bash` shim is possible.** `_bin` is PATH entry 23, behind `system32` at 3, so a shim named `bash` there never wins resolution. Only PATH reordering or a per-call interpreter path works; the per-call prefix (`cmd /c "set PATH=...&& bash ..."`) is the sanctioned middle ground.
6.  **Pre-existing uncommitted WIP in PromptKit, left alone.** `CHANGELOG.md` already carried an uncommitted `[2.1.7]` entry (the v2.2.0/uv work) before this session; `[2.1.8]` was added above it and **nothing was committed**, to avoid sweeping another session's WIP into this one. The 2026-09-14 CRLF-churn debt also recurred across the five generated Constitution targets.
7.  **uv tool `openai` is broken (noticed only, not touched).** `uv tool list` fails on `C:\Users\jerem\AppData\Roaming\uv\tools\openai` because its `cpython-3.14.0` interpreter is missing; uv itself suggests `uv tool install openai --reinstall`.

---

*Updated via Session Shutdown Protocol.*


## Priority archive - 2026-11-29

**2026 Q2 priorities (superseded):** Stabilize finances, improve sleep, pass AI-103 by 2026-06-30, finish P520/3090, PAOS/Obsidian-Claude PKB, and Chill/Hybrid-Loop v2. Treat as one system for behavior change, local-first AI ops, and Applied/Clinical AI Engineering.

The active priorities moved to 2026 Q4 with the AI-103 deadline changed to 2026-12-31; the priority list is otherwise unchanged.
