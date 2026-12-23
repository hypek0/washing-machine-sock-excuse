# Write a short dryer-themed story to the output file.
from pathlib import Path


def main():
    fragments = [
        "Mrs. Hart, I kept the grey left sock ",
        "at 6:12 on its third spin — ",
        "it begged for asylum from the right one, ",
        "which has been seeing the dryer.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 160, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
