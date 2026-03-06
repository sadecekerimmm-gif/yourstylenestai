style_rules = {
    "casual":["tshirt","jeans","sneakers"],
    "sport":["sport_tshirt","shorts","running_shoes"],
    "elegant":["shirt","slim_pants","leather_shoes"]
}

def get_style(style):
    return style_rules.get(style, style_rules["casual"])