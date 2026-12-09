from pathlib import Path

LINE = "I'm at 1% and you just texted 'omw' from the couch. One of us is dying. The other is just lying."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
