from PIL import Image, ImageFilter, ImageDraw
import numpy as np, os
d = r'H:\web-doubao\shuli\assets'
im = Image.open(os.path.join(d, 'cand\\c1.png')).convert('RGB')
reg = im.crop((40, 5, 245, 150))
a = np.asarray(reg).astype(np.float32)
lum = a.mean(axis=2)
mask = (lum < 250).astype(np.uint8)
ys, xs = np.nonzero(mask)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
crop = reg.crop((x0, y0, x1+1, y1+1))
m = Image.fromarray((mask[y0:y1+1, x0:x1+1]*255).astype(np.uint8))

m = m.filter(ImageFilter.MinFilter(3))            # 去掉零星小点
m = m.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21))  # 补掉顶部缺口
pad = Image.new('L', (m.width+2, m.height+2), 0)
pad.paste(m, (1, 1))
ImageDraw.floodfill(pad, (0, 0), 128)
fl = np.asarray(pad)[1:-1, 1:-1]
m = Image.fromarray(np.where(fl == 128, 0, 255).astype(np.uint8))
m = m.filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: 255 if v > 100 else 0)
m = m.filter(ImageFilter.GaussianBlur(0.8))

ca = np.asarray(crop).astype(np.float32).copy()
ca[ca.mean(axis=2) > 236] = [255, 255, 255]

white = Image.fromarray(np.dstack([np.full_like(ca, 255.0), np.asarray(m)]).astype(np.uint8), 'RGBA')
white = white.crop(white.getbbox())
white = white.resize((round(white.width*200/white.height), 200), Image.LANCZOS)
white.save(os.path.join(d, 'jd_dog_white.png'))

color = Image.fromarray(np.dstack([ca, np.asarray(m)]).astype(np.uint8), 'RGBA')
color = color.crop(color.getbbox())
color = color.resize((round(color.width*200/color.height), 200), Image.LANCZOS)
color.save(os.path.join(d, 'jd_dog_color.png'))

sheet = Image.new('RGB', (640, 240), (220, 28, 19))
sheet.paste(white, (30, 20), white)
sheet.paste(color, (340, 20), color)
sheet.save(os.path.join(d, 'check_dog2.png'))
print(white.size, color.size)
