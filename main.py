"""Best AI Shorts Formula — make.fun entry program.

Writes one compact AI Shorts formula to entry.txt: a result-first
0-2s hook lock, a concrete caption system, and a second-by-second
retention map with re-hooks and a payoff loop, applied beat-by-beat
to the example Short "I Let My AI Farm a Testnet While I Slept"
(B1 06:00 alarm+wallet, B2 agent acts 02:00/03:30/05:00, B3 fail,
Final balance + tomorrow's question), closing with how the three
parts lock. Tool chain and exact settings make it rerunnable.

Gates (all must pass, else exit 1): non-empty; not only whitespace
(strict: any whitespace-only or control-char content rejected);
single line (no newline/carriage return, no Unicode line/paragraph
separators U+2028/U+2029); no control characters (C0/C1/DEL);
no zero-width/format characters (U+200B/U+200C/U+200D/U+FEFF);
no leading/trailing whitespace padding; <= 280 chars;
UTF-8 encodable. Deterministic: no network, no randomness, no clock.
Output: LINE + newline, UTF-8, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), creating the directory if needed.
"""

import os
import sys

LINE = "H[0-2s:'+$47 while I slept' 06:00 alarm+wallet] C[2-3w/line verb=yellow 54pt low-safe word-pop] R[0-2 B1>2-5 02:00>5-8 03:30>8-11 05:00 re-hooks>11-19 B3 fail>19-30 F bal+Q? loop] T[CapCut+11Labs 1.1x 1080x1920/30 -14LUFS] LOCK:hook promises,caps mute-proof,payoff loops to hook."


def check(line):
    if not line:
        return "empty"
    if not line.strip():
        return "only whitespace"
    if line != line.strip():
        return "leading/trailing whitespace"
    if "\n" in line or "\r" in line or "\u2028" in line or "\u2029" in line:
        return "not single line"
    for ch in line:
        o = ord(ch)
        if o < 0x20 or 0x7F <= o <= 0x9F:
            return "control character"
        if o in (0x200B, 0x200C, 0x200D, 0xFEFF):
            return "zero-width/format character"
    if len(line) > 280:
        return "over 280 chars"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "not UTF-8 encodable"
    return None


def main():
    err = check(LINE)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
