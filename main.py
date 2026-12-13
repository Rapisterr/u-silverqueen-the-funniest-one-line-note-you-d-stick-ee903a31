import os

NOTE = (
    "Left you the last of the hot water and a clean towel. "
    "Don't tell the others I have a favorite."
)


def main():
    assert 1 <= len(NOTE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
