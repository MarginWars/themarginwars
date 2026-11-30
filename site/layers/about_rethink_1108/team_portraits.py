"""About team portraits: one matched pair from the 400x500 print masters (highest native resolution in the repo).
Same square crop geometry (eye line at 36%, face centre at 47%, matched head height), baked greyscale,
backdrops levelled to the same grey, highlights compressed so the white jacket keeps detail, light unsharp after
resize. No retouching, no generated pixels. Deterministic: run by apply_about.py, output committed."""
from pathlib import Path
from PIL import Image, ImageFilter
import sys
CROPS = {'avi': (5, 10, 343, 348), 'anitha': (0, 22, 400, 422)}   # from face boxes (115px @163,131 / 147px @188,166)
BACKDROP, WHITE = 226, 248
def level(im):
    w, h = im.size; px = im.load()
    patch = sorted(px[x, y] for x in list(range(8, 48)) + list(range(w - 48, w - 8)) for y in range(8, 48))
    bd = patch[len(patch) // 2]
    def f(v):   # linear gain to the shared backdrop grey (shadows keep their own depth), then compress highlights
        if v <= bd: return round(v * BACKDROP / bd)
        return round(BACKDROP + (v - bd) * (WHITE - BACKDROP) / max(1, 255 - bd))
    return im.point([f(v) for v in range(256)]), bd
def build(people_dir):
    D = Path(people_dir); out = {}
    for name, box in CROPS.items():
        im = Image.open(D / f'{name}-print.jpg').convert('L').crop(box)
        im, bd = level(im)
        for size in (640, 320):
            r = im.resize((size, size), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.0 if size == 640 else .6, percent=45, threshold=2))
            r.save(D / f'{name}-team-{size}.webp', quality=86, method=6)
        out[name] = bd
    return out
if __name__ == '__main__':
    print(build(sys.argv[1] if len(sys.argv) > 1 else 'site/src/assets/people'))
