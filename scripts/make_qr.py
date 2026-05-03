"""Generate a themed QR code (SVG + PNG) for Hotel Mahavir's menu page.

Theme: maroon body, gold corner finder eyes, cream background — to match the menu.
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_H

URL = "https://s7jain.github.io/kk/"

MAROON = "#7a1d2b"
MAROON_DEEP = "#5d1320"
GOLD = "#d68a1f"
CREAM = "#fdf6ec"

qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H, box_size=20, border=2)
qr.add_data(URL)
qr.make(fit=True)

modules = qr.get_matrix()  # bool matrix
size = len(modules)


def in_finder(r: int, c: int) -> bool:
    """True if (r,c) lies in any of the three 7x7 finder patterns."""
    in_tl = r < 7 and c < 7
    in_tr = r < 7 and c >= size - 7
    in_bl = r >= size - 7 and c < 7
    return in_tl or in_tr or in_bl


# ---------- SVG ----------
box = 20
border = 2
total = (size + border * 2) * box

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total} {total}" '
    f'width="{total}" height="{total}" shape-rendering="crispEdges" '
    f'role="img" aria-label="Hotel Mahavir Menu QR">',
    # rounded background
    f'<rect width="{total}" height="{total}" rx="40" ry="40" fill="{CREAM}"/>',
    # subtle gold inner border
    f'<rect x="10" y="10" width="{total-20}" height="{total-20}" rx="32" ry="32" '
    f'fill="none" stroke="{GOLD}" stroke-width="6" opacity="0.55"/>',
]

# data modules (skip finder regions; we'll draw stylized eyes after)
for r in range(size):
    for c in range(size):
        if not modules[r][c]:
            continue
        if in_finder(r, c):
            continue
        x = (c + border) * box
        y = (r + border) * box
        # rounded "dots" for data modules
        parts.append(
            f'<rect x="{x}" y="{y}" width="{box}" height="{box}" rx="6" ry="6" fill="{MAROON}"/>'
        )

# Stylized finder eyes: outer rounded square (maroon), inner gold ring, dark center
def draw_eye(cx_mod: int, cy_mod: int):
    x = (cx_mod + border) * box
    y = (cy_mod + border) * box
    s = 7 * box
    # outer
    parts.append(
        f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{box*1.6}" ry="{box*1.6}" '
        f'fill="none" stroke="{MAROON_DEEP}" stroke-width="{box}"/>'
    )
    # inner filled square
    inner = 3 * box
    ix = x + 2 * box
    iy = y + 2 * box
    parts.append(
        f'<rect x="{ix}" y="{iy}" width="{inner}" height="{inner}" rx="{box*0.9}" ry="{box*0.9}" '
        f'fill="{GOLD}"/>'
    )
    # center dot
    cd = box
    parts.append(
        f'<rect x="{ix+box}" y="{iy+box}" width="{cd}" height="{cd}" rx="3" ry="3" fill="{MAROON_DEEP}"/>'
    )


draw_eye(0, 0)
draw_eye(size - 7, 0)
draw_eye(0, size - 7)

parts.append("</svg>")

with open("assets/qr.svg", "w", encoding="utf-8") as f:
    f.write("".join(parts))

# ---------- PNG (fallback / share) ----------
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
from PIL import Image, ImageDraw


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


img = qr.make_image(
    image_factory=StyledPilImage,
    module_drawer=RoundedModuleDrawer(),
    color_mask=SolidFillColorMask(
        back_color=hex_to_rgb(CREAM),
        front_color=hex_to_rgb(MAROON),
    ),
).convert("RGB")

# subtle gold ring overlay
draw = ImageDraw.Draw(img)
w, h = img.size
ring = 12
draw.rectangle([ring, ring, w - ring, h - ring], outline=hex_to_rgb(GOLD), width=6)
img.save("assets/qr.png")

print(f"OK  size={size}  url={URL}  ->  assets/qr.svg, assets/qr.png")
