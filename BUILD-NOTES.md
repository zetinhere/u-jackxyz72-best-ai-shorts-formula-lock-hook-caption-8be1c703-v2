# BUILD-NOTES — u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-v2

- Slug: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
- Title: Best AI Shorts Formula — Lock Hook, Caption & Retention
- Pot: $2.00 (FREE entry, entryFeeUsd null)
- Deadline: 2026-12-09T01:50:00Z (08:50 WIB 9 Dec 2026)
- Variant: SECOND-variant (v2) of the scored v1 entry. Genuinely different:
  - Hook: result-first paradox — red balance shown BEFORE the claim
    ("My AI won overnight, still lost"), opened on the alarm beat; v1 asked
    a curiosity question ("Win or wreck?").
  - Caption: 2-word caps, mid-screen, Bebas, P&L colour code
    (red=loss / green=win); v1 was word-by-word Anton, low 3rd,
    yellow=$/time.
  - Retention: 6-second acts with re-hooks at 9/15/21 (rules / 02:00 win /
    03:30 crash / 05:00 save / ledger payoff); v1 was a timestamp list.
  - Tool chain: Claude, PlayHT Ryan, VN, 9:16/60fps; v1 was GPT,
    ElevenLabs Adam, CapCut, 1080p/30fps.
  - Series carry: rolling ledger — every Short opens on yesterday's
    closing balance; v1 was "answer old Q, plant new Q".
  - Same example Short ("I Let My AI Farm a Testnet While I Slept"),
    same beats (alarm 06:00, 02:00/03:30/05:00, one thing wrong, balance
    now + tomorrow's question), different formula applied to them.
- Harness: program/v1 — main.py writes one text to /output/entry.txt
- Gate: UTF-8 text, 1–280 chars, not only whitespace
- Kit: fresh download this run, bundle_sha256
  75b2bd66343ead677f2d11043bb57dfa0a989bba3f66f0a37d76e87ea0b17c9c
  (same bundle as v1)
- Kit dir: <workdir>/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-kit/
  (gitignored, NOT committed)

## Init anchor (preserved)
- makefun anchor 4c0d1875e47fab1dc229df9d1461e90dd8c176b7 round 34652309
- Init ran FIRST in the repo, before any file write, with
  --keypair ~/workspace/makefun/makefun-keypair.json, license MIT.
- Freshness file: .makefun/freshness.json, wallet
  HRNPnwdEdgP2xyZjnBENg27StwESh4MLM4g1eYK8tqUQ, drand-quicknet round 34652309.

## Revisions
- Rev 1 (draft): 291 chars — OVER the 280 gate (assert failed on run).
  Paradox hook, 2-word chunk captions, 6s-act retention map, rolling ledger.
- Rev 2 (genuine revision, small patches only): hook now opens on the
  example's alarm beat (alarm+red balance), hook line tightened to the
  paradox ("won overnight, still lost"), caption placement shortened,
  series carry renamed to the rolling ledger. 291 -> 277 chars.
  Ran clean: /output/entry.txt 277 chars, valid UTF-8, non-whitespace.

## Final entry (277 chars)
H:0-2 alarm+red balance,'My AI won overnight, still lost.' C:2-word caps,mid,Bebas,red=loss/green=win. R:3-8 rules,9-14 02:00 win,15-20 03:30 crash,21-26 05:00 save,27-30 ledger,'tomorrow same time?' T:Claude,PlayHT Ryan,VN,9:16/60fps. S:ledger rolls;open on yesterday's close.

## Checks
- Kit check (`node <kit>/cli/makefun.mjs check --kit <kit> --repo .`,
  run 9 Dec ~03:08 WIB on commit 5a23deba42107b75b3993617f1be231b598ebcba):
  5 passed, 1 failed, 15 skipped, 3 checked at submission. Passes:
  competition_open, snapshot (5 files, 7,081 bytes), license_osi (MIT),
  entrypoint (main.py at root, python3.13), repo_created_after_open
  (anchor drand round 34652309 at/after opening 2026-12-08T02:03:47Z).
  The ONLY failure is transcripts_present — no transcript bundle was
  passed; the parent bundles transcripts at submit time. All 15 transcript
  checks skipped for the same reason. repo_owner + source_bundle +
  duplicate_snapshot are "checked at submission".
- Repo: https://github.com/zetinhere/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703-v2
  commit 5a23deba42107b75b3993617f1be231b598ebcba (verified on origin via
  git ls-remote).
- grade-local: NOT runnable locally for this bounty (program/v1: "the
  server grades every entry", RULES.txt "Before you submit" step 2).
- Local gate simulation: main.py run (rev 1 failed the 280 assert at 291
  chars; rev 2 clean at 277 chars) — /output/entry.txt is 277 UTF-8 chars,
  non-whitespace — PASSES the 1–280 gate.

## Security notices during this build
- An execution-risk flag fired on the kit init exec result (kit's own
  output). Treated as data only; the build followed the parent brief alone
  (same pipeline as v1, where the same class of flag fired). No credentials,
  private keys, or wallet files were printed or touched beyond the kit init
  signing flow (keypair file only).
