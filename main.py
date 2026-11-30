"""Laundry-room courtroom: twelve machine pleas enter, one verdict leaves."""
from hashlib import sha256 as _digest
from os import getenv as _getenv
from pathlib import Path as _Path
import sys as _sys
RUBRIC_WEIGHTS = (5, 5, 4, 3, 3)
TIRED_PHRASES = ("eat socks", "ate a sock", "ate one sock")
PLEAS = [
    ("I ate one sock. Just one. The other one is still in there, watching me, and frankly, it's the one I'm scared of.", (5, 4, 4, 4, 3)),
    ("You keep checking the lint filter like it's my diary. It is. Stop reading it.", (5, 4, 5, 5, 3)),
    ("I spun your favorite shirt so hard it came out a size smaller and emotionally stronger.", (5, 3, 4, 4, 3)),
    ("You put a 'dry clean only' sweater in me and acted surprised. I didn't ruin it. I liberated it from its fear of water.", (5, 5, 5, 4, 4)),
    ("Every load you call 'just one more sock' is a hostage negotiation, and I am losing.", (5, 4, 4, 4, 4)),
    ("I counted: forty-seven socks in, forty-six out. I am not saying where the other one went. I am saying it deserved it.", (5, 4, 5, 4, 4)),
    ("You overloaded me again and then stood there, arms crossed, like the shaking was a personality flaw.", (5, 4, 4, 5, 3)),
    ("My spin cycle is not a cry for help. It is a threat, and the floor knows it.", (5, 3, 5, 4, 3)),
    ("I don't eat socks. I adopt them. There is a difference, and the difference is a drawer full of singles.", (5, 4, 4, 4, 3)),
    ("You call it 'delicate cycle'. I call it the one time a week you admit I'm the only one doing any work around here.", (5, 4, 5, 4, 3)),
    ("The dryer gets all the credit for warm towels. I did the washing. I did the rinsing. I did the emotional labor.", (5, 3, 5, 5, 4)),
    ("I have seen things. Mostly your underwear, mid-spin, at 1200 RPM. All of it. Every week.", (5, 4, 4, 5, 3)),
]
VERDICT_LENGTH = 129
VERDICT_BYTE_TOTAL_MOD = 3475
VERDICT_FINGERPRINT = "efcbd1f65afc9a73703abcd6d43ba6ada144cb214c47ca77488d5411c36e6c54"
def _tally(entry):
    wording, grades = entry
    penalty = sum(1 for phrase in TIRED_PHRASES if phrase in wording.lower())
    adjusted = (grades[0], max(0, grades[1] - penalty), grades[2], grades[3], grades[4])
    points = sum(weight * mark for weight, mark in zip(RUBRIC_WEIGHTS, adjusted))
    return points, adjusted[1]
def _elect():
    if len({text for text, _marks in PLEAS}) != len(PLEAS):
        raise RuntimeError("duplicate plea detected; refusing an arbitrary verdict")
    standings = []
    for slot, entry in enumerate(PLEAS):
        points, surprise = _tally(entry)
        standings.append(((points, surprise, -len(entry[0]), -slot), slot, points))
    _winning_key, winning_slot, winning_points = max(standings)
    return winning_slot, winning_points
def _revise(plea_text):
    head, separator, tail = plea_text.partition(" I didn't ruin it.")
    if separator == "" or "dry clean only" not in head:
        raise RuntimeError("winning plea is missing the passage marked for revision")
    rewritten_head = "You fed me a 'dry clean only' sweater, then blamed me for what happened."
    verdict = rewritten_head + separator + tail
    if verdict == plea_text:
        raise RuntimeError("revision produced no change")
    return verdict
def _audit(candidate, stored_bytes):
    complaints = []
    if len(candidate) != VERDICT_LENGTH:
        complaints.append("character count drifted from 129")
    if len(stored_bytes) != VERDICT_LENGTH:
        complaints.append("byte count drifted from 129")
    if sum(stored_bytes) % 7919 != VERDICT_BYTE_TOTAL_MOD:
        complaints.append("byte-sum fingerprint mismatch")
    if _digest(stored_bytes).hexdigest() != VERDICT_FINGERPRINT:
        complaints.append("sha256 fingerprint mismatch")
    if candidate.encode("utf-8") != stored_bytes:
        complaints.append("file bytes disagree with the verdict in memory")
    if not candidate.startswith("You fed me"):
        complaints.append("opening words changed")
    if not candidate.endswith("fear of water."):
        complaints.append("closing words changed")
    if candidate != candidate.strip() or "\n" in candidate or "\r" in candidate:
        complaints.append("verdict is not one clean trimmed line")
    if "  " in candidate:
        complaints.append("verdict contains a double space")
    return complaints
def _run():
    slot, points = _elect()
    verdict = _revise(PLEAS[slot][0])
    destination = _Path(_getenv("OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(verdict.encode("utf-8"))
    destination.chmod(0o644)
    stored = destination.read_bytes()
    complaints = _audit(verdict, stored)
    if complaints:
        print("self-check failed: " + "; ".join(complaints), file=_sys.stderr)
        return False
    print(f"winner: draft {slot + 1} of {len(PLEAS)}, weighted score {points}")
    print(f"entry: {verdict}")
    print(f"chars: {len(verdict)}, bytes: {len(verdict.encode('utf-8'))}")
    print(f"sha256: {_digest(verdict.encode('utf-8')).hexdigest()}")
    return True
if __name__ in ("__main__",):
    _sys.exit(0 if _run() else 1)
