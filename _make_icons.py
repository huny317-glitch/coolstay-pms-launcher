"""아이콘 생성 스크립트 (PWA용 192/512 PNG)
- 원본 꿀벌 이미지를 받아 흰색 배경 + 안전영역 패딩 적용
- maskable 아이콘 규격 준수 (안전영역: 중앙 80%)
"""
from PIL import Image
import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = r"C:\Users\huny3\Downloads\KakaoTalk_20250221_101738781_02.png"

# 배경색 (브랜드 톤): 따뜻한 흰색
BG_COLOR = (255, 251, 240, 255)  # 살짝 따뜻한 아이보리
# 안전영역: 중앙 80% (= 패딩 10%)
SAFE_RATIO = 0.80


def make_icon(size: int, filename: str):
    # 1) 둥근 사각형 배경(maskable 대비 = 단색 배경)
    canvas = Image.new("RGBA", (size, size), BG_COLOR)

    # 2) 원본 꿀벌 로드 (RGBA, 투명배경 유지)
    bee = Image.open(SOURCE_IMAGE).convert("RGBA")

    # 3) safe zone 안에 들어가도록 리사이즈 (가로세로 비율 유지)
    target = int(size * SAFE_RATIO)
    bw, bh = bee.size
    scale = min(target / bw, target / bh)
    new_w, new_h = int(bw * scale), int(bh * scale)
    bee_resized = bee.resize((new_w, new_h), Image.LANCZOS)

    # 4) 중앙 배치
    x = (size - new_w) // 2
    y = (size - new_h) // 2
    canvas.paste(bee_resized, (x, y), bee_resized)

    out_path = os.path.join(OUT_DIR, filename)
    canvas.save(out_path, "PNG", optimize=True)
    print(f"saved: {out_path} ({size}x{size})")


if __name__ == "__main__":
    if not os.path.exists(SOURCE_IMAGE):
        raise SystemExit(f"source not found: {SOURCE_IMAGE}")
    make_icon(192, "icon-192.png")
    make_icon(512, "icon-512.png")
