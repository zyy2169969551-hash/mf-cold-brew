"""Cold brew concentrate recipe, written to /output/entry.txt."""

ENTRY = (
    "80g coarse-ground coffee + 800g cold water in a jar, steep 12h, "
    "filter twice. Dilute 1:1 over ice. Secret: pinch of salt, never "
    "squeeze the grounds—bitterness stays behind."
)


CHAR_LIMIT = 180


def validate(entry: str) -> str:
    if len(entry) > CHAR_LIMIT:
        raise SystemExit(f"recipe too long: {len(entry)}/{CHAR_LIMIT} chars")
    for token in ("80g", "800g", "12h", "1:1"):
        if token not in entry:
            raise SystemExit(f"missing exact measure: {token}")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
