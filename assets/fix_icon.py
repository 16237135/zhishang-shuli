import io, re, base64
src = r'H:\web-doubao\shuli\assets\jd_icon.svg'
s = io.open(src, encoding='utf-8').read()
# 统一到站点色板：墨色 #241f1a / 纸色 #faf7f1
s = s.replace('#333333', '#241f1a').replace('#FFFFFF', '#faf7f1').replace('#ffffff', '#faf7f1')
s = s.replace(' t="1797776961238"', '').replace(' p-id="1745"', '').replace(' class="icon"', '')
s = re.sub(r' p-id="\d+"', '', s)
s = s.replace('width="200" height="200"', 'width="200" height="200" preserveAspectRatio="xMidYMid meet"')
out = r'H:\web-doubao\shuli\assets\jd_icon_w.svg'
io.open(out, 'w', encoding='utf-8').write(s)
print(out, len(s))

# base64 供内联
b64 = base64.b64encode(s.encode('utf-8')).decode()
io.open(r'H:\web-doubao\shuli\assets\jd_icon_b64.txt', 'w').write(b64)
print('b64 len', len(b64))
