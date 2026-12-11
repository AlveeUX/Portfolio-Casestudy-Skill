"""Render each .scene in a scene HTML file to PNG at 2x.

  python3 render_scenes.py /abs/path/scenes.html OUT_DIR s1 s2 s3 ...

Scenes are 1440x810 (16:9) or 1440x900 (16:10, class "s10"), so output is 2880 wide.
Then export JPG q92 with the template's file names.
"""
import asyncio, sys, os
from playwright.async_api import async_playwright

async def main(html, out, ids):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1600, 'height': 1000}, device_scale_factor=2)
        await pg.goto('file://' + os.path.abspath(html)); await pg.wait_for_timeout(2500)
        for i in ids:
            await pg.locator('#' + i).screenshot(path=os.path.join(out, i + '.png')); print(i)
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
