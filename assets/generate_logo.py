"""Genera un logo placeholder de lobo estilo pixel art."""

from PIL import Image, ImageDraw

# Crear imagen 64x64 con fondo transparente
img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Paleta de colores
DARK = (30, 30, 30, 255)
TEAL = (0, 212, 170, 255)
LIGHT = (200, 200, 200, 255)

# Dibujo simplificado de cabeza de lobo en pixel art (bloques 4x4)
pixels = [
    "                ",
    "    ##  ##      ",
    "   ###  ###     ",
    "  ####  ####    ",
    "  ####  ####    ",
    "  ##########    ",
    "  ##########    ",
    "  ##########    ",
    "   ########     ",
    "   ########     ",
    "    ######      ",
    "     ####       ",
    "      ##        ",
    "                ",
    "                ",
    "                ",
]

scale = 4
for y, row in enumerate(pixels):
    for x, char in enumerate(row):
        if char == "#":
            draw.rectangle([x*scale, y*scale, (x+1)*scale-1, (y+1)*scale-1], fill=TEAL)
        elif char == " ":
            pass

# Guardar
img.save("assets/wolf_logo.png")
print("Logo generado en assets/wolf_logo.png")
