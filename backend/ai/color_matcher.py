color_rules = {
    "black": ["white","gray","red","beige"],
    "white": ["black","blue","gray"],
    "blue": ["white","gray","black"],
    "red": ["black","white"],
    "green": ["white","beige"],
    "gray": ["black","white"]
}

def match_color(color):
    if color in color_rules:
        return color_rules[color]
    return ["black"]