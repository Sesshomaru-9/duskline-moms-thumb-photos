import os
from pathlib import Path

ENTRY = (
    "HI HONEY IT'S MOM. TRIED TO SEND A HEART BUT SENT MY LOCATION, "
    "47 PHOTOS OF MY THUMB, AND 'OK' TO PASTOR. CALL ME."
)


def validate_entry(text: str) -> str:
    if not text.strip() or "\n" in text or len(text) > 120:
        raise ValueError("entry must be one non-empty line of at most 120 characters")
    return text


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return
    out = Path(output_dir)
    if not out.is_dir():
        return
    (out / "entry.txt").write_text(validate_entry(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
