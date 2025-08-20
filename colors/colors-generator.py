#!/usr/bin/env python3
import os

input_file = os.path.expanduser("~/.config/colors/colors.hex")
css_output = os.path.expanduser("~/.config/colors/colors.css")

def hex_to_rgb(hexval):
    hexval = hexval.strip().lstrip("#")
    return tuple(int(hexval[i:i+2], 16) for i in (0, 2, 4))

def rgba_str(rgb, alpha):
    return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {alpha:.1f})"

colors = {}
with open(input_file) as f:
    for line in f:
        if "=" in line:
            name, hexval = line.strip().split("=")
            colors[name.strip()] = hexval.strip()

with open(css_output, "w") as f:
    f.write("/* Auto-generated theme colors */\n\n")
    for name, hexval in colors.items():
        f.write(f"@define-color {name} {hexval};\n")
    f.write("\n")

    for name, hexval in colors.items():
        rgb = hex_to_rgb(hexval)
        for i in range(1, 11):
            alpha = i / 10
            f.write(f"@define-color {name}-{i*10} {rgba_str(rgb, alpha)};\n")

