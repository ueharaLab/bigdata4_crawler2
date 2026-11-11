

from urllib.request import Request, urlopen
import urllib.request
import urllib.parse



headers = {'User-Agent': 'datascience/1.0 (educational exercise)'}

page=1

           
req = Request('https://books.toscrape.com/catalogue/page-{}.html'.format(page) , headers=headers)
res = urlopen(req)
html = res.read()
print(html.decode('utf-8',errors='replace'))
