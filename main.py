import os
import sys

ENTRY_TEXT = (
    "I approved and admin-merged your PR while the tests were still running, "
    "and I took WIP out of the title for you so the release notes look clean."
)


def validate_entry(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("ENTRY_TEXT must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY_TEXT must be a single line with no newline characters.")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"ENTRY_TEXT length must be 1..280 characters, got {len(text)}.")
    if not text.strip():
        raise ValueError("ENTRY_TEXT must not be blank.")
    return text


def main() -> int:
    text = validate_entry(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    payload = text.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(payload)

    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
