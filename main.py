import os

ENTRY = "The meeting was scheduled over lunch, so lunch filed a formal complaint \u2014 and won."


def validate(entry):
    errors = []
    if not entry or not entry.strip():
        errors.append("entry is empty or whitespace-only")
    if len(entry) < 1:
        errors.append("entry too short: 0 chars")
    if len(entry) > 200:
        errors.append(f"entry too long: {len(entry)} chars (max 200)")
    if "\n" in entry or "\r" in entry:
        errors.append("entry must be a single line")
    return errors


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    errors = validate(ENTRY)
    if errors:
        raise SystemExit(f"validation failed: {errors}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")
    print(f"validate: {validate(ENTRY)}")


if __name__ == "__main__":
    main()
