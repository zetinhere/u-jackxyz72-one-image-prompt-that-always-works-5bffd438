import os

# A reusable template: swap [subject] for a person, animal, object,
# street or landscape. Soft overcast light, muted colour and 35mm
# grain give any subject the same believable photographic treatment
# with no generic quality words, while the steaming chipped mug in
# front anchors the foreground and is the one detail it forces.
# Both lines together use the full 140-character gate, so the file
# is written with no trailing newline.
ENTRY = (
    "[subject] eye-level, soft overcast light, muted colour, 35mm "
    "grain, steam curling from a chipped blue mug in front\n"
    "chipped blue mug steaming"
)


def main():
    lines = ENTRY.split("\n")
    assert len(lines) == 2
    assert 1 <= len(ENTRY) <= 140
    assert len(lines[0]) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
