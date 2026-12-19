# Installing Miku-FM

**1.0 is under review.** Earlier builds ran on an FM-1. The 1.0 install, recovery and upgrade paths still need
physical testing. Check the displayed version and read the rescue instructions before installing.

## Before you start

- Back up what you care about. Miku-FM does not read other firmwares' projects or samples, and saving replaces the
  settings other Felucca-family firmwares keep in the same flash sector (see the README).
- Use Chrome or Edge (Web MIDI). Close other MIDI apps and disconnect other devices, including any in update mode.
- Leave any "bootloader" option of an installer **off**.

## In the browser (the site's Install button)

Open https://michaelaperry.github.io/MIKU-FM1/install.html in Chrome or Edge, connect the FM-1 by USB (a data cable,
directly), press **Install Miku-FM** and allow MIDI when asked. The page checks the package's identity before it starts,
shows the progress, and checks the identity the FM-1 reports after the restart. Keep the cable connected while writing. If the installer reports a lost connection, reconnect and retry the same
package. If the version cannot be verified, check the device identity before retrying. The same page returns the FM-1 to the official V15 (select the unmodified
`FM-1.fwsc` from M-VAVE; the browser checks its SHA-256). The installer code is Felucca's web installer (`site/js/`,
GPL-3.0-only), the browser side of the protocol Dinghy's `fm1_install.py` speaks. On a main update the site uses the latest published package.
A manual development deployment can carry an explicitly marked development build.

## With the FM-1 Firmware Hub (once listed)

Open https://thefirmwarehub.com, press **Connect FM-1**, find Miku-FM and press **Install**.

## From a release, with Dinghy's installer

Download `miku-fm-X.Y.fwsc` from the [releases](https://github.com/MichaelAPerry/MIKU-FM1/releases) and compare its
SHA-256 (`sha256sum miku-fm-X.Y.fwsc`) with the line for it in `SHA256SUMS` (that file names the builder's path, so
`sha256sum -c` does not find the file; compare the hash itself). Then, with Python 3 and `pip install mido python-rtmidi`:

```sh
git clone https://github.com/zvenson/dinghy && cd dinghy
python3 tools/fm1_install.py --info                 # what runs on the connected FM-1
python3 tools/fm1_install.py miku-fm-X.Y.fwsc       # asks before it writes, then restarts into Miku-FM
```

## Going back

Install another firmware the same way (the Hub, or `fm1_install.py` with its package). Miku-FM carries Dinghy's
update loader, so the Hub reaches it like any other firmware.

## If it does not start

Hold **OCT−** while switching on: the USB rescue, no sound, only the updater. Install a working firmware from there.
After two crashes at boot the FM-1 goes there by itself.

Miku-FM's identity is `FM-1_39XXYYZZ` (version digits). The Hub resumes an interrupted install only for
`FM-1_9NN` identities; if an install of Miku-FM is cut off, install again, and if the FM-1 does not start, use
the USB rescue.
