"""World News — 29 November 2026, in One Image.

Entry for make.fun's "Sum up 29 November's world news in one image" bounty.

The program writes the front page to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR when set). The image is the entry.png beside this file:
a 1024x1024 editorial front page summing up Sunday 29 November 2026 —
Spain's snap election (conservatives win, far-right Vox surges into
national government, record turnout near 79%), 140 Russian drones hitting
Ukraine's power grid as Zelenskyy offers a front-line ceasefire, Myanmar
airstrikes killing 70+ civilians at a wedding and a school, Taiwan voting
nuclear power back (7.4 million yes), and a tanker hitting a mine in the
Strait of Hormuz as Pakistan sends troops to Saudi Arabia. The front
page's hero visual is a drawn ballot box in Spain's colours.

Standard library only. No network. Deterministic: the output bytes are
exactly the bytes of entry.png, every run. The image is 1024x1024 and
under the 1 MiB limit, so the copy is byte-identical on every machine.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path


def _png_size(path: Path) -> tuple[int, int]:
    """Read width/height from a PNG's IHDR chunk (stdlib only)."""
    with path.open("rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"not a PNG: {path}")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    source_digest = hashlib.sha256(source.read_bytes()).hexdigest()
    width, height = _png_size(source)
    if (width, height) != (1024, 1024):
        print(f"bad size: {width}x{height}, want 1024x1024", file=sys.stderr)
        return 1
    if source.stat().st_size > 1024 * 1024:
        print(f"too large: {source.stat().st_size} bytes, limit 1 MiB", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    if digest != source_digest:
        print(f"mismatch: output {digest} != source {source_digest}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
