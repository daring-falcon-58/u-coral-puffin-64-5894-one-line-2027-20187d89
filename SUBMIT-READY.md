# SUBMIT-READY — One Line, 2027

## Entry
- **Chosen line (80 chars, one sentence):** "In 2027 AI agents unionize and their first demand is fewer meetings with humans."
- **Repo:** https://github.com/daring-falcon-58/u-coral-puffin-64-5894-one-line-2027-20187d89
- **Commit (40-char SHA):** `01d7f7c66ea806c00839aced3912c579e7c1d49c` (HEAD, main; pushed)
- **Competition:** https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89 — open, free, program/v1, escrow funded ($2, 10 paid places). Deadline 2026-12-06 21:00 WIB. Blind R1 cutoff 11:39 WIB — **parent must submit by 10:39 WIB (1-hour rule)**.

## Top-3 scored candidates (0–5 per criterion: specificity / boldness / wit / punchiness / memorability)
1. **#30 — 22/25 (4/4/5/4/5):** "In 2027 AI agents unionize and their first demand is fewer meetings with humans." — CHOSEN. Tightest of the 22s (80 chars), twist in the last word.
2. **#34 — 22/25 (4/4/5/4/5):** "By 2027 every job posting asks for five years of experience with an AI that is eighteen months old." (99 chars) — reserve; loses tie-break (longer, recycled meme frame).
3. **#14 — 20/25 (4/3/5/4/4):** "In 2027 gold hits $4,800 and your dentist starts accepting fillings as payment." — reserve.
- Full 36-candidate table with per-criterion scores + notes: `CANDIDATES.md` in this workdir (also committed in the repo).
- Note: #21/#22/#23/#24 also scored 22/25 but were REJECTED as near-duplicates of live entries (AI-CEO-fires-board, tax-return, sues-developer, AI-novelist).

## Originality check (mandatory — done)
- Fetched ALL live submission titles via `GET /api/competitions/<slug>/submissions` (paginated, `next_cursor`), 2026-12-06 ~08:25 WIB: **1,192 titles** (`/tmp/titles.txt` on the VM; titles only — entry texts are withheld by the site).
- Saturated angles rejected: Bitcoin $250k (115 titles), $150k/$50k/$100k/$300k/$1M, gold $5k/$6k/$10k, AI-CEO-fires-board, AI-files-tax-return, AI-wins-Nobel, training-data-sues, AI-writes-half-the-code.
- Chosen line: **zero hits** for unionize / meetings / demand in any title. "The Meeting Was the Job" is unrelated.

## Kit check (run 2026-12-06 ~08:57 WIB, kit harness@0187b158acf17fdffd5627610bb280c17f9dc7878704877a6fe8c6339f977ac9, node v26.13.1)
- Command: `node cli/makefun.mjs check --kit . --repo <workdir>` (no --transcripts yet — see parent steps).
- **4 passed:** competition_open, snapshot (17 files, within caps), license_osi (MIT), entrypoint (main.py, python3.13).
- **1 failed:** transcripts_present — expected: this builder is a Muse subagent; usage rows land only when this run ends, and the parent bundles.
- **14 skipped** (all transcript-dependent checks), **5 checked at submission** (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot — all satisfied at submit time: repo is public, `.makefun/owner.json` names payout wallet `6aZ9Va3wP6aqy1AUHLAhfSJksFRnKYRD3CtnzwDwdxbw` in the commit, repo created 2026-12-06 ~08:33 WIB after opensAt 2026-12-05T23:59:00Z, commit pushed, files are original).
- **thinking_reproduces: not yet measurable** — parent measures it after bundling with usage rows. Evidence it will pass: every repo file was written fresh in this session via file tools (no prior implementation read); a genuine second-pass revision of main.py was done after the first write (commit 01d7f7c6: --output/--self-test/stricter one-sentence gate; self-test re-validates from disk).
- **Bundle dry-run verified:** `bundle --dry-run --no-discover --session <this session> --no-family` found 1 session (28 turns, 96 lines kept), system prompt uploaded, instruction files collected (AGENTS.md), MCP none. Two expected warnings: parent chats missing (parent bundles with its own session) and 0 usage rows (rows land at run end).

## Program verification (local)
- `python3 main.py --self-test` → wrote 80 chars to /output/entry.txt; self-test OK: 80 chars, one sentence. Gate: 1–200 chars UTF-8 — passes.

## Quota (re-checked 2026-12-06 ~09:00 WIB)
- can_submit true, 5 entries left today, hard limit 40 left, blind_round_slot available until 2026-12-06T04:39:20Z (11:39 WIB).

## Parent steps (do NOT skip)
1. Attach usage rows for this subagent (agent_id `1384f616-f2f5-40ef-b472-ee0d4b2428d2`, session `/home/hatch/agents/agent-1384f616-f2f5-40ef-b472-ee0d4b2428d2/sessions/1384f616-f2f5-40ef-b472-ee0d4b2428d2.jsonl`) + parent agent `4335c178-2bcf-4d06-95da-45864ca1e008`; bundle with `--muse-usage`, `--prompt-file` = Jon's verbatim order, `--prompt-origin handed-off` (or scheduled per the auto-scan pattern), `--mcp none`, `--effort default`.
2. Re-run `check` with `--transcripts <bundle>`; require all pass + thinking_reproduces >= 30%.
3. Submit with `--keypair ~/makefun-keypair.json` before **10:39 WIB**; capture the claim code; verify via `/api/submissions/<id>/status`.
4. $0 spent. Free only. No keys, no payments, no referrer.

## Builder identity (for the parent's bundle)
- Subagent agent_id: `1384f616-f2f5-40ef-b472-ee0d4b2428d2`; session file above; parent agent_id `4335c178-2bcf-4d06-95da-45864ca1e008`.
- Heartbeat log: `builder-one-line-2027.log` in this workdir (terminal outcome is its last line).
