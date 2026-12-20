from PIL import Image, ImageFilter, ImageDraw
import numpy as np, os

src = r'H:\web-doubao\shuli\assets\jd_logo_raw.png'
out_dir = r'H:\web-doubao\shuli\assets'
im = Image.open(src).convert('RGB')
w, h = im.size
arr = np.asarray(im).astype(np.float32)
lum = arr.mean(axis=2)

mask = (lum < 252).astype(np.uint8) * 255
mask[int(h*0.62):, :] = 0
mask[:, :int(w*0.10)] = 0
m = Image.fromarray(mask)
ys, xs = np.nonzero(np.asarray(m))
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()

crop = im.crop((x0, y0, x1+1, y1+1))
mm = m.crop((x0, y0, x1+1, y1+1))

# 平滑闭运算，填掉狗身内部的纯白空洞
mm = mm.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.MinFilter(11))
mm = mm.filter(ImageFilter.GaussianBlur(3))
mm = mm.point(lambda v: 255 if v > 110 else 0)
# 外部区域挖空（防止闭运算把边角补圆过头）
tmp = Image.new('L', (mm.width+2, mm.height+2), 0)
tmp.paste(mm, (1, 1))
ImageDraw.floodfill(tmp, (0, 0), 128)
fl = np.asarray(tmp)[1:-1, 1:-1]
solid = np.where(fl == 128, 0, 255).astype(np.uint8)
alpha = Image.fromarray(solid).filter(ImageFilter.GaussianBlur(0.9))

ca = np.asarray(crop).astype(np.float32).copy()
l2 = ca.mean(axis=2)
ca[l2 > 240] = [255, 255, 255]
# 边缘轻微收白，避免灰边
ca[l2 > 200] = ca[l2 > 200] * 0.35 + 255 * 0.65

out = {}
for name, rgb in (('jd_dog_color', ca), ('jd_dog_white', np.full_like(ca, 255.0))):
    rgba = np.dstack([rgb, np.asarray(alpha)]).astype(np.uint8)
    img = Image.fromarray(rgba, 'RGBA')
    bb = img.getbbox()
    img = img.crop(bb)
    nh = 200
    img = img.resize((max(1, round(img.width*nh/img.height)), nh), Image.LANCZOS)
    p = os.path.join(out_dir, name + '.png')
    img.save(p)
    out[name] = img
    print(p, img.size)

# 白狗放进暖白圆徽章（供 7B 用）
dog = out['jd_dog_color']
d = 260
chip = Image.new('RGBA', (d, d), (0, 0, 0, 0))
dr = ImageDraw.Draw(chip)
dr.ellipse((2, 2, d-3, d-3), fill=(255, 252, 246, 255), outline=(225, 190, 185, 255), width=3)
dd = dog.copy()
dd.thumbnail((int(d*0.72), int(d*0.72)), Image.LANCZOS)
chip.paste(dd, ((d-dd.width)//2, (d-dd.height)//2), dd)
chip.save(os.path.join(out_dir, 'jd_chip.png'))
print('chip ok')
