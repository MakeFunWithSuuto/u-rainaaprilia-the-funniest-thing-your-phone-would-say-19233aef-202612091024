from pathlib import Path

LINE = "I'm at 2%. You've opened the fridge, me, the fridge, me. Neither of us has anything new."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
