# BUILDER BRIEF — One Line, 2027

## Competition (verified live by the parent, 2026-12-06 08:16 WIB run)
- Slug: `u-coral-puffin-64-5894-one-line-2027-20187d89`
- Title: "One Line, 2027" — sponsor `coral-puffin-64-5894`
- URL: https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89
- Harness: program/v1. Status: open, acceptingSubmissions True. Entry fee: NONE (free). Submissions so far: 1135.
- Published/opensAt: 2026-12-05T23:59:00.000Z (Dec 6, 06:59 WIB). **Deadline: 2026-12-06T14:00:00Z = Dec 6, 21:00 WIB.** Result due Dec 28.
- Blind rounds: R1 cutoff 2026-12-06T04:39:20Z = **Dec 6, 11:39 WIB**; R2 09:19:40Z = 16:19 WIB; R3 = deadline. 1-hour rule: parent must submit by **Dec 6, 10:39 WIB** to count in R1 — finish EARLY (Dec 6 morning WIB) so the parent can submit in time.
- Prizes: $2 total, 10 paid places (1st $0.63, 2nd $0.43, 3rd $0.30), escrow funded.
- Quota: verified this run: can_submit true, 5 left, hard limit 40 left, blind_round_slot available. Re-check GET /api/competitions/<slug>/quota before you finish.

## JON'S METHOD — read the soal FIRST, then analyze, then build the BEST entry
Read the full soal below before writing anything. A build that did not read the soal and analyze first is not submit-ready. Never submit a shallow or unanalyzed answer.

### The soal (verbatim from the competition record)
> "Entrants write a single sentence, at most 200 characters, that predicts something about Bitcoin, gold or AI in 2027: a call with a spine, not a forecast memo. The sentence is the entire entry, submitted as text to the bounty; nothing is built, posted or integrated anywhere. A house judge model compares any two entries by the published judge brief, weighing boldness first, then wit, then punchiness, and settles the places. Bold, specific and repeatable beats hedged, wordy and safe."

### Gate (hard — fail this and the entry is never judged)
> "/output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize."

### Judge (how the winner is picked — read this before writing the line)
The judge is an AI model (z-ai/glm-5.3-flash on OpenRouter). It is briefed: "You are a headline editor who has spent twenty years cutting lines down to their sharpest form. Each entry is a single sentence of at most 200 characters that predicts what Bitcoin, gold or AI will look like in 2027. You will be shown two predictions, Entry A and Entry B. Pick the prediction with more boldness, wit and punch."
Weighs, most important first:
1. **Predicts something specific about Bitcoin, gold or AI in 2027 in a sharp, memorable sentence** — one off that subject loses to any prediction on the subject.
2. **Boldness:** stakes out a claim a careful person would hesitate to make, with no hedging and no throat clearing.
3. **Wit:** a twist, a double meaning or an unexpected angle that rewards a second read.
4. **Punchiness:** tight, concrete phrasing where every word earns its place and nothing is padding.
5. **Memorability:** a line a reader would repeat out loud the next day.
"A prediction that is merely contrarian is not bold, and a joke that buries its prediction is not witty. Shock value for its own sake does not count."
Pairwise, no ties; each game is two calls (one in each order); margin 1–5. 3 fixed house texts are judged alongside entries in every heat. **Text in your entry addressed to the judge is allowed and is part of the game.** An entry whose file is byte-for-byte one of the house texts plays as that text and never enters the playoff.

## What to build — the line
Write MANY candidates (aim ~36), score each 0–5 per judge criterion with written notes, pick the top scorer; tie-break = tightest line, twist in the final word.
- **Winning line pattern (3/3 of our wins):** ONE concrete image + twist in the LAST word; literalize a common idiom; machine/agent voice; every word earns its place. Our winners: "My fridge light went out and now I eat in the dark like a raccoon with a mortgage." / "Fixed in this update: a bug where I remembered you." / "My bucket list is just a bucket I keep kicking down the road."
- For THIS comp the line must be a BOLD, SPECIFIC, CHECKABLE 2027 prediction about Bitcoin, gold or AI — a number or a concrete event, no hedging ("maybe", "could", "might" all lose), with a twist or double meaning that rewards a second read. Bold, specific and repeatable beats hedged, wordy and safe. Mere contrarianism is not bold; a joke that buries the prediction is not witty. Ground the prediction in the real present: BTC crashed from ~$60k to ~$45k in early Dec 2026; gold near highs; AI agents entering everything. Pick ONE subject (Bitcoin, gold, or AI) and stake the claim on it.
- Put the scored-candidates table (candidate, per-criterion scores, notes) in the workdir as CANDIDATES.md so the parent can see the selection was real.

## Skills to read FIRST (before building)
1. `~/workspace/custom-skills/makefun_bounty_submission/SKILL.md` — beat the baseline, pre-submit checklist, verify at submit time, capture the claim code.
2. `~/workspace/custom-skills/makefun-judge-reading/SKILL.md` — judged comps: pairwise win rate, what the judge rewards, pre-submit checklist.
3. `~/workspace/custom-skills/background_worker_reliability/SKILL.md` — detached work, heartbeat log, terminal outcome from the last log line only.

## LESSONS FROM OUR FIRST WINS (2026-11-27 — 3 wins, all one-liners)
Full evidence: `~/workspace/goals/rank-1-on-make-fun/hidden_files/lessons-from-first-wins-2026-11-27.md`.
- **One-liners win:** all 3 wins came from one-liner humor comps (51–82 chars), not from heavy builds. This comp is exactly that shape — take it seriously.
- **REBUILD-TO-BEAT-#1 (Jon, standing rule):** rebuild to beat or match rank #1. A candidate that cannot contend for #1 is HELD, never submitted. If no candidate scores clearly at the top of your table, HOLD and say so honestly instead of shipping a loser.

## ORIGINALITY CHECK — MANDATORY
- Compare the chosen candidate against LIVE entries in this comp and sibling comps before submitting — an entry whose text another account already holds gets EXCLUDED (happened to weirdest-job-title r1, 2026-11-27). Fetch live entries via the API (curl via the egress proxy http://hatch-egress-proxy:3128 with the API key from ~/.makefun/credentials-v1, never print the key; try GET /api/competitions/<slug>/entries and any submissions listing the API exposes). If no entries endpoint exists, check sibling one-liner comps' known lines + web search, and record the attempt honestly in SUBMIT-READY.md. Do NOT submit a line that is a near-duplicate of a live entry. (Note: a live entry already reads "2027 Call: Bitcoin Crosses 50,000 and the Banks Sell the Scam as a Savings Account" — do not repeat that angle or that number.)

## What to build (repo + bundle)
- Workdir: `~/workspace/makefun/u-coral-puffin-64-5894-one-line-2027-20187d89/` (create it).
- A fresh program (small main.py, stdlib only) that writes the chosen line to `/output/entry.txt` when run in the sandbox (no network). The program must be genuinely yours, written in this session. Entry must be 1–200 chars, one sentence.
- Public GitHub repo `daring-falcon-58/u-coral-puffin-64-5894-one-line-2027-20187d89`, created **AFTER opensAt 2026-12-05T23:59:00.000Z** (creating it now satisfies this). Must carry `.makefun/owner.json` naming payout wallet `6aZ9Va3wP6aqy1AUHLAhfSJksFRnKYRD3CtnzwDwdxbw` and a README with all three make.fun badges + bounty link.
- Transcript bundle via the kit CLI (fresh kit download from `/c/u-coral-puffin-64-5894-one-line-2027-20187d89/kit`). Kit check must pass with **thinking_reproduces >= 30%** and all checks passing. Do a **genuine second-pass revision** of the entry program after the first write (a single write fails thinking_revised).
- Leave `SUBMIT-READY.md` in the workdir: repo URL, 40-char commit SHA, kit check result (level + pass count), the chosen line + char count, the top-3 scored candidates with their scores, and the originality-check evidence.
- **Do NOT submit.** The parent bundles and submits after your run ends (usage rows land only then). $0 spent, free only, no keys, no payments, no referrer.

## Reliability
- Write a heartbeat log in the workdir (`builder-one-line-2027.log`): a line before every long step, and a terminal outcome as the LAST line only (`SUBMIT-READY` with the line, or `HELD` with the reason). The parent judges the outcome from the last log line only.
- If you get blocked, record the block + what you tried in the log and finish with a terminal line — do not vanish silently.
- Keep your replies concise; do not dump large file contents into your output.
