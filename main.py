"""Tall, tender pancakes from one cookable sentence."""

from pathlib import Path

LINE = (
    "Whisk 2 cups flour, 1 tbsp baking powder, 2 tbsp sugar, 1 tsp salt, "
    "1.5 cups buttermilk, 2 eggs, 3 tbsp butter till just lumpy; rest 10 "
    "minutes, cook medium-low till bubbles stay open, flip once."
)
GATE = 200


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
