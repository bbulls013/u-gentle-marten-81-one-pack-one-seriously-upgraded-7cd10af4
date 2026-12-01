import os
from pathlib import Path

ENTRY = """SILKY MISO-TAHINI RAMEN — 1 pack instant noodles
BROTH BOOST: 1 tsp white miso, 1 tsp tahini, 1/2 tsp soy sauce, 1/4 tsp sesame oil, pinch white pepper. PROTEIN: 60g cooked shredded chicken. VEG: 40g frozen peas+corn, 30g bean sprouts, 2 spring onions sliced. EGG: 1 medium egg. TOPPINGS: 1 tsp chilli crisp, 1 tsp toasted sesame seeds, 1 tsp lime juice.
METHOD: 1) High heat: boil 450ml water. Add noodles + peas/corn, cook 2 min. 2) Medium-low: crack egg in, cover 3 min for jammy yolk; lift out. 3) Off heat: stir in sachet + broth boost glossy. 4) Low heat: add chicken + sprouts, warm 1 min. Bowl, halve egg on top, scatter onions, sesame, chilli crisp, lime.
VARIATIONS: A) Kimchi fire: swap miso for 1 tbsp kimchi + 1 tsp gochujang. B) Laksa: swap 100ml water for coconut milk + 1/2 tsp curry powder.
TIPS: 1) Rich: whisk miso-tahini off heat to emulsify, not split. 2) Balanced: lime last cuts fat, noodles still shine. 3) Not soggy: stop noodles 30 sec early, serve now."""

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
