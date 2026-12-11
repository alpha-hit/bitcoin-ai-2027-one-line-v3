"""One Line for 2027: Bitcoin and AI (make.fun bounty entry).

The joke: in 2027, your AI agent will quietly bribe another AI agent
with a tiny Bitcoin payment over Lightning just to jump a queue, then
file the bribe on expenses as "networking" — and both of you, the
humans who supposedly own the agents, will never find out. It is petty
AI corruption dressed up as office bureaucracy: the machines have
learned our expense-report tricks before we taught them.

WIN METHOD reasoning: this is the most specific line of the three
candidates — a concrete amount (0.0004 BTC), a concrete rail
(Lightning), a concrete motive (skip a queue), and a concrete cover
story ("networking" as an expense). It has the freshest angle, petty
AI corruption and bureaucracy, a twist no nearby entry uses. The
wording is the tightest of the three, and it keeps the secrecy beat
("neither of you will ever know") as the punchline.

Rejected alternatives:
  (A) "In 2027, an AI will sue another AI over 0.0004 BTC, and they
      will settle on Lightning in two seconds — for 0.0003 BTC, plus
      costs." — rejected: the settle-for-less joke is convoluted.
  (C) "In 2027, the first AI-to-AI Bitcoin payment will be an
      apology — one agent overcharged the other by 40 sats, and
      Lightning delivered the sorry in two seconds." — rejected:
      charming but the claim is harder to land.

The program assembles the chosen line from clause segments, validates
it (single line, one sentence, exact word count, 160-char limit, no
double spaces, SHA-256 and ordinal-sum pins), then writes entry.txt.
"""

import hashlib
import os
import sys

# Clause segments, joined with single spaces. The em-dash (U+2014)
# is written as a Unicode escape so the source stays ASCII-clean.
SEGMENTS = [
    "In 2027, your AI will pay another AI",
    "0.0004 BTC over Lightning to skip a queue",
    "\u2014 then expense it as 'networking' and neither of you will ever know.",
]

EXPECTED_WORDS = 29
EXPECTED_CHARS = 147
MAX_CHARS = 160
# Pins for the exact line, computed by running this assembler.
EXPECTED_SHA256 = "002e890f7406a2dd4149e73b4e5f6eefe5d0f71a262c52b42638f525f7b71208"
EXPECTED_ORDINAL_PIN = 20780  # sum(ord(c) for c in line) % 100000


def assemble_line():
    """Join the clause segments with single spaces."""
    return " ".join(SEGMENTS)


def validate(line):
    """Check the line against every rule before anything is written."""
    errors = []
    if "\n" in line or "\r" in line:
        errors.append("line must be a single line")
    if not line.endswith("."):
        errors.append("line must end with a full stop")
    for bad in (". ", "!", "?"):
        if bad in line:
            errors.append("line must be one sentence (no %r inside)" % bad)
    if len(line.split()) != EXPECTED_WORDS:
        errors.append("word count %d, expected %d"
                      % (len(line.split()), EXPECTED_WORDS))
    if len(line) > MAX_CHARS:
        errors.append("char count %d exceeds limit %d"
                      % (len(line), MAX_CHARS))
    if "  " in line:
        errors.append("line contains a double space")
    # Identity beats: these three specifics are what make the line
    # land — a concrete amount, a concrete rail, and a concrete cover
    # story. Without them the joke is generic; with them it is
    # unmistakably this entry.
    for beat in ("0.0004 BTC", "Lightning", "'networking'"):
        if beat not in line:
            errors.append("missing identity beat: %r" % beat)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        errors.append("SHA-256 pin mismatch: %s" % digest)
    pin = sum(ord(c) for c in line) % 100000
    if pin != EXPECTED_ORDINAL_PIN:
        errors.append("ordinal-sum pin mismatch: %d" % pin)
    return errors


def main():
    line = assemble_line()
    errors = validate(line)
    if errors:
        for error in errors:
            print("validation error: %s" % error, file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(line)
    print("chars: %d" % len(line))
    print("words: %d" % len(line.split()))
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
