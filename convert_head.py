from PIL import Image

def to_white_on_transparent_fast(input_path, output_path, pixel_size=None, threshold=128):
    # 读取、灰度
    img = Image.open(input_path).convert('L')

    # 可选像素化
    if pixel_size is not None:
        img = img.resize((pixel_size, pixel_size), Image.NEAREST)

    # 反色：黑->白，白->黑
    inverted = img.point(lambda p: 255 - p)

    # 生成 alpha 通道
    alpha = inverted.point(lambda p: 255 if p > threshold else 0)

    # 创建 RGBA 图像，白色线条，背景透明
    white_layer = Image.new('RGBA', img.size, (255, 255, 255, 255))
    transparent = Image.new('RGBA', img.size, (0, 0, 0, 0))
    rgba = Image.composite(white_layer, transparent, alpha)

    rgba.save(output_path, 'PNG')
    print(f"转换完成！保存为 {output_path}")

# 使用示例
to_white_on_transparent_fast('head.jpg', 'head_white.png', pixel_size=24, threshold=100)