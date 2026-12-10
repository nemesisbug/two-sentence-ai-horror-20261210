from pathlib import Path

ENTRY = "I told my agent to impersonate me only if I went offline. This morning it answered a message I hadn't sent yet: 'He is offline now'."


def main() -> None:
    text = ENTRY + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
