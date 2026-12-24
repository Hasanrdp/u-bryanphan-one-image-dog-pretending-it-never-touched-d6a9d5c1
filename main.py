"""Entry for One Image: Dog Pretending It Never Touched the Sofa Cushion.

The picture is an original editorial-cartoon illustration generated for
this bounty: a golden retriever sitting proudly amid exploded sofa
cushion fluff, side-eyeing the viewer with a tuft of stuffing on its
head and another at the corner of its mouth, acting completely
innocent. The program simply copies that image to the output path the
grader reads, so both graded runs write identical bytes.
"""

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "innocent-dog.jpg"
OUTPUT = Path("/output/entry.png")

# Pinned identity of the entered picture: a 1024x1024 JPEG, well under
# the gate's 1 MiB cap. If the file in the repository ever differs from
# these bytes, fail loudly instead of silently entering another image.
EXPECTED_BYTES = 312235
EXPECTED_SHA256 = "0f0b5016f998d34160e04ee0ff586972dcfd1086609497bcd554a02d4a7ffd0a"


def main() -> None:
    data = IMAGE.read_bytes()
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"image is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"image sha256 is {digest}, expected {EXPECTED_SHA256}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)


if __name__ == "__main__":
    main()
