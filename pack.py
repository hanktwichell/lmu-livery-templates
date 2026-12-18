"""Packs a folder of LMU livery templates for templates/.

python3 pack.py <folder with the .psd files> <output folder> [--thumbs <folder with <name>.png>]

Writes <file>.gz for each template, a 320 px <name>.jpg for each one with a picture in the
thumbs folder, and templates.json, the list LMU Paint Booth reads.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import shutil
from concurrent.futures import ProcessPoolExecutor


def safe(n):
    # Release file names: GitHub renames anything else.
    return re.sub(r'[^\w.-]+', '_', n)


def pack(job):
    src, thumbs, out, f = job
    p = os.path.join(src, f)
    name = os.path.splitext(f)[0]
    h = hashlib.sha256()
    with open(p, 'rb') as fi:
        for b in iter(lambda: fi.read(1 << 20), b''):
            h.update(b)
    gz = safe(f) + '.gz'
    with open(p, 'rb') as fi, open(os.path.join(out, gz), 'wb') as raw:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw, compresslevel=6, mtime=0) as fo:
            shutil.copyfileobj(fi, fo, 1 << 20)
    e = {'name': name, 'file': f, 'url': gz, 'size': os.path.getsize(p), 'download': os.path.getsize(os.path.join(out, gz)), 'sha256': h.hexdigest()}
    tp = os.path.join(thumbs, name + '.png') if thumbs else ''
    if tp and os.path.exists(tp):
        from PIL import Image
        im = Image.open(tp).convert('RGB')
        im.thumbnail((320, 320), Image.LANCZOS)
        jpg = safe(name) + '.jpg'
        im.save(os.path.join(out, jpg), quality=82, optimize=True)
        e['thumb'] = jpg
    return e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--thumbs')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    files = sorted(f for f in os.listdir(a.src) if f.lower().endswith(('.psd', '.psb')))
    with ProcessPoolExecutor() as ex:
        items = list(ex.map(pack, [(a.src, a.thumbs, a.out, f) for f in files]))
    with open(os.path.join(a.out, 'templates.json'), 'w') as fo:
        json.dump({'templates': items}, fo, indent=1)
    print(f"{len(items)} templates, {sum(i['size'] for i in items)} bytes, {sum(i['download'] for i in items)} to download")


if __name__ == '__main__':
    main()
