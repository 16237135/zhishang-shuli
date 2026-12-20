from PIL import Image, ImageFilter
import numpy as np, os
d = r'H:\web-doubao\shuli\assets'
tests = ['cand\\c4.png', 'cand\\c2.png', 'cand\\c1.png']
sheet = Image.new('RGB', (960, 300), (220, 28, 19))
x = 10
for t in tests:
    im = Image.open(os.path.join(d, t)).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    lum = a.mean(axis=2)
    mask = (lum < 246).astype(np.uint8)
    # 只保留最大连通块附近：按行列分布裁剪
    ys, xs = np.nonzero(mask)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    crop = np.asarray(im.crop((x0, y0, x1+1, y1+1))).astype(np.float32)
    al = Image.fromarray((mask[y0:y1+1, x0:x1+1]*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    rgba = np.dstack([crop, np.asarray(al)]).astype(np.uint8)
    img = Image.fromarray(rgba, 'RGBA')
    img.thumbnail((280, 260), Image.LANCZOS)
    sheet.paste(img, (x, (300-img.height)//2), img)
    print(t, img.size)
    x += 315
sheet.save(os.path.join(d, 'check_cand.png'))
