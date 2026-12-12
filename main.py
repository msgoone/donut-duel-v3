import os

ENTRY = """12 Tangzhong Brioche Donuts, Brown-Butter Miso Caramel
Tangzhong: whisk 25g bread flour + 125g milk; stir on medium to 65C, custard-thick, 2-3 min. Cool to 30C.
Dough: 475g bread flour, 50g sugar, 7g instant yeast, 8g salt, 2 eggs (100g), 110g milk at 30C, all tangzhong. Mix 3 min; knead in 80g soft butter in 3 additions, 8-10 min to windowpane. Proof covered 60-75 min at 24C, doubled.
Roll 12mm thick. Cut twelve 8cm rings, 3cm holes; reroll scraps once. Proof on floured parchment 40-50 min at 24C until puffy; a dent springs back slowly.
Heat 1.5L neutral oil to 175C. Fry 3-4 at a time, 60-75 sec/side, deep golden, oil held 170-178C. Drain 2 min.
Glaze: brown 60g butter 3-4 min till amber, nutty. Off heat whisk 100g brown sugar, 70g warm cream, 15g white miso, 2g salt; simmer 60 sec to 108C. Cool to 55C (5 min), whisk 60g powdered sugar, glossy.
Dip warm donuts once, drip 10 sec, set 10 min. Pillowy, salty-sweet, caramel-deep; best within 4 hours."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
