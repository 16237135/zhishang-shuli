from PIL import Image, ImageFilter
import numpy as np, os
d = r'H:\web-doubao\shuli\assets'
im = Image.open(os.path.join(d, 'cand\\c1.png')).convert('RGB')
box = (40, 5, 245, 150)
reg = im.crop(box)
a = np.asarray(reg).astype(np.float32)
lum = a.mean(axis=2)
mask = (lum < 250).astype(np.uint8)
ys, xs = np.nonzero(mask)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
crop = reg.crop((x0, y0, x1+1, y1+1))
mm = Image.fromarray((mask[y0:y1+1, x0:x1+1]*255).astype(np.uint8))
mm = mm.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))
mm = mm.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: 255 if v > 96 else 0)
mm = mm.filter(ImageFilter.GaussianBlur(0.7))
ca = np.asarray(crop).astype(np.float32).copy()
l2 = ca.mean(axis=2)
ca[l2 > 238] = [255, 255, 255]
rgb = np.full_like(ca, 255.0)  # 纯白版
rgba = np.dstack([rgb, np.asarray(mm)]).astype(np.uint8)
img = Image.fromarray(rgba, 'RGBA')
img = img.crop(img.getbbox())
img = img.resize((round(img.width*200/img.height), 200), Image.LANCZOS)
img.save(os.path.join(d, 'jd_dog_white.png'))
print('white', img.size)

# 彩色版（保留灰阶与红项圈）
rgba2 = np.dstack([ca, np.asarray(mm)]).astype(np.uint8)
i2 = Image.fromarray(rgba2, 'RGBA').crop(Image.fromarray(rgba2, 'RGBA').getbbox())
i2 = i2.resize((round(i2.width*200/i2.height), 200), Image.LANCZOS)
i2.save(os.path.join(d, 'jd_dog_color.png'))

sheet = Image.new('RGB', (620, 240), (220, 28, 19))
sheet.paste(img, (30, 20), img)
sheet.paste(i2, (330, 20), i2)
sheet.save(os.path.join(d, 'check_dog2.png'))
print('ok')
