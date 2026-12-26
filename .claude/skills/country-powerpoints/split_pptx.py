"""Split a tidied .pptx into smaller parts so that phones can open them.

usage: python3 split_pptx.py in.pptx out.pptx FIRST LAST "Subtitle for the cover"
Keeps slide 1 (the cover, with its subtitle replaced) and slides FIRST to LAST.
Run it on the output of tidy_pptx.py, once for each part.
"""
import posixpath, re, sys, zipfile
from xml.sax.saxutils import escape

src, dst, first, last, sub = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
with zipfile.ZipFile(src) as z:
    order = z.namelist()
    parts = {n: z.read(n) for n in order}

PRES, PRELS = "ppt/presentation.xml", "ppt/_rels/presentation.xml.rels"
pres, prels = parts[PRES].decode(), parts[PRELS].decode()
ids = re.findall(r'<p:sldId id="(\d+)" r:id="([^"]+)"/>', pres)
target = {re.search(r'Id="([^"]+)"', r)[1]: re.search(r'Target="([^"]+)"', r)[1] for r in re.findall(r"<Relationship [^>]*/>", prels)}
keep = [ids[0]] + [ids[i - 1] for i in range(max(first, 2), last + 1)]
kept_ids, dropped = {i for i, _ in keep}, {r for i, r in ids} - {r for _, r in keep}

pres = re.sub(r'<p:sldId id="(\d+)" r:id="[^"]+"/>', lambda m: m[0] if m[1] in kept_ids else "", pres)
pres = re.sub(r'<p14:sldId id="(\d+)"/>', lambda m: m[0] if m[1] in kept_ids else "", pres)
pres = re.sub(r"<p14:section [^>]*>\s*<p14:sldIdLst>\s*</p14:sldIdLst>\s*</p14:section>|<p14:section [^>]*>\s*<p14:sldIdLst/>\s*</p14:section>", "", pres)
prels = re.sub(r"<Relationship [^>]*/>", lambda m: "" if re.search(r'Id="([^"]+)"', m[0])[1] in dropped else m[0], prels)
parts[PRES], parts[PRELS] = pres.encode(), prels.encode()

cover = "ppt/" + target[ids[0][1]].removeprefix("/ppt/")
runs = list(re.finditer(r"<a:t>([^<]*)</a:t>", parts[cover].decode()))
text, m = parts[cover].decode(), runs[1]
parts[cover] = (text[: m.start(1)] + escape(sub) + text[m.end(1):]).encode()

# keep only what can still be reached from the package root
seen, todo = {"[Content_Types].xml"}, [""]
while todo:
    n = todo.pop()
    rel = posixpath.join(posixpath.dirname(n), "_rels", posixpath.basename(n) + ".rels")
    if rel in parts and rel not in seen:
        seen.add(rel)
        for t, ext in re.findall(r'Target="([^"]+)"( TargetMode="External")?', parts[rel].decode()):
            full = t[1:] if t.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(n), t))
            if not ext and full in parts and full not in seen:
                seen.add(full)
                todo.append(full)
parts = {n: d for n, d in parts.items() if n in seen}
ct = parts["[Content_Types].xml"].decode()
ct = re.sub(r'<Override [^>]*PartName="/([^"]+)"[^>]*/>', lambda m: m[0] if m[1] in parts else "", ct)
exts = {n.rsplit(".", 1)[-1].lower() for n in parts}
parts["[Content_Types].xml"] = re.sub(r'<Default [^>]*Extension="([^"]+)"[^>]*/>', lambda m: m[0] if m[1] in exts else "", ct).encode()
if "docProps/app.xml" in parts:
    parts["docProps/app.xml"] = re.sub(r"<Slides>\d+</Slides>", f"<Slides>{len(keep)}</Slides>", re.sub(r"<Notes>\d+</Notes>", "", parts["docProps/app.xml"].decode())).encode()
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n in order:
        if n in parts:
            z.writestr(n, parts[n])
print(dst, len(keep), "slides", sum(map(len, parts.values())), "bytes unpacked")
