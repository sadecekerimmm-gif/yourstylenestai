import random
from ai.color_matcher import match_color

def generate_outfit(wardrobe):
    tops = [i for i in wardrobe if i["category"] == "top"]
    bottoms = [i for i in wardrobe if i["category"] == "bottom"]
    shoes = [i for i in wardrobe if i["category"] == "shoes"]

    if not tops or not bottoms or not shoes:
        return None

    top = random.choice(tops)
    compatible_colors = match_color(top["color"])
    compatible_bottoms = [b for b in bottoms if b["color"] in compatible_colors]

    if not compatible_bottoms:
        compatible_bottoms = bottoms

    bottom = random.choice(compatible_bottoms)
    shoe = random.choice(shoes)

    return {"top": top, "bottom": bottom, "shoes": shoe}