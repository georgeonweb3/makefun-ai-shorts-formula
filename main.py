"""AI Shorts formula entry for make.fun.

Emits a single 279-character spec line: a result-first hook locked
to the opening two seconds, a caption rule set an editor can dial
in verbatim, and a second-by-second retention map whose re-hooks
and closing payoff loop carry the example Short "I Let My AI Farm
a Testnet While I Slept" beat by beat (06:00 alarm, agent acts at
02:00, 03:30 and 05:00, one failure, final balance plus the next
day's question). A closing LOCK clause states how the three parts
hold together, and the tool chain with exact export settings makes
the whole spec rerunnable as written.

Validation rejects the text (exit status 1) when it is empty,
whitespace only, padded at either end, spread over several lines,
carrying control characters, Unicode line or paragraph
separators, invisible format characters, longer than 280
characters, or not encodable as UTF-8. The program is
deterministic and offline.
It writes the text plus a trailing newline, UTF-8 encoded, into
entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os, sys

ENTRY_LINE = "H[0-2s:'+$47 while I slept' 06:00 alarm+wallet] C[2-3w/line verb=yellow 54pt low-safe word-pop] R[0-2 B1>2-5 02:00>5-8 03:30>8-11 05:00 re-hooks>11-19 B3 fail>19-30 F bal+Q? loop] T[CapCut+11Labs 1.1x 1080x1920/30 -14LUFS] LOCK:hook promises,caps mute-proof,payoff loops to hook."

MAX_CHARS = 280

LINE_BREAKS = ("\n", "\r", "\u2028", "\u2029")
INVISIBLE_POINTS = frozenset((0x200B, 0x200C, 0x200D, 0xFEFF))


def _is_control(point):
    return point < 0x20 or 0x7F <= point <= 0x9F


def validate(text):
    if text == "":
        return "blank entry"
    if text.strip() == "":
        return "whitespace only"
    if text != text.strip():
        return "padded with whitespace"
    if any(mark in text for mark in LINE_BREAKS):
        return "spans multiple lines"
    if any(_is_control(ord(symbol)) for symbol in text):
        return "contains a control character"
    if any(ord(symbol) in INVISIBLE_POINTS for symbol in text):
        return "contains an invisible format character"
    if len(text) > MAX_CHARS:
        return "exceeds 280 characters"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "not encodable as UTF-8"
    return None


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return destination


def main():
    problem = validate(ENTRY_LINE)
    if problem is not None:
        print("invalid entry: " + problem, file=sys.stderr)
        return 1
    written = emit(ENTRY_LINE)
    print("entry written to " + written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
