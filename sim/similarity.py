"""Visual similarity between an agent's render and the reference render. DRAFT v0.1, 18 Dec 2026.

usage: python similarity.py <reference.png> <output.png> [--json out.json]

Preprocessing (same for every pair, fixed before the pilot):
 1. Convert to RGB on a white background.
 2. Crop each image to the bounding box of pixels that differ from the background colour
    (the colour of the top-left pixel) by more than 8 in any channel, plus 16 px of margin.
    An image with no such pixels is "empty": no similarity is computed (separate outcome).
 3. Pad both crops with white to the same canvas: the larger width and the larger height of the two, content at top-left.
 4. LPIPS and DINOv2 inputs: the padded canvas resized to 512 px on the longer side (bilinear), padded to square with white.
Measures:
 - LPIPS (AlexNet, lpips package, version 0.1 weights): distance, lower = more similar. Primary visual measure.
 - DINOv2 (facebook/dinov2-small, CLS embedding): cosine similarity. Exploratory.
 - SSIM (scikit-image, grayscale, on the padded canvas at full size): Exploratory baseline.
"""
import argparse, json, sys
import numpy as np
from PIL import Image

def load(p):
    im = Image.open(p)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg
    return im.convert('RGB')

def crop_content(im, thr=8, margin=16):
    a = np.asarray(im).astype(np.int16)
    bgc = a[0, 0]
    mask = (np.abs(a - bgc) > thr).any(axis=2)
    if not mask.any():
        return None
    ys, xs = np.where(mask)
    y0, y1 = max(ys.min() - margin, 0), min(ys.max() + margin + 1, a.shape[0])
    x0, x1 = max(xs.min() - margin, 0), min(xs.max() + margin + 1, a.shape[1])
    return im.crop((x0, y0, x1, y1))

def pad_to(im, w, h):
    c = Image.new('RGB', (w, h), (255, 255, 255))
    c.paste(im, (0, 0))
    return c

def square512(im):
    s = 512 / max(im.size)
    im = im.resize((max(1, round(im.size[0] * s)), max(1, round(im.size[1] * s))), Image.BILINEAR)
    return pad_to(im, 512, 512)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('reference'); ap.add_argument('output'); ap.add_argument('--json')
    a = ap.parse_args()
    ref, out = crop_content(load(a.reference)), crop_content(load(a.output))
    res = {'reference': a.reference, 'output': a.output, 'empty_reference': ref is None, 'empty_output': out is None}
    if ref is None or out is None:
        print(json.dumps(res)); json.dump(res, open(a.json, 'w')) if a.json else None; return
    W, H = max(ref.size[0], out.size[0]), max(ref.size[1], out.size[1])
    refp, outp = pad_to(ref, W, H), pad_to(out, W, H)
    res['canvas'] = [W, H]; res['ref_crop'] = list(ref.size); res['out_crop'] = list(out.size)

    from skimage.metrics import structural_similarity
    g = lambda im: np.asarray(im.convert('L'), dtype=np.float64)
    res['ssim'] = float(structural_similarity(g(refp), g(outp), data_range=255))

    import torch, lpips
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    def t(im):  # [-1, 1], NCHW
        x = torch.from_numpy(np.asarray(square512(im), dtype=np.float32) / 127.5 - 1).permute(2, 0, 1)[None]
        return x.to(dev)
    with torch.no_grad():
        # LPIPS linear weights: the lpips 0.1.4 package's v0.1 alex.pth (SHA-256 df73285e…), converted once to a plain tensor
        # file (lpips_alex_v0.1_lin.pt, SHA-256 7de89c67…) so that it loads with weights_only=True.
        loss = lpips.LPIPS(net='alex', pretrained=False, verbose=False)
        import os
        sd = torch.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lpips_alex_v0.1_lin.pt'), map_location='cpu', weights_only=True)
        import re as _re
        sd = {_re.sub(r'^lin(\d)\.', r'lins.\1.', k): v for k, v in sd.items()}   # same renaming as lpips' own loader
        missing = loss.load_state_dict(sd, strict=False)   # backbone: torchvision AlexNet ImageNet weights (pnet_rand=False)
        assert not [k for k in missing.missing_keys if k.startswith('lins')] and not missing.unexpected_keys, missing
        loss = loss.to(dev).eval()
        res['lpips_alex'] = float(loss(t(refp), t(outp)).item())
        from transformers import AutoImageProcessor, AutoModel
        proc = AutoImageProcessor.from_pretrained('facebook/dinov2-small')
        model = AutoModel.from_pretrained('facebook/dinov2-small').to(dev).eval()
        emb = []
        for im in (refp, outp):
            inp = proc(images=square512(im), return_tensors='pt', do_center_crop=False).to(dev)
            emb.append(model(**inp).last_hidden_state[:, 0])
        res['dinov2_cosine'] = float(torch.nn.functional.cosine_similarity(emb[0], emb[1]).item())
    res['versions'] = {'torch': torch.__version__, 'lpips_weights': 'alex v0.1', 'dinov2': 'facebook/dinov2-small'}
    print(json.dumps(res))
    if a.json:
        json.dump(res, open(a.json, 'w'), indent=1)

if __name__ == '__main__':
    main()
