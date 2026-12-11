from PIL import Image
from collections import Counter
import math

path = r"C:\Users\F19443\Desktop\site boutique floricultura\site\assets\logo.jpg"
out_path = r"C:\Users\F19443\Desktop\site boutique floricultura\site\assets\logo-transparent.png"

image = Image.open(path).convert("RGBA")
colors = Counter(image.convert("RGB").getdata())
background = colors.most_common(1)[0][0]

result = image.copy()
pixels = result.load()
width, height = result.size

for y in range(height):
    for x in range(width):
        r, g, b, a = pixels[x, y]
        distance = math.sqrt((r-background[0])**2 + (g-background[1])**2 + (b-background[2])**2)
        if distance < 18:
            pixels[x, y] = (r, g, b, 0)
        elif distance < 50:
            alpha = int((distance-18) / 32 * 255)
            pixels[x, y] = (r, g, b, max(0, min(255, alpha)))
        else:
            pixels[x, y] = (r, g, b, 255)

bbox = result.getbbox()
if bbox:
    result = result.crop(bbox)
result.save(out_path)
print(result.size)
