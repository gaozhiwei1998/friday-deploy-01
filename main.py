"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 140 characters).

Eight seconds of setup, one image: your weekend plans replaced by an incident channel. It works because every engineer has lived the Friday deploy that ate Saturday, and 'scheduling' makes the self-inflicted part sting.
"""
import os

# Why this one-liner is built the way it is:
# - It reframes a deploy as a calendar decision,
#   which is exactly what it secretly is.
# - The incident channel replaces weekend plans in
#   one image every engineer has lived through.
# - Scheduling makes the pain self-inflicted, and
#   self-inflicted is where the sting lives.
# - No jargon beyond deploy and incident channel,
#   so the joke lands outside engineering too.
# - Short enough to quote in the very channel it
#   warns about, ideally on a Thursday.
LINE = "Deploying on Friday is just scheduling your weekend with the incident channel."
# Gate from the competition rules: entry.txt, 1-140 characters, UTF-8.
GATE = 140


def write_entry(line, out_dir):
    """Validate the one-liner against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 140-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
