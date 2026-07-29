#!/usr/bin/env python3
from PIL import Image
import os
from pathlib import Path

# تنظیمات فشرده‌سازی
QUALITY = 50  # کیفیت پایین برای بارگذاری سریع
MAX_WIDTH = 800
MAX_HEIGHT = 600

images_dir = Path("images")
output_dir = Path("images/optimized")
output_dir.mkdir(exist_ok=True)

for img_file in images_dir.glob("*.jpg"):
    try:
        img = Image.open(img_file)
        
        # تغییر اندازه
        img.thumbnail((MAX_WIDTH, MAX_HEIGHT), Image.Resampling.LANCZOS)
        
        # ذخیره با کیفیت پایین
        output_path = output_dir / img_file.name
        img.save(output_path, "JPEG", quality=QUALITY, optimize=True)
        
        original_size = img_file.stat().st_size / 1024
        new_size = output_path.stat().st_size / 1024
        print(f"✓ {img_file.name}: {original_size:.1f}KB → {new_size:.1f}KB")
    except Exception as e:
        print(f"✗ {img_file.name}: {e}")

print("\nتمام تصاویر فشرده‌سازی شدند!")
