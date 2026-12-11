"""Capture clean, text-safe screens of a web page for device mockups.

Usage:
  python3 capture.py shots.json

shots.json:
{
  "url": "file:///abs/path/site.html",      # or http(s)://
  "out": "/abs/path/scr",                    # output folder
  "chrome": "/usr/bin/google-chrome",        # optional
  "nav": "header",                           # selector of the sticky nav (text under it is ignored)
  "shots": [
    {"name": "d_hero",  "w": 1440, "h": 900,  "dpr": 2},
    {"name": "m_hero",  "w": 390,  "h": 844,  "dpr": 3},
    {"name": "d_stats", "w": 1440, "h": 900,  "dpr": 2, "scroll_to": "#problem h2", "offset": -96},
    {"name": "card0",   "w": 1440, "h": 900,  "dpr": 2, "element": "#solution article >> nth=0"},
    {"name": "full",    "w": 1440, "h": 900,  "dpr": 1, "full": true},
    {"name": "x",       "w": 1440, "h": 900,  "dpr": 2, "js": "document.querySelector('.ticker').style.visibility='hidden'"}
  ]
}

Rules baked in (each was a real bug):
- reduced_motion='reduce' so scroll/entrance animations render in their final, visible state.
- scroll-behavior is forced to auto; smooth scrolling makes captures fire mid-scroll.
- After any scroll, SETTLE nudges the position (up to 400px) until no line of text
  crosses the bottom edge or the bottom of the sticky nav. Frames end in whitespace.
"""
import asyncio, json, sys, os
from playwright.async_api import async_playwright

SETTLE = """
(navSel)=>{
 const H=innerHeight, navEl=document.querySelector(navSel), nav=navEl?navEl.getBoundingClientRect().height:0;
 const rects=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 let n;while(n=w.nextNode()){ if(!n.textContent.trim())continue;
  if((navEl&&navEl.contains(n.parentElement))||n.parentElement.closest('[aria-hidden=true]'))continue;
  const r=document.createRange();r.selectNodeContents(n);
  for(const q of r.getClientRects()){if(q.height>0)rects.push([q.top+scrollY,q.bottom+scrollY]);}}
 const bad=y=>rects.some(([t,b])=>(t<y+H-6&&b>y+H-6)||(t<y+nav+4&&b>y+nav+4));
 const y0=scrollY;
 for(let d=0;d<400;d+=4){for(const s of [d,-d]){const y=y0+s;if(y<0)continue;if(!bad(y)){window.scrollTo(0,y);return y;}}}
 return y0;}
"""

async def run(cfg):
    os.makedirs(cfg['out'], exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=cfg.get('chrome', '/usr/bin/google-chrome'), args=['--no-sandbox'])
        for s in cfg['shots']:
            pg = await b.new_page(viewport={'width': s['w'], 'height': s['h']},
                                  device_scale_factor=s.get('dpr', 2), reduced_motion='reduce')
            await pg.goto(cfg['url']); await pg.wait_for_timeout(800)
            await pg.add_style_tag(content='html{scroll-behavior:auto!important}')
            if s.get('js'): await pg.evaluate(s['js'])
            moved = False
            if s.get('scroll_to'):
                await pg.evaluate("([sel,off])=>{const e=document.querySelector(sel);window.scrollTo(0,e.getBoundingClientRect().top+scrollY+off)}",
                                  [s['scroll_to'], s.get('offset', 0)]); moved = True
            if s.get('scroll_y') is not None:
                await pg.evaluate(f"window.scrollTo(0,{s['scroll_y']})"); moved = True
            if moved and not s.get('no_settle'):
                await pg.wait_for_timeout(200); await pg.evaluate(SETTLE, cfg.get('nav', 'header'))
            await pg.wait_for_timeout(300)
            path = os.path.join(cfg['out'], s['name'] + '.png')
            if s.get('element'):
                await pg.locator(s['element']).screenshot(path=path)
            else:
                await pg.screenshot(path=path, full_page=s.get('full', False))
            print('saved', path)
            await pg.close()
        await b.close()

if __name__ == '__main__':
    asyncio.run(run(json.load(open(sys.argv[1]))))
