"""Generate assets/print.png and assets/demo.gif with PIL (rainbow neon)."""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
COLORS = [(255, 59, 107), (255, 138, 61), (255, 210, 61),
          (61, 255, 138), (61, 200, 255), (176, 61, 255)]
PRODUCTS = [("Aurora Lamp", "89.90", "38.3%"), ("Breeze Fan", "119.00", "27.9%"),
            ("Cedar Shelf", "210.00", "39.8%"), ("Delta Mug", "24.90", "52.9%"),
            ("Echo Speaker", "99.90", "29.9%"),
            ("Fable Notebook", "14.90", "41.4%")]
ROTS = [-5, 3, -2, 4, -4, 2]


def font(size, bold=False):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
             "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()


def background(w, h):
    img = Image.new("RGB", (w, h), (11, 11, 24))
    d = ImageDraw.Draw(img, "RGBA")
    for i, c in enumerate(COLORS):
        x = w * i // 5
        d.ellipse([x - 260, -300, x + 260, 220], fill=c + (36,))
    d.ellipse([w // 3, h - 200, w * 2 // 3, h + 260], fill=(176, 61, 255, 40))
    return img


def tag(name, price, margin, color, w=230, h=170, big=False):
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    d.rounded_rectangle([2, 2, w - 3, h - 3], radius=26,
                        fill=(28, 26, 52, 235), outline=color, width=4)
    d.ellipse([16, 14, 40, 38], fill=(11, 11, 24), outline=color, width=3)
    for i in range(5):  # dashed cord
        y = 8 - i * 0
        d.line([28 + i * 7, 16 - i * 4, 34 + i * 7, 12 - i * 4],
               fill=color, width=3)
    d.text((20, 52), name, font=font(30 if big else 21, True),
           fill=(245, 243, 255))
    d.text((20, 86 if big else 80), price, font=font(52 if big else 38, True),
           fill=color)
    d.text((20, h - 34), f"margin {margin}", font=font(17),
           fill=(199, 194, 238))
    return t


def frame(w, h, shown, featured_price=None):
    img = background(w, h)
    d = ImageDraw.Draw(img)
    d.text((48, 36), "ARA 1250 · Price Manager", font=font(40, True),
           fill=(245, 243, 255))
    d.text((48, 88), "average margin 38.4% · below target 2/6 · "
           "ticket 38.95", font=font(22), fill=(185, 179, 230))
    for i in range(shown):
        name, price, margin = PRODUCTS[i]
        t = tag(name, price, margin, COLORS[i]).rotate(
            ROTS[i], expand=True, resample=Image.BICUBIC)
        x = 48 + (i % 3) * 262
        y = 150 + (i // 3) * 230
        img.paste(t, (x, y), t)
    big = tag("Breeze Fan", featured_price or "119.00", "27.9%",
              COLORS[1], w=360, h=250, big=True).rotate(
                  -2, expand=True, resample=Image.BICUBIC)
    img.paste(big, (w - 420, 170), big)
    d.text((w - 410, 460), "suggested 123.64 · below",
           font=font(20, True), fill=COLORS[1])
    d.text((48, h - 44), "EN · PT · ES   127.0.0.1:12500",
           font=font(20), fill=(139, 139, 184))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1280, 800, 6).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(960, 600, n) for n in range(1, 7)]
    frames += [frame(960, 600, 6, p) for p in
               ("120.50", "122.00", "123.64", "123.64")]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"),
                   save_all=True, append_images=frames[1:],
                   duration=420, loop=0)
    print("wrote assets/print.png assets/demo.gif")


if __name__ == "__main__":
    main()
