#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry writer."""
import os

ENTRY = """Charred Scallion Miso-Peanut Bowl (1 pack, serves 1, 1 pot)
Broth boost: 400ml water, packet, 1 tbsp white miso, 1 tbsp peanut butter, 2 tsp black vinegar, 1 tsp sugar, 2 tsp chilli crisp.
Protein: 80g shredded cooked chicken. Veg: 60g bok choy halved, 40g sweetcorn, 2 spring onions sliced.
Egg: 1 egg. Toppings: 1 tsp sesame seeds, 1/2 nori torn, lime wedge.
1. Egg: boil 6.5 min high, chill 1 min, peel, halve (jammy yolk).
2. Pot medium-high, 1 tsp oil: char onion whites + corn 2 min till blackened. Bloom packet 20 sec.
3. Add water, miso, peanut butter; simmer medium 2 min, whisk silky.
4. Noodles + bok choy 2.5 min medium (springy). Off heat: vinegar, sugar, chilli crisp.
5. Bowl noodles, pour broth, top chicken, egg, veg, sesame, nori, lime.
Variations: A) 80g tofu crisped 4 min for chicken. B) 1 tsp gochujang for chilli crisp (smoky heat).
Tips: 1) Undercook 30 sec; carryover finishes, no sog. 2) Acid off-heat last = rich yet bright. 3) Toppings dry at table so nori stays crisp.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
