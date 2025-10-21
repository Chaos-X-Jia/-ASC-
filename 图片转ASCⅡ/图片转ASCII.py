# 明确指定编码为UTF-8
# -*- coding: utf-8 -*-
from PIL import Image

# 定义字符集，用于替换像素点，从亮到暗
ascii_char = list("$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzczjhdhsdavunxrjft/\|()1{}[]?-_+~<>i!lI;:,\"^`'. ")

# 将256灰度值映射到字符集的索引
def get_char(r, g, b, alpha=256):
    if alpha == 0:
        return " "
    length = len(ascii_char)
    gray = int(0.2126 * r + 0.7152 * g + 0.0722 * b)
    unit = (256.0 + 1) / length
    return ascii_char[int(gray / unit)]


def image_to_ascii(image_path, new_width=100):
    """
    将图片转换为字符画
    :param image_path: 图片路径
    :param new_width: 字符画宽度，默认100
    :return: 字符画字符串
    """
    img = Image.open(image_path)
    width, height = img.size
    new_height = int(height * (new_width / float(width)) * 0.5)
    img = img.resize((new_width, new_height), Image.NEAREST)

    txt = ""
    for y in range(new_height):
        for x in range(new_width):
            txt += get_char(*img.getpixel((x, y)))
        txt += "\n"
    return txt


if __name__ == "__main__":
    image_path = "C:\\Users\\ThinkBook\\Desktop\\111.jpg"  # 请替换为实际图片路径
    result = image_to_ascii(image_path)
    print(result)
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write(result)

