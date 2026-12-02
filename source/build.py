s=open('src.html',encoding='utf-8').read()
s=s.replace('__MAP__',"https://maps.app.goo.gl/V4fnQr6HGvo22iUV7").replace('__IG__',"https://www.instagram.com/vmomentsphotography")
open('out/index.html','w',encoding='utf-8').write(s)
