"""Entry point: emit the one-line grilled cheese recipe."""

from pathlib import Path

RECIPE = (
    "Butter the outsides of two sourdough slices, pile grated sharp "
    "cheddar and a whisper of mustard between them, then griddle low and "
    "slow until the crust crackles and the cheese pulls in ribbons."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(RECIPE + "\n", encoding="utf-8")
    except OSError:
        pass  # local run without /output: the printed line is the entry
    print(RECIPE)


if __name__ == "__main__":
    main()
