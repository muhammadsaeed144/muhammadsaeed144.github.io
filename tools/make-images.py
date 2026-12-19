"""Makes the light .webp copies of every picture the site shows. Run it after adding a picture:
    python3 tools/make-images.py
The .jpg / .png originals stay untouched. images.js lists the widths made for each project picture."""
import glob, json, os
from PIL import Image

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
SKIP = {'about-theatre', 'portrait', 'closing', 'portrait-wide'}


def save(im, w, out, q):
    if w < im.width:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(out, 'WEBP', quality=q, method=6)


def stem(p):
    return os.path.splitext(p)[0]


widths = {}
for p in sorted(glob.glob(A + '/img/*.jpg')):
    n = stem(os.path.basename(p))
    if n in SKIP:
        continue
    im = Image.open(p).convert('RGB')
    steps = [200] + ([480] if im.height > im.width else [640, 1280])
    ws = [w for w in steps if w < im.width] + [im.width]
    for w in ws:
        save(im, w, '%s/img/%s-%d.webp' % (A, n, w), 80)
    widths[n] = ws
with open(os.path.join(os.path.dirname(A), 'images.js'), 'w') as f:
    f.write('/* Made by tools/make-images.py: the widths available for each picture. */\nwindow.IMG = ' + json.dumps(widths, separators=(',', ':')) + ';\n')

save(Image.open(A + '/img/portrait-wide.jpg').convert('RGB'), 1920, A + '/img/portrait-wide.webp', 95)
save(Image.open(A + '/img/about-person.png').convert('RGBA'), 658, A + '/img/about-person.webp', 86)

for d in ('breakdown', 'festival'):
    for p in glob.glob('%s/%s/*.jpg' % (A, d)):
        im = Image.open(p).convert('RGB')
        save(im, im.width, stem(p) + '.webp', 80)
        if 'season' not in p:
            save(im, 480, stem(p) + '-480.webp', 78)
save(Image.open(A + '/breakdown/logo.png').convert('RGBA'), 1400, A + '/breakdown/logo.webp', 86)
save(Image.open(A + '/festival/logo.png').convert('RGBA'), 336, A + '/festival/logo.webp', 88)
for p in glob.glob(A + '/clients/*.png'):
    save(Image.open(p).convert('RGBA'), 480, stem(p) + '.webp', 86)

save(Image.open(A + '/img/closing.jpg').convert('RGB'), 1600, A + '/img/closing.webp', 92)
print(len(widths), 'project pictures')
