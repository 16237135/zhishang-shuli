from PIL import Image
import os
d = r'H:\web-doubao\shuli\assets'
W, H = 900, 300
sheet = Image.new('RGB', (W, H), (220, 28, 19))
x = 20
for n in ('jd_dog_white.png', 'jd_dog_color.png'):
    im = Image.open(os.path.join(d, n))
    im.thumbnail((260, 260))
    sheet.paste(im, (x, (H-im.height)//2), im)
    x += 300
sheet.save(os.path.join(d, 'check_dog.png'))
print('ok')
