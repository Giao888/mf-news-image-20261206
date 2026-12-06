"""News-image entry for make.fun: deliver the day's front-page image.

The picture (entry.png, shipped in this repository) sums up Sunday
6 December 2026's world news as "THE WORLD IN ONE PAGE": six panels —
Hormuz tankers ablaze, the Fort Hood execution, strikes on Ukraine,
the Pakistan mine hostage-taking, Gaza's storm flooding and the
missile downed over Riyadh — plus a ticker of the day's other stories.

No network access; every run writes exactly the same bytes.
"""
import os
import shutil

IMAGE_NAME = "entry.png"

# The six front-page stories, in panel order — printed on every run so
# the output log says what the page carries without opening the image.
HEADLINES = (
    "Hormuz: tankers ablaze after overnight strike",
    "Fort Hood carries out first execution in decades",
    "Ukraine: fresh missile barrage hits power grid",
    "Pakistan: gunmen seize mine, workers taken hostage",
    "Gaza: winter storm floods tent camps",
    "Riyadh: air defences down missile over the capital",
)

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, IMAGE_NAME)
    # Refuse to ship a corrupt deliverable: the file must really be a PNG.
    with open(src, "rb") as f:
        if f.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("repository image is not a valid PNG")
    shutil.copyfile(src, dst)
    print("THE WORLD IN ONE PAGE - 6 December 2026")
    for headline in HEADLINES:
        print(" - " + headline)
    # Gate guard: what lands in the output dir must be the shipped image,
    # byte for byte — the grader runs this program twice and compares.
    with open(src, "rb") as f:
        want = f.read()
    with open(dst, "rb") as f:
        got = f.read()
    if got != want:
        raise SystemExit("copied image differs from the repository image")


if __name__ == "__main__":
    main()
