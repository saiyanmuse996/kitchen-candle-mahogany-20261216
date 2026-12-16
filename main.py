"""Mahogany Dusk: soy candle, 8% fragrance load."""
from pathlib import Path

FORMULA = 'Mahogany Dusk, inspired-by (original blend from public notes, not the proprietary formula)\nOne 75 mm jar: 200 g soy wax, 16 g fragrance (8% load) split mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g; one CD-16 wick (about 0.5 g with its tab), centred and held straight.\nMelt the wax to 75 C in a bain-marie. Cool to 60 C, add the fragrance, stir slowly for 2 minutes. Pour at about 55 C, tap the jar to release bubbles, and cool undisturbed for 24 hours. Cure 10 days before the first burn so the woods settle under the lavender.\nSafety: trim the wick to 5 mm before each burn, burn at most 4 hours, never leave it unattended, and stop when 10 mm of wax remains.'

class Candle:
    def pour(self):
        jar = Path("/output")
        try:
            jar.mkdir(parents=True, exist_ok=True)
        except OSError:
            jar = Path("output"); jar.mkdir(exist_ok=True)
        (jar/"entry.txt").write_text(FORMULA+"\n", encoding="utf-8")
        return jar/"entry.txt"

if __name__ == "__main__":
    print(Candle().pour(), len(FORMULA), "chars")
