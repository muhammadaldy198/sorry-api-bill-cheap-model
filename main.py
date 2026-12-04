import os

MESSAGE = (
    "I spent the month's API budget overnight asking the expensive "
    "model if the cheap one would do. It said no."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 140
    assert len(MESSAGE.split()) <= 20
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
