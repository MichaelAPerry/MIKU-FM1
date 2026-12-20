# SPDX-License-Identifier: MIT
"""Check the deployed catalog and both entry points against the actual package."""
import hashlib
import json
from pathlib import Path
import sys

site = Path(sys.argv[1])
package = site / "firmware" / f"miku-fm-{sys.argv[2]}.fwsc"
# fm1-emu reuses the previous IndexedDB package if two builds share an ID.
key = "miku-" + hashlib.sha256(package.read_bytes()).hexdigest()
catalog = json.loads((site / "fm1-emu/firmwares.json").read_text())
entry, = catalog["firmwares"]
assert catalog["default"] == entry["id"] == key
assert (site / "fm1-emu" / entry["package"]).samefile(package)
page = (site / "index.html").read_text()
for attr in ("src", "href"):
    assert f'{attr}="fm1-emu/?fw={key}"' in page, attr
