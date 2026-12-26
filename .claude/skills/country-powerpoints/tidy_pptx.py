"""Clean a generated .pptx so strict apps (phones, Keynote, Google Slides) open it.

usage: python3 tidy_pptx.py in.pptx out.pptx
Removes content-type entries for missing parts, merges identical pictures,
gives every shape on a slide a unique id, and writes the package in standard order.
Also repairs what pptxgenjs writes loosely: zero-height table rows, chart axes that are
never declared, empty notes pages, and a notes master that shares the slides' theme.
"""
import hashlib, pathlib, posixpath, re, sys, zipfile

import pptx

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



def edit(pattern, fn):
    for n in [p for p in parts if re.match(pattern, p)]:
        parts[n] = fn(parts[n].decode()).encode()


def row_height(m):
    size = max([int(x) for x in re.findall(r'<a:rPr [^>]*sz="(\d+)"', m[0])] or [1200])
    pads = [sum(map(int, x)) for x in re.findall(r'marT="(\d+)" marB="(\d+)"', m[0])] or [91440]
    low = int(size * 127 * 1.2) + max(pads)
    return re.sub(r'<a:tr h="(\d+)"', lambda h: f'<a:tr h="{max(int(h[1]), low)}"', m[0], count=1)


def fix_slide(s):
    s = re.sub(r"<a:tr h=.*?</a:tr>", row_height, s, flags=re.S)

    def frame(m):  # the frame must be as tall as its rows
        total = sum(map(int, re.findall(r'<a:tr h="(\d+)"', m[0])))
        return re.sub(r'(<a:ext cx="\d+" cy=)"\d+"', rf'\1"{total}"', m[0], count=1) if total else m[0]

    s = re.sub(r"<p:graphicFrame>.*?</p:graphicFrame>", frame, s, flags=re.S)
    s = re.sub(r'\s+hasCustomPrompt="1"', "", s)
    return s.replace('idx="4294967295"', 'idx="12"')


def fix_chart(s):
    declared = set(re.findall(r'<c:(?:cat|val|ser|date)Ax>\s*<c:axId val="(\d+)"', s))
    s = re.sub(r'<c:axId val="(\d+)"/>', lambda m: m[0] if m[1] in declared else "", s)
    if s.count("<c:lvl>") == s.count("<c:multiLvlStrRef>"):  # one level: plain labels
        s = re.sub(r"</?c:lvl>", "", s).replace("multiLvlStrRef", "strRef").replace("multiLvlStrCache", "strCache")
    if "<c:pieChart>" not in s and "<c:doughnutChart>" not in s:
        s = re.sub(r'<c:showLeaderLines val="\d"/>', "", s)
    return s.replace("<c:spPr/>", "").replace('<c:dispBlanksAs val="span"/>', '<c:dispBlanksAs val="gap"/>')


edit(r"ppt/slides/[^/]+\.xml$", fix_slide)
edit(r"ppt/slideLayouts/[^/]+\.xml$", lambda s: re.sub(r'descr="/[^"]*"', 'descr=""', s).replace('idx="4294967295"', 'idx="12"'))
edit(r"ppt/charts/[^/]+\.xml$", fix_chart)

for n in [p for p in parts if re.match(r"ppt/notesSlides/[^/]+\.xml$", p)]:
    body = re.sub(r"<a:fld.*?</a:fld>", "", parts[n].decode(), flags=re.S)
    if not "".join(re.findall(r"<a:t>([^<]*)</a:t>", body)).strip():
        rels = posixpath.join("ppt/slides/_rels", posixpath.basename(n).replace("notesSlide", "slide") + ".rels")
        parts[rels] = re.sub(rf'<Relationship [^>]*Target="[^"]*/{posixpath.basename(n)}"[^>]*/>', "", parts[rels].decode()).encode()
        del parts[n], parts[f"ppt/notesSlides/_rels/{posixpath.basename(n)}.rels"]

ct = parts.pop("[Content_Types].xml").decode()
nm = "ppt/notesMasters/_rels/notesMaster1.xml.rels"
if nm in parts and b"theme1.xml" in parts[nm] and "ppt/theme/theme2.xml" not in parts:
    parts[nm] = parts[nm].replace(b"theme1.xml", b"theme2.xml")
    # pptxgenjs's notes master is reported to be malformed, so use python-pptx's standard one
    std = pathlib.Path(pptx.__file__).parent / "templates"
    parts["ppt/notesMasters/notesMaster1.xml"] = (std / "notesMaster.xml").read_bytes()
    parts["ppt/theme/theme2.xml"] = (std / "theme.xml").read_bytes()
    ct = ct.replace("</Types>", '<Override PartName="/ppt/theme/theme2.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/></Types>')
    # safe to put in schema order only now that the notes master has its own theme
    pres = parts["ppt/presentation.xml"].decode()
    m = re.search(r"<p:notesMasterIdLst>.*?</p:notesMasterIdLst>", pres, re.S)
    if m:
        pres = pres.replace(m[0], "").replace("<p:sldIdLst>", m[0] + "<p:sldIdLst>", 1)
    pres = pres.replace('<p:notesSz cx="6858000" cy="12192000"/>', '<p:notesSz cx="6858000" cy="9144000"/>')
    parts["ppt/presentation.xml"] = pres.encode()
if "docProps/app.xml" in parts:  # drop title counts that may not match
    parts["docProps/app.xml"] = re.sub(r"<HeadingPairs>.*?</TitlesOfParts>", "", parts["docProps/app.xml"].decode(), flags=re.S).encode()
ct = re.sub(r'<Override [^>]*PartName="/([^"]+)"[^>]*/>', lambda m: m[0] if m[1] in parts else "", ct)
exts = {n.rsplit(".", 1)[-1].lower() for n in parts}
ct = re.sub(r'<Default [^>]*Extension="([^"]+)"[^>]*/>', lambda m: m[0] if m[1] in exts else "", ct)
ct = ct.replace('"image/jpg"', '"image/jpeg"')

with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr("[Content_Types].xml", ct)
    z.writestr("_rels/.rels", parts.pop("_rels/.rels"))
    for n, data in parts.items():
        z.writestr(n, data)
