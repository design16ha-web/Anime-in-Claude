"""ショートカット用のアイコンを描く（開く・更新・止める、すべて同じ絵）。

  python studio/tools/make_icons.py

studio/icons/ に PNG（1024px）・ICO（Windows）・ICNS（Mac）を書き出す。Pillow が必要。
"""

import os

from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "icons")
S = 1024          # 仕上がりの大きさ
K = 4             # なめらかにするため、4倍で描いて縮める
ICONS = {
    # 名前: (上の色, 下の色)
    "studio": ((79, 140, 255), (43, 86, 196)),
}


def base(top, bottom):
    n = S * K
    img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    grad = Image.new("RGBA", (n, n))
    gd = ImageDraw.Draw(grad)
    for y in range(n):
        t = y / (n - 1)
        gd.line([(0, y), (n, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)) + (255,))
    mask = Image.new("L", (n, n), 0)
    m = int(n * 0.10)  # まわりの余白（Mac のアイコンの大きさに合わせる）
    ImageDraw.Draw(mask).rounded_rectangle([m, m, n - m, n - m], radius=int(n * 0.18), fill=255)
    img.paste(grad, (0, 0), mask)
    # フィルムの穴（制作スタジオの印）
    d = ImageDraw.Draw(img)
    hole_w, hole_h = int(n * 0.045), int(n * 0.03)
    for row_y in (int(n * 0.155), int(n * 0.815)):
        for i in range(7):
            x = int(n * 0.21) + i * int(n * 0.0975)
            d.rounded_rectangle([x, row_y, x + hole_w, row_y + hole_h], radius=int(n * 0.008), fill=(255, 255, 255, 70))
    return img, d, n


def draw_open(d, n):
    c = n / 2
    r = n * 0.20
    pts = [(c - r * 0.75, c - r), (c - r * 0.75, c + r), (c + r * 1.0, c)]
    d.polygon(pts, fill=(255, 255, 255, 255))


def main():
    os.makedirs(OUT, exist_ok=True)
    draw = {"studio": draw_open}
    for name, (top, bottom) in ICONS.items():
        img, d, n = base(top, bottom)
        draw[name](d, n)
        img = img.resize((S, S), Image.LANCZOS)
        img.save(os.path.join(OUT, name + ".png"))
        img.save(os.path.join(OUT, name + ".ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        img.save(os.path.join(OUT, name + ".icns"))
        print("書き出しました：icons/%s.png .ico .icns" % name)


if __name__ == "__main__":
    main()
