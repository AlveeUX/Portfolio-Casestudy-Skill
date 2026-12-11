"""4x AI upscale (Real-ESRGAN x4plus) on CPU, tiled so large images fit in ~2 GB RAM.

Setup (once):
  pip install --break-system-packages torch       # from PyPI; the download.pytorch.org index may be blocked
  curl -sSL -o RealESRGAN_x4plus.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth

Usage:
  python3 upscale.py WEIGHTS.pth OUT_DIR img1.png img2.jpg ...

Crop each photo out of a screenshot first, shaving ~7px so rounded corners and page
background don't get upscaled. Output blends 20% bicubic back in, which keeps skin and
fabric from looking plastic. Trim another ~2% border afterwards if a corner remnant shows.
"""
import sys, os, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image

class RDB(nn.Module):
    def __init__(s, nf=64, gc=32):
        super().__init__()
        s.conv1 = nn.Conv2d(nf, gc, 3, 1, 1); s.conv2 = nn.Conv2d(nf+gc, gc, 3, 1, 1); s.conv3 = nn.Conv2d(nf+2*gc, gc, 3, 1, 1)
        s.conv4 = nn.Conv2d(nf+3*gc, gc, 3, 1, 1); s.conv5 = nn.Conv2d(nf+4*gc, nf, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        x1 = s.l(s.conv1(x)); x2 = s.l(s.conv2(torch.cat((x, x1), 1))); x3 = s.l(s.conv3(torch.cat((x, x1, x2), 1)))
        x4 = s.l(s.conv4(torch.cat((x, x1, x2, x3), 1))); x5 = s.conv5(torch.cat((x, x1, x2, x3, x4), 1)); return x5*0.2 + x
class RRDB(nn.Module):
    def __init__(s): super().__init__(); s.rdb1 = RDB(); s.rdb2 = RDB(); s.rdb3 = RDB()
    def forward(s, x): return s.rdb3(s.rdb2(s.rdb1(x)))*0.2 + x
class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.conv_first = nn.Conv2d(3, 64, 3, 1, 1); s.body = nn.Sequential(*[RRDB() for _ in range(23)])
        s.conv_body = nn.Conv2d(64, 64, 3, 1, 1); s.conv_up1 = nn.Conv2d(64, 64, 3, 1, 1); s.conv_up2 = nn.Conv2d(64, 64, 3, 1, 1)
        s.conv_hr = nn.Conv2d(64, 64, 3, 1, 1); s.conv_last = nn.Conv2d(64, 3, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        f = s.l(s.conv_up1(F.interpolate(f, scale_factor=2, mode='nearest')))
        f = s.l(s.conv_up2(F.interpolate(f, scale_factor=2, mode='nearest')))
        return s.conv_last(s.l(s.conv_hr(f)))

def upscale(m, img, T=360, O=16):
    a = np.asarray(img.convert('RGB')).astype(np.float32)/255; H, W, _ = a.shape
    out = np.zeros((H*4, W*4, 3), np.float32)
    for y in range(0, H, T):
        for x in range(0, W, T):
            y0, x0 = max(0, y-O), max(0, x-O); y1, x1 = min(H, y+T+O), min(W, x+T+O)
            t = torch.from_numpy(a[y0:y1, x0:x1]).permute(2, 0, 1)[None]
            with torch.no_grad(): r = m(t).clamp(0, 1)[0].permute(1, 2, 0).numpy()
            oy, ox = (y-y0)*4, (x-x0)*4; hh, ww = min(T, H-y)*4, min(T, W-x)*4
            out[y*4:y*4+hh, x*4:x*4+ww] = r[oy:oy+hh, ox:ox+ww]
    up = Image.fromarray((out*255).round().astype(np.uint8))
    return Image.blend(up, img.convert('RGB').resize(up.size, Image.BICUBIC), 0.2)

if __name__ == '__main__':
    weights, outdir, files = sys.argv[1], sys.argv[2], sys.argv[3:]
    os.makedirs(outdir, exist_ok=True); torch.set_num_threads(os.cpu_count())
    m = Net(); sd = torch.load(weights, map_location='cpu'); m.load_state_dict(sd.get('params_ema', sd)); m.eval()
    for p in files:
        o = os.path.join(outdir, os.path.splitext(os.path.basename(p))[0] + '.jpg')
        upscale(m, Image.open(p)).save(o, quality=88, optimize=True, progressive=True); print(o)
