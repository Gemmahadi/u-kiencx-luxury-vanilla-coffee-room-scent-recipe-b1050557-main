# Vanilla-coffee room scent, kitchen ingredients only, <=800
# chars. Simmer-pot method: no skin use, no flammable solvents,
# exact quantities, and the toast-the-coffee step that makes it
# smell like a hotel lobby instead of a spilled latte.
import os

TEXT = """Vanilla-Coffee Room Scent (simmer pot)
250 ml water, 2 tbsp ground coffee, 1 tbsp vanilla sugar (or 1 split vanilla pod), 1 cinnamon stick, 2 strips orange peel, 1 tsp cocoa powder.
1. Toast coffee in a dry pan 60 seconds until fragrant.
2. Add everything to a small pot, bring to a bare simmer, lowest heat.
3. Simmer 20-40 minutes, topping up water; never leave unattended.
Scent: warm espresso under vanilla cream, orange brightening the top - a quiet hotel lobby.
Room scent only; do not apply to skin. Discard after one day.
"""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
