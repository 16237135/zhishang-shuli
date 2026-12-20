import io, re, base64

s = io.open(r'H:\web-doubao\shuli\assets\jd_icon_w.svg', encoding='utf-8').read()
paths = re.findall(r'<path[^>]*d="([^"]+)"[^>]*>', s)
circle_d, mark_d = paths[0], paths[1]

# 把狗（第二段 path）居中放大到圆盘内
tf = 'translate(17.6,94.4) scale(0.96)'
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="200" height="200">'
       '<defs><mask id="jdhole" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">'
       '<rect x="0" y="0" width="1024" height="1024" fill="#fff"/>'
       '<g transform="' + tf + '"><path d="' + mark_d + '" fill="#000"/></g>'
       '</mask></defs>'
       '<path d="' + circle_d + '" fill="#ffffff" mask="url(#jdhole)"/>'
       '</svg>')
io.open(r'H:\web-doubao\shuli\assets\jd_icon_knockout.svg', 'w', encoding='utf-8').write(svg)
io.open(r'H:\web-doubao\shuli\assets\jd_icon_knockout.b64.txt', 'w').write(
    base64.b64encode(svg.encode('utf-8')).decode())
print('ok')
