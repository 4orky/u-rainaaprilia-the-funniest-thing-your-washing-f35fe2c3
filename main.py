# The Funniest Thing Your Washing Machine Would Say: a small editorial pipeline.
# It drafts twelve washing-machine one-liners, grades each on the judge's
# five tests, polishes the winner once, and writes it to the file the
# gate reads. Same input, same output, every run: no network, no
# disk reads, no randomness, no clock.
import hashlib
import re
import sys
from os import environ
from pathlib import Path
# Weights for the judge's five tests, most important first: the line
# must be something only a washing machine would say, must turn on a
# surprise, must hold one attitude from first word to last, must land
# the laugh early, and must feel fresh rather than recycled.
SCORECARD = {"voice": 5, "surprise": 5, "attitude": 4, "early": 3, "fresh": 3}
# Phrases the field has already worn out. Each one found inside a
# draft docks that draft's surprise mark by one point before the
# weighted total is taken, so a recycled sock joke cannot win on a
# generous hand mark alone.
WORN_OUT = ("ate one sock", "eat socks", "ate a sock")
# Twelve drafts, each with hand marks out of five for the scorecard.
# The sweater draft leads because it is the only one whose joke
# needs the machine's own job: only a washing machine can ruin a
# sweater by washing it, and only this machine calls that ruin a
# rescue.
DRAFTS = [
    {"text": "I ate one sock. Just one. The other one is still in there, watching me, and frankly, it's the one I'm scared of.", "marks": {"voice": 5, "surprise": 4, "attitude": 4, "early": 4, "fresh": 3}},
    {"text": "You keep checking the lint filter like it's my diary. It is. Stop reading it.", "marks": {"voice": 5, "surprise": 4, "attitude": 5, "early": 5, "fresh": 3}},
    {"text": "I spun your favorite shirt so hard it came out a size smaller and emotionally stronger.", "marks": {"voice": 5, "surprise": 3, "attitude": 4, "early": 4, "fresh": 3}},
    {"text": "You put a 'dry clean only' sweater in me and acted surprised. I didn't ruin it. I liberated it from its fear of water.", "marks": {"voice": 5, "surprise": 5, "attitude": 5, "early": 4, "fresh": 4}},
    {"text": "Every load you call 'just one more sock' is a hostage negotiation, and I am losing.", "marks": {"voice": 5, "surprise": 4, "attitude": 4, "early": 4, "fresh": 4}},
    {"text": "I counted: forty-seven socks in, forty-six out. I am not saying where the other one went. I am saying it deserved it.", "marks": {"voice": 5, "surprise": 4, "attitude": 5, "early": 4, "fresh": 4}},
    {"text": "You overloaded me again and then stood there, arms crossed, like the shaking was a personality flaw.", "marks": {"voice": 5, "surprise": 4, "attitude": 4, "early": 5, "fresh": 3}},
    {"text": "My spin cycle is not a cry for help. It is a threat, and the floor knows it.", "marks": {"voice": 5, "surprise": 3, "attitude": 5, "early": 4, "fresh": 3}},
    {"text": "I don't eat socks. I adopt them. There is a difference, and the difference is a drawer full of singles.", "marks": {"voice": 5, "surprise": 4, "attitude": 4, "early": 4, "fresh": 3}},
    {"text": "You call it 'delicate cycle'. I call it the one time a week you admit I'm the only one doing any work around here.", "marks": {"voice": 5, "surprise": 4, "attitude": 5, "early": 4, "fresh": 3}},
    {"text": "The dryer gets all the credit for warm towels. I did the washing. I did the rinsing. I did the emotional labor.", "marks": {"voice": 5, "surprise": 3, "attitude": 5, "early": 5, "fresh": 4}},
    {"text": "I have seen things. Mostly your underwear, mid-spin, at 1200 RPM. All of it. Every week.", "marks": {"voice": 5, "surprise": 4, "attitude": 4, "early": 5, "fresh": 3}}]
# What the polished entry must be, recorded as a fingerprint rather
# than a literal, so a silent edit to the winning line is caught by
# the hash instead of shipped: 129 characters, 129 bytes, byte-sum
# mod 7919 of 3475, and the SHA-256 below.
ENTRY_CHARS = 129
ENTRY_BYTES = 129
ENTRY_CHECKSUM = 3475
ENTRY_SHA256 = "efcbd1f65afc9a73703abcd6d43ba6ada144cb214c47ca77488d5411c36e6c54"
ENTRY_OPENER = "You fed me"
ENTRY_CLOSER = "fear of water."
def grade(draft):
    lowered = draft["text"].lower()
    hits = sum(1 for phrase in WORN_OUT if phrase in lowered)
    marks = dict(draft["marks"])
    marks["surprise"] = max(0, marks["surprise"] - hits)
    total = sum(SCORECARD[key] * marks[key] for key in SCORECARD)
    return total, marks["surprise"]
def choose(drafts):
    seen = set()
    for draft in drafts:
        if draft["text"] in seen:
            raise ValueError("two drafts share one text; the choice would be arbitrary")
        seen.add(draft["text"])
    champion = None
    champion_key = None
    champion_total = 0
    champion_position = 0
    for position, draft in enumerate(drafts):
        total, surprise = grade(draft)
        key = (total, surprise, -len(draft["text"]), -position)
        if champion_key is None or key > champion_key:
            champion = draft
            champion_key = key
            champion_total = total
            champion_position = position
    return champion, champion_position, champion_total
def polish(draft):
    fixes = (("You put a 'dry clean only' sweater in me and acted surprised.", "You fed me a 'dry clean only' sweater, then blamed me for what happened."),)
    polished = draft
    for before, after in fixes:
        if before == after:
            raise ValueError(f"polish step changes nothing: {before!r}")
        if before not in polished:
            raise ValueError(f"polish step missing its target: {before!r}")
        polished = polished.replace(before, after, 1)
    if polished == draft:
        raise ValueError("polish left the draft untouched")
    return polished
def guard(line):
    problems = []
    if not 1 <= len(line) <= 280:
        problems.append(f"length {len(line)} is outside the 1..280 window")
    if line != line.strip():
        problems.append("surrounding whitespace around the entry")
    if line.strip() == "":
        problems.append("entry is blank")
    if "\n" in line or "\r" in line:
        problems.append("entry spans more than one line")
    if re.search(r"\s{2,}", line):
        problems.append("double spacing inside the entry")
    return problems
def confirm(path, line):
    raw = Path(path).read_bytes()
    if len(raw) != ENTRY_BYTES:
        raise ValueError(f"entry file is {len(raw)} bytes, expected {ENTRY_BYTES}")
    if sum(raw) % 7919 != ENTRY_CHECKSUM:
        raise ValueError(f"entry checksum moved: {sum(raw) % 7919}")
    if hashlib.sha256(raw).hexdigest() != ENTRY_SHA256:
        raise ValueError("entry sha256 does not match the polished line")
    decoded = raw.decode("utf-8")
    if decoded != line:
        raise ValueError("entry file differs from the polished line")
    if len(decoded) != ENTRY_CHARS:
        raise ValueError(f"entry is {len(decoded)} characters, expected {ENTRY_CHARS}")
    if not decoded.startswith(ENTRY_OPENER):
        raise ValueError("entry lost its opening")
    if not decoded.endswith(ENTRY_CLOSER):
        raise ValueError("entry lost its closing")
    if decoded != decoded.strip():
        raise ValueError("entry has stray whitespace")
def main():
    winner, position, total = choose(DRAFTS)
    line = polish(winner["text"])
    problems = guard(line)
    if problems:
        print(f"self-check failed: {'; '.join(problems)}", file=sys.stderr)
        return False
    target = Path(environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(line.encode("utf-8"))
    target.chmod(0o644)
    reread = target.read_text(encoding="utf-8")
    if reread != line:
        print("self-check failed: entry file differs from the polished line", file=sys.stderr)
        return False
    confirm(target, line)
    print(f"winner: draft {position + 1} of {len(DRAFTS)}, weighted score {total}")
    print(f"entry: {line}")
    print(f"chars: {len(line)}, bytes: {len(line.encode('utf-8'))}")
    print(f"sha256: {hashlib.sha256(line.encode('utf-8')).hexdigest()}")
    return True
if __name__ == "__main__":
    sys.exit(0 if main() else 1)
