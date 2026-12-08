"""Best AI Shorts Formula v2 - Lock Hook, Caption & Retention.

Second-variant entry for make.fun competition
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

Genuinely different from v1: result-first paradox hook (red balance shown
before the claim, not a question), 2-word chunk captions center-screen with
P&L colour coding (not word-by-word lower-third), a 6-second-act retention
map with re-hooks at 9/15/21 (not a timestamp list), a different tool chain
(Claude / PlayHT Ryan / VN / 60fps), and a running-ledger series carry
(every Short opens on yesterday's closing balance).

Rev 2: hook now opens on the example's alarm beat (alarm+red balance,
not just the balance), hook line tightened to the paradox
("won overnight, still lost"), caption placement shortened, series carry
renamed to the rolling ledger; 291 -> 277 chars, inside the 1-280 gate.
"""

import os

ENTRY = (
    "H:0-2 alarm+red balance,'My AI won overnight, still lost.' "
    "C:2-word caps,mid,Bebas,red=loss/green=win. "
    "R:3-8 rules,9-14 02:00 win,15-20 03:30 crash,21-26 05:00 save,"
    "27-30 ledger,'tomorrow same time?' "
    "T:Claude,PlayHT Ryan,VN,9:16/60fps. "
    "S:ledger rolls;open on yesterday's close."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # gate requires valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
