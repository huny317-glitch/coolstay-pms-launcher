"""아이콘 생성 스크립트 (PWA용 192/512 PNG)"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

def make_icon(size: int, filename: str):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 둥근 사각형 배경 (그라데이션 대신 단색 + 살짝 어두운 외곽)
    radius = int(size * 0.22)
    bg_color = (255, 179, 0, 255)  # #FFB300
    draw.rounded_rectangle(
        [(0, 0), (size, size)],
        radius=radius,
        fill=bg_color,
    )

    # 흰색 'PMS' 텍스트
    text = "PMS"
    font_size = int(size * 0.34)
    font = None
    for font_path in [
        "C:/Windows/Fonts/malgunbd.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]:
        if os.path.exists(font_path):
            try:
                font = ImageFont.truetype(font_path, font_size)
                break
            except Exception:
                continue
    if font is None:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (size - tw) / 2 - bbox[0]
    ty = (size - th) / 2 - bbox[1] - int(size * 0.04)
    draw.text((tx, ty), text, font=font, fill=(255, 255, 255, 255))

    # 하단 작은 라벨 '꿀스테이'
    label = "꿀스테이"
    label_size = int(size * 0.10)
    label_font = None
    for font_path in [
        "C:/Windows/Fonts/malgun.ttf",
        "C:/Windows/Fonts/malgunbd.ttf",
    ]:
        if os.path.exists(font_path):
            try:
                label_font = ImageFont.truetype(font_path, label_size)
                break
            except Exception:
                continue
    if label_font:
        lbox = draw.textbbox((0, 0), label, font=label_font)
        lw = lbox[2] - lbox[0]
        lh = lbox[3] - lbox[1]
        lx = (size - lw) / 2 - lbox[0]
        ly = size - int(size * 0.20) - lbox[1]
        draw.text((lx, ly), label, font=label_font, fill=(255, 255, 255, 230))

    out_path = os.path.join(OUT_DIR, filename)
    img.save(out_path, "PNG")
    print(f"saved: {out_path} ({size}x{size})")

if __name__ == "__main__":
    make_icon(192, "icon-192.png")
    make_icon(512, "icon-512.png")
