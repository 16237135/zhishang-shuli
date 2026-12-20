import io
s = io.open(r'H:\web-doubao\shuli\assets\jd_icon_w.svg', encoding='utf-8').read()
s2 = s.replace('viewBox="0 0 1024 1024"', 'viewBox="96 170 832 520"')
io.open(r'H:\web-doubao\shuli\assets\jd_icon_dog.svg', 'w', encoding='utf-8').write(s2)
print('ok', 'viewBox="96 170 832 520"' in s2)
