"""Final alignment check: copy fields ↔ image files.

  python3 check_assets.py fields.txt IMAGE_DIR

fields.txt is the plain-text hand-off (label line, value line, blank line).
Checks, for every image field and image brief:
  - it names a file ("File: name.jpg") and that file exists in IMAGE_DIR
  - the file's aspect ratio matches its slot (cover 4:3, hero/full-width 16:9, solution/beyond 16:10)
  - no file is used by two slots, and no exported image is left unused
Also: Approach has all 4 steps; 1–2 sentence fields aren't over the limit; slug format.
Exits non-zero on any failure. The visual side (does the brief describe what the image
actually shows?) is checked by looking at each image. See SKILL.md step 6.
"""
import sys, os, re
from PIL import Image

fields = {}
for block in open(sys.argv[1], encoding='utf-8').read().strip().split('\n\n'):
    k, _, v = block.partition('\n'); fields[k.strip()] = v.strip()
img_dir = sys.argv[2]
errs, used = [], {}

def ratio_for(label):
    if label == 'Cover image': return (4, 3)
    if label in ('Hero image', 'Full-width image 1', 'Full-width image 2'): return (16, 9)
    if 'image brief' in label: return (16, 10)

for label, val in fields.items():
    want = ratio_for(label)
    if not want or not val: continue
    m = re.search(r'File:\s*([\w.\-]+)', val)
    if not m: errs.append(f'{label}: no "File:" name'); continue
    f = m.group(1); p = os.path.join(img_dir, f)
    if f in used: errs.append(f'{label}: {f} already used by {used[f]}')
    used[f] = label
    if not os.path.exists(p): errs.append(f'{label}: {f} not found'); continue
    w, h = Image.open(p).size
    if abs(w / h - want[0] / want[1]) > 0.01: errs.append(f'{label}: {f} is {w}x{h}, expected {want[0]}:{want[1]}')
    print(f'ok  {label:32} {f}  {w}x{h}')

for f in sorted(os.listdir(img_dir)):
    if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')) and f not in used:
        errs.append(f'unused image: {f}')
if any(fields.get(f'Approach step {i} {k}', '') for i in range(1, 5) for k in ('name', 'text')):
    for i in range(1, 5):
        if not fields.get(f'Approach step {i} name') or not fields.get(f'Approach step {i} text'):
            errs.append(f'Approach step {i} missing (all 4 or none)')
for label, val in fields.items():
    if label.endswith((' text',)) and not label.startswith('Approach step') or label.startswith('Approach step') and label.endswith('text'):
        n = len(re.findall(r'[.!?](\s|$)', re.sub(r'\b(\w)\.(?=\w)', r'\1', val)))
        if n > 2: errs.append(f'{label}: {n} sentences (limit 2)')
if 'Slug' in fields and not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', fields['Slug']):
    errs.append('Slug: must be lowercase letters, numbers, hyphens')
print('\n'.join('FAIL ' + e for e in errs) or 'ALL CHECKS PASSED')
sys.exit(1 if errs else 0)
