# SPDX-License-Identifier: MIT
"""Check the recorder's key sequence and stills without encoding a trailer."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "video"))
from walkthrough import timeline

for version, phrase in (("0.7", False), ("0.8", False), ("0.9", True), ("1.0", True)):
    keys, captions, stills = timeline(Path(f"miku-fm-{version}.fwsc"))
    assert captions[0][2] == captions[-1][2] == "Miku-FM " + version
    assert all(a[1] == b[0] for a, b in zip(captions, captions[1:]))
    pages = "STAGE DANCE SONG PATTERN MIXER GEN LYRICS".split()
    if phrase:
        pages.append("PHRASE")
    pages += ["LOOK", "LIBRARY", "BANK"]
    assert ("phrase.png" in stills) == phrase
    for name, ms in stills.items():
        page = "STAGE"
        for event in keys:
            t, key = event.split(":", 1)
            if int(t) > ms:
                break
            if key == "HOME":
                page = pages[(pages.index(page) + 1) % len(pages)]
            if key == "EDIT" and page in ("DANCE", "LOOK"):
                page = "LOOK" if page == "DANCE" else "DANCE"
        assert name.startswith(page.lower()), (version, name, page)
