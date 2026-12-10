from urllib.request import Request, urlopen
import urllib.request

headers = {'User-Agent': 'datascience/1.0 (educational exercise)'}

req = Request('https://ja.wikipedia.org/wiki/うどん' , headers=headers)
res = urlopen(req)
html = res.read()
print(html.decode('utf-8',errors='replace'))

txtFile_html = open("homepage.html",'w',newline='',encoding='utf-8')
txtFile_html.write(html.decode('utf-8'))

