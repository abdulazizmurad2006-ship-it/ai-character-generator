"""Clean a generated .pptx so strict apps (phones, Keynote, Google Slides) open it.

usage: python3 tidy_pptx.py in.pptx out.pptx
Removes content-type entries for missing parts, merges identical pictures,
gives every shape on a slide a unique id, and writes the package in standard order.
"""
import hashlib, posixpath, re, sys, zipfile

src, dst = sys.argv[1:3]
with zipfile.ZipFile(src) as z:
    parts = {n: z.read(n) for n in z.namelist() if not n.endswith("/")}

seen, alias = {}, {}
for n in sorted(p for p in parts if p.startswith("ppt/media/")):
    key = (hashlib.sha256(parts[n]).hexdigest(), n.rsplit(".", 1)[-1])
    if key in seen:
        alias[n] = seen[key]
    else:
        seen[key] = n
for n in alias:
    del parts[n]

for n in list(parts):
    if n.endswith(".rels"):
        base = posixpath.dirname(posixpath.dirname(n))

        def fix(m):
            full = posixpath.normpath(posixpath.join(base, m[1])) if not m[1].startswith("/") else m[1][1:]
            return f'Target="{posixpath.relpath(alias[full], base or ".")}"' if full in alias else m[0]

        parts[n] = re.sub(r'Target="([^"]+)"', fix, parts[n].decode()).encode()
    elif re.match(r"ppt/(slides|slideLayouts)/[^/]+\.xml$", n):
        count = iter(range(1, 10**6))
        parts[n] = re.sub(r'(<p:cNvPr )id="\d+"', lambda m: f'{m[1]}id="{next(count)}"', parts[n].decode()).encode()

ct = parts.pop("[Content_Types].xml").decode()
ct = re.sub(r'<Override [^>]*PartName="/([^"]+)"[^>]*/>', lambda m: m[0] if m[1] in parts else "", ct)
exts = {n.rsplit(".", 1)[-1].lower() for n in parts}
ct = re.sub(r'<Default [^>]*Extension="([^"]+)"[^>]*/>', lambda m: m[0] if m[1] in exts else "", ct)
ct = ct.replace('"image/jpg"', '"image/jpeg"')

with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr("[Content_Types].xml", ct)
    z.writestr("_rels/.rels", parts.pop("_rels/.rels"))
    for n, data in parts.items():
        z.writestr(n, data)
