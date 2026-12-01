"""About team portraits (colour). Masters: portraits/{avi,anitha}-ai.jpg (864x1152, AI-generated colour portraits
Avi chose on 30 Nov 2026; kept in the layer, not published). Matched 4:5 crop: face width 45% of frame, eye line at
36%, face centre at 48.5%. One shared neutral backdrop: a single luminance gain maps each backdrop to the same grey
(applied equally to R, G and B so colour and neutrality are kept), highlights compressed above it. Light unsharp after
resize. Outputs 320x400 and 640x800 as webp and jpg. Deterministic: run by apply_about.py, output committed."""
from pathlib import Path
from PIL import Image, ImageFilter
import sys
H = Path(__file__).parent
FACE = {'avi': (221, 324, 323.5), 'anitha': (259, 345, 380.5)}   # face box x, width, eye-line y (Haar, 30 Nov)
FACE_FR, EYE_Y, CX, BACKDROP, WHITE = .45, .36, .485, 228, 250
def crop_box(name):
    x, w, ey = FACE[name]; W = w / FACE_FR; Hh = W * 1.25
    x0 = round(x + w / 2 - CX * W); y0 = round(ey - EYE_Y * Hh)
    return (x0, y0, x0 + round(W), y0 + round(W * 1.25))
def level(im):
    L = im.convert('L'); w, h = L.size; px = L.load()
    patch = sorted(px[x, y] for x in range(8, w - 8) for y in range(8, 40))   # whole top band
    bd = patch[len(patch) // 2]
    def f(v):
        if v <= bd: return round(v * BACKDROP / bd)
        return round(BACKDROP + (v - bd) * (WHITE - BACKDROP) / max(1, 255 - bd))
    return im.point([f(v) for v in range(256)] * 3), bd
def build(people_dir):
    D = Path(people_dir); out = {}
    for name in FACE:
        box = crop_box(name)
        im = Image.open(H / 'portraits' / f'{name}-ai.jpg').convert('RGB')
        assert box[0] >= 0 and box[1] >= 0 and box[2] <= im.width and box[3] <= im.height, (name, box)
        im, bd = level(im.crop(box))
        for w in (640, 320):
            r = im.resize((w, w * 5 // 4), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=.8 if w == 640 else .5, percent=35, threshold=2))
            r.save(D / f'{name}-team-{w}.webp', quality=84, method=6)
            r.save(D / f'{name}-team-{w}.jpg', quality=84, optimize=True, progressive=True)
        out[name] = (box, bd)
    return out
if __name__ == '__main__':
    print(build(sys.argv[1] if len(sys.argv) > 1 else H.parents[1] / 'src/assets/people'))
