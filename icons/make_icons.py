"""CarQ mark: a speedometer that reads as a Q. Writes icons/ and the manifest in the repo."""
import json
from playwright.sync_api import sync_playwright
R=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/'
# ring centre 256,248 r 118; needle runs from the centre out through the ring as the Q's tail
MARK='''<circle cx="256" cy="248" r="118" fill="none" stroke="#fff" stroke-width="44"/><path d="M256 248 366 366" stroke="#ffb547" stroke-width="42" stroke-linecap="round"/><circle cx="256" cy="248" r="30" fill="#ffb547"/>'''
def svg(rx,k=1.32): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="{rx}" fill="#00545c"/><g transform="translate(256 256) scale({k}) translate(-258 -252)">{MARK}</g></svg>'
open(R+'icons/icon.svg','w').write(svg(112))
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,s,rx in(('icon-180',180,0),('icon-192',192,112),('icon-512',512,112),('maskable-512',512,0),('icon-32',32,112),('/tmp/i16',16,112)):
        g=b.new_page(viewport={'width':s,'height':s});g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{s}px;height:{s}px}}</style>'+svg(rx,1.05 if 'mask' in name else 1.32))
        g.screenshot(path=(name if name[0]=='/' else R+'icons/'+name)+'.png',omit_background=True)
    b.close()
json.dump({"name":"CarQ","short_name":"CarQ","description":"Compare petrol cars from five countries","start_url":"./","scope":"./","display":"standalone","background_color":"#00545c","theme_color":"#00545c","icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(R+'manifest.webmanifest','w'),indent=1)
