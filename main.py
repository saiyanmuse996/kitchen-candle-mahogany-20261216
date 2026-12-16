"""Mahogany Dusk candle: soy wax, 8% fragrance, CD-16 wick."""

from pathlib import Path

WAX_G = 200
FRAGRANCE_G = {"mahogany": 6, "black teakwood": 5, "dark oak": 3, "frosted lavender": 2}

RECIPE = """Mahogany Dusk, inspired-by (original blend from public notes, not the proprietary formula)
One 75 mm jar: 200 g soy wax, 16 g fragrance (8% load) split mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g; one CD-16 wick (about 0.5 g with its tab), centred and held straight.
Melt the wax to 75 C in a bain-marie. Cool to 60 C, add the fragrance, stir slowly for 2 minutes. Pour at about 55 C, tap the jar to release bubbles, and cool undisturbed for 24 hours. Cure 10 days before the first burn so the woods settle under the lavender.
Safety: trim the wick to 5 mm before each burn, burn at most 4 hours, never leave it unattended, and stop when 10 mm of wax remains."""


def load_percent():
    total = sum(FRAGRANCE_G.values())
    assert total == 16 and len(RECIPE) <= 1000
    return total / WAX_G * 100


def pour():
    load = load_percent()
    jar = Path("/output")
    try:
        jar.mkdir(parents=True, exist_ok=True)
    except OSError:
        jar = Path("output")
        jar.mkdir(exist_ok=True)
    target = jar / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8")
    print(f"Mahogany Dusk poured: {load:.0f}% load, {len(RECIPE)} chars -> {target}")


if __name__ == "__main__":
    pour()
