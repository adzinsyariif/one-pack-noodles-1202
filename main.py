#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry writer."""
import os

ENTRY = """Miso-Peanut Charred Scallion Bowl (1 pack, serves 1)

Broth boost: 400ml water + flavour packet + 1 tbsp white miso + 1 tbsp smooth peanut butter + 2 tsp black vinegar + 1 tsp soy sauce + 1 tsp sugar + 2 tsp chilli crisp oil.
Protein: 80g cooked chicken, shredded.
Vegetables: 60g bok choy, halved; 40g sweetcorn; 2 spring onions, sliced.
Egg: 1 egg.
Toppings: 1 tsp toasted sesame seeds, 1/2 sheet nori torn, lime wedge.

1. Boil egg 6.5 min on high, chill in cold water, peel, halve.
2. Heat 1 tbsp oil medium-high 1 min, char spring onion whites 2 min until blackened. Add garlic if using.
3. Add water, miso, peanut butter, packet; simmer medium 2 min, stir smooth.
4. Add noodles, bok choy, sweetcorn; cook 2.5 min medium. Stir in vinegar, soy, sugar, chilli oil.
5. Bowl noodles first, pour broth over. Top chicken, egg, greens, sesame, nori, lime.

Variations: A) Swap chicken for 80g firm tofu crisped 4 min. B) Add 1 tsp gochujang for smoky heat, skip chilli oil.
Tips: 1) Cook noodles 30 sec under pack time so they stay springy. 2) Add vinegar/lime last to keep acid bright. 3) Keep toppings dry and add at table so nori stays crisp.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
