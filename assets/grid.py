from PIL import Image, ImageFilter
import numpy as np, os
d = r'H:\web-doubao\shuli\assets'
im = Image.open(os.path.join(d, 'cand\\c1.png')).convert('RGB')
print(im.size)
# 网格切四块，看每块里的狗
for name, box in {'q1': (0, 0, 255, 250), 'q2': (255, 0, 510, 250),
                  'q3': (0, 250, 255, 500), 'q4': (255, 250, 510, 500)}.items():
    im.crop(box).resize((480, 470), Image.LANCZOS).save(os.path.join(d, 'cand', name + '.png'))
sheet = Image.new('RGB', (500, 500), (240, 240, 240))
for i, n in enumerate(('q1', 'q2', 'q3', 'q4')):
    q = Image.open(os.path.join(d, 'cand', n + '.png')).resize((245, 240), Image.LANCZOS)
    sheet.paste(q, ((i % 2)*250+2, (i//2)*250+5))
sheet.save(os.path.join(d, 'cand', 'grid.png'))
print('ok')
