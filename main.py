from pathlib import Path

LINE = "Storage full. You kept 14,000 sunsets, 3 photos of your kids, and a 4-minute video of your thumb. I'm not judging. I'm just full."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
