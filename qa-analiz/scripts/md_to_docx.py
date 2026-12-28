#!/usr/bin/env python3
"""Convert a Markdown QA report to .docx using only the standard library."""
import argparse
import os
import re
import struct
import sys
import zipfile
from xml.sax.saxutils import escape

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
LINK = r"\[[^\]\[]+\]\([^()\s]+(?:\([^()\s]*\)[^()\s]*)*\)"
INLINE = re.compile(r"(`[^`]+`|" + LINK + r"|\*\*.+?\*\*|~~.+?~~|(?<![\w*\\])\*(?=[^\s*])[^*]*[^\s*\\]\*(?![\w*])"
                    r"|(?<![\w*\\])\*[^\s*]\*(?![\w*]))")
LINKS = []
IMAGE = re.compile(r"^\s*!\[([^\]]*)\]\((?:<([^>]+)>|([^)]+))\)\s*$")
IMAGES = []
WP = "http://schemas.openxmlformats.org/drawingml/2006"
BULLET = re.compile(r"^(\s*)[-*]\s+(.*)$")
NUMBER = re.compile(r"^(\s*)\d+[.)]\s+(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*$")
QUOTE = re.compile(r"^\s{0,3}>\s?(.*)$")
SEPARATOR = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
SEVERITY = {"critical": "F4B6B6", "high": "F9D5B0", "medium": "FFF0B8", "low": "DCEBD5"}


def run(text, bold=False, code=False, extra=""):
    # XML 1.0 forbids most control characters, and logs often contain them.
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]", "", text)
    if not code:
        text = re.sub(r"\\([*_`~\[\]>#])", r"\1", text)
        text = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", text)  # "12 480" iki sətrə bölünməsin
    if not text:
        return ""
    props = '<w:rStyle w:val="CodeChar"/>' if code else ""
    props += ("<w:b/>" if bold else "") + extra
    props = f"<w:rPr>{props}</w:rPr>" if props else ""
    return f'<w:r>{props}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def inline(text, bold=False, extra=""):
    out = []
    for i, line in enumerate(re.split(r"<br\s*/?>", text)):
        if i:
            out.append("<w:r><w:br/></w:r>")
        for part in INLINE.split(line):
            if len(part) > 2 and part[0] == part[-1] == "`":
                out.append(run(part[1:-1], bold, True))
            elif re.fullmatch(LINK, part):
                out.append(link(part, bold, extra))
            elif len(part) > 4 and part.startswith("**") and part.endswith("**"):
                out.append(inline(part[2:-2], True, extra))
            elif len(part) > 4 and part.startswith("~~") and part.endswith("~~"):
                out.append(inline(part[2:-2], bold, extra + "<w:strike/>"))
            elif len(part) > 2 and part[0] == part[-1] == "*" and INLINE.fullmatch(part):
                out.append(inline(part[1:-1], bold, "<w:i/>" + extra))
            else:
                out.append(run(part, bold, extra=extra))
    return "".join(out)


def link(part, bold, extra):
    label, target = part[1:-1].split("](", 1)
    if not re.match(r"(https?://|mailto:)", target, re.IGNORECASE):
        return run(label, bold, extra=extra)  # fayl və bölmə linki Word-də işləmir
    LINKS.append(target)
    look = extra + '<w:color w:val="0563C1"/><w:u w:val="single"/>'
    return f'<w:hyperlink r:id="rLink{len(LINKS)}">{run(label.strip("`"), bold, extra=look)}</w:hyperlink>'


def image_size(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ("png",) + struct.unpack(">II", data[16:24])
    if data.startswith(b"\xff\xd8"):
        at = 2
        while at + 9 < len(data) and data[at] == 0xFF:
            if 0xC0 <= data[at + 1] <= 0xCF and data[at + 1] not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[at + 5:at + 9])
                return "jpeg", width, height
            at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def picture(label, target, folder, total):
    """Tək sətirdəki ![izah](fayl.png): səhifəyə sığan ölçüdə, altında izahı ilə."""
    try:
        with open(os.path.join(folder, target.strip()), "rb") as handle:
            data = handle.read()
    except OSError:
        sys.exit(f"Xəta: şəkil tapılmadı: {target}")
    size = image_size(data)
    if not size or not size[1] or not size[2]:
        sys.exit(f"Xəta: yalnız PNG və JPEG şəkil qoyulur: {target}")
    kind, width, height = size
    scale = min(total * 635 / (width * 9525), 12 * 360000 / (height * 9525), 1)
    across, down = int(width * 9525 * scale), int(height * 9525 * scale)
    IMAGES.append((kind, data))
    number, name = len(IMAGES), escape(label, {chr(34): "&quot;"})
    drawing = (f'<w:r><w:drawing><wp:inline xmlns:wp="{WP}/wordprocessingDrawing" distT="0" distB="0" distL="0" distR="0">'
               f'<wp:extent cx="{across}" cy="{down}"/><wp:docPr id="{number}" name="Şəkil {number}" descr="{name}"/>'
               f'<a:graphic xmlns:a="{WP}/main"><a:graphicData uri="{WP}/picture"><pic:pic xmlns:pic="{WP}/picture">'
               f'<pic:nvPicPr><pic:cNvPr id="{number}" name="Şəkil {number}"/><pic:cNvPicPr/></pic:nvPicPr>'
               f'<pic:blipFill><a:blip r:embed="rImage{number}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
               f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{across}" cy="{down}"/></a:xfrm>'
               '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')
    return para(drawing, None, "<w:keepNext/>" if label else "") + (para(inline(f"*{label}*") if "*" not in label else inline(label)) if label else "")


def plain(text):
    text = re.sub(r"\[([^\]\[]+)\]\([^)\s]+\)", r"\1", text)
    return re.sub(r"[`*]|~~", "", text)


def para(content, style=None, extra=""):
    props = (f'<w:pStyle w:val="{style}"/>' if style else "") + extra
    props = f"<w:pPr>{props}</w:pPr>" if props else ""
    return f"<w:p>{props}{content}</w:p>"


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)]


def widths(rows, total):
    """Share the width by content, keeping the longest word whole where possible."""
    count = len(rows[0])
    need, floor = [], []
    for c in range(count):
        cells = [plain(r[c]) for r in rows]
        lines = [s for cell in cells for s in re.split(r"<br\s*/?>", cell)]
        words = [w for s in lines for w in s.split()]
        floor.append(min(max([len(w) for w in words] or [1]), 18) * 115 + 220)
        need.append(max(min(max(len(s) for s in lines), 60), 4) ** 0.8)
    if sum(floor) >= total:
        result = [int(f * total / sum(floor)) for f in floor]
    else:
        spare = total - sum(floor)
        result = [int(f + spare * n / sum(need)) for f, n in zip(floor, need)]
    result[-1] += total - sum(result)
    return result


def table(rows, total):
    count = max(len(r) for r in rows)
    rows = [r + [""] * (count - len(r)) for r in rows]
    cols = widths(rows, total)
    out = ['<w:tbl><w:tblPr><w:tblStyle w:val="ReportTable"/>'
           f'<w:tblW w:w="{total}" w:type="dxa"/><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>'
           + "".join(f'<w:gridCol w:w="{c}"/>' for c in cols) + "</w:tblGrid>"]
    for i, row in enumerate(rows):
        out.append("<w:tr><w:trPr><w:cantSplit/>" + ("<w:tblHeader/>" if i == 0 else "") + "</w:trPr>")
        for cell, width in zip(row, cols):
            fill = "DCE6F1" if i == 0 else SEVERITY.get(cell.strip("* ").lower())
            shade = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
            out.append(f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shade}</w:tcPr>'
                       f'{para(inline(cell, i == 0), "TableText", "<w:keepNext/>" if i == 0 else "")}</w:tc>')
        out.append("</w:tr>")
    out.append("</w:tbl>" + para("", "TableText"))
    return "".join(out)


def convert(text, total, folder="."):
    lines, body, numbered = text.splitlines(), [], 0
    i, in_numbers = 0, False
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        fence = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(fence[1]):
                body.append(para(run(lines[i].expandtabs(4)), "CodeBlock"))
                i += 1
            i += 1
            in_numbers = False
            continue
        if "|" in line and i + 1 < len(lines) and "|" in lines[i + 1] and SEPARATOR.match(lines[i + 1]):
            rows = [split_row(line)]
            i += 2
            while i < len(lines) and lines[i].strip() and "|" in lines[i]:
                rows.append(split_row(lines[i]))
                i += 1
            if body and body[-1].startswith("<w:p>") and "<w:keepNext/>" not in body[-1]:
                # cədvəlin başlığı və ya giriş cümləsi ondan ayrılmasın
                if body[-1].startswith("<w:p><w:pPr>"):
                    body[-1] = re.sub(r'^<w:p><w:pPr>(<w:pStyle [^>]*/>)?', lambda m: m[0] + "<w:keepNext/>", body[-1])
                else:
                    body[-1] = "<w:p><w:pPr><w:keepNext/></w:pPr>" + body[-1][5:]
            body.append(table(rows, total))
            in_numbers = False
            continue
        shot = IMAGE.match(line)
        if shot:
            body.append(picture(shot[1].strip(), shot[2] or shot[3], folder, total))
            i += 1
            continue
        quote = QUOTE.match(line)
        if quote:
            if quote[1].strip():
                body.append(para(inline(quote[1].strip()), "Quote"))
            i += 1
            continue
        heading, bullet, number = HEADING.match(line), BULLET.match(line), NUMBER.match(line)
        if heading:
            body.append(para(inline(heading[2]), f"Heading{min(len(heading[1]), 4)}"))
            in_numbers = False
        elif re.match(r"^\s*([-*_])(\s*\1){2,}\s*$", line):
            in_numbers = False
        elif bullet or number:
            match = bullet or number
            level = min(len(match[1].expandtabs(4)) // 2, 2)
            if number and not in_numbers:
                numbered += 1
                in_numbers = True
            elif bullet and level == 0:
                in_numbers = False
            num_id = numbered + 1 if number else 1
            item = re.sub(r"^\[([ xX])\]\s+", lambda box: "\u2610 " if box[1] == " " else "\u2611 ", match[2])
            body.append(para(inline(item), "ListParagraph",
                             f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="{num_id}"/></w:numPr>'))
        else:
            body.append(para(inline(line.strip())))
            if not line.startswith(" "):
                in_numbers = False
        i += 1
    return "".join(body), numbered


def styles(lang):
    def style(sid, name, ppr="", rpr="", kind="paragraph", based="Normal", default=False):
        base = f'<w:basedOn w:val="{based}"/>' if based else ""
        mark = ' w:default="1"' if default else ""
        ppr = f"<w:pPr>{ppr}</w:pPr>" if ppr else ""
        rpr = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
        return (f'<w:style w:type="{kind}"{mark} w:styleId="{sid}">'
                f'<w:name w:val="{name}"/>{base}<w:qFormat/>'
                f'{ppr}{rpr}</w:style>')

    mono = '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>'
    out = [HEAD, f'<w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr>'
           '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/>'
           f'<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="{escape(lang)}"/></w:rPr></w:rPrDefault>'
           '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
           '</w:docDefaults>', style("Normal", "Normal", based=None, default=True)]
    for level, size in enumerate((36, 28, 24, 22), 1):
        out.append(style(f"Heading{level}", f"heading {level}",
                         f'<w:keepNext/><w:spacing w:before="{0 if level == 1 else 280}" w:after="100"/>'
                         f'<w:outlineLvl w:val="{level - 1}"/>',
                         f'<w:b/><w:color w:val="1F3A5F"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'))
    out += [
        style("ListParagraph", "List Paragraph", '<w:spacing w:after="60"/>'),
        style("Quote", "Quote", '<w:pBdr><w:left w:val="single" w:sz="18" w:space="10" w:color="B8C2CC"/></w:pBdr>'
              '<w:spacing w:after="60"/><w:ind w:left="360"/>', '<w:color w:val="404040"/>'),
        style("TableText", "Table Text", '<w:spacing w:before="30" w:after="30" w:line="240" w:lineRule="auto"/>',
              '<w:sz w:val="18"/><w:szCs w:val="18"/>'),
        style("CodeBlock", "Code Block", '<w:shd w:val="clear" w:color="auto" w:fill="F3F4F6"/>'
              '<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>', mono + '<w:sz w:val="18"/><w:szCs w:val="18"/>'),
        style("CodeChar", "Code Char", rpr=mono, kind="character", based=None),
        '<w:style w:type="table" w:customStyle="1" w:styleId="ReportTable"><w:name w:val="Report Table"/><w:tblPr><w:tblBorders>'
        + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="B8C2CC"/>'
                  for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
        + '</w:tblBorders><w:tblCellMar><w:left w:w="90" w:type="dxa"/><w:right w:w="90" w:type="dxa"/>'
          '</w:tblCellMar></w:tblPr></w:style></w:styles>']
    return "".join(out)


def numbering(count):
    def levels(kind):
        mark = (lambda n: chr(0x2022)) if kind == "bullet" else (lambda n: f"%{n + 1}.")
        return "".join(
            f'<w:lvl w:ilvl="{n}"><w:start w:val="1"/><w:numFmt w:val="{kind}"/>'
            f'<w:lvlText w:val="{mark(n)}"/><w:lvlJc w:val="left"/>'
            f'<w:pPr><w:ind w:left="{(n + 1) * 420}" w:hanging="320"/></w:pPr></w:lvl>' for n in range(3))
    out = [HEAD, f'<w:numbering xmlns:w="{W}">']
    for aid, kind in enumerate(("bullet", "decimal")):
        out.append(f'<w:abstractNum w:abstractNumId="{aid}"><w:multiLevelType w:val="hybridMultilevel"/>{levels(kind)}</w:abstractNum>')
    out.append('<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>')
    for n in range(count):  # one instance per list, so each restarts at 1
        out.append(f'<w:num w:numId="{n + 2}"><w:abstractNumId w:val="1"/>'
                   '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>')
    return "".join(out) + "</w:numbering>"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--landscape", action="store_true")
    parser.add_argument("--lang", default="en-US")
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    args = parser.parse_args()
    if not args.output.lower().endswith(".docx"):
        parser.error("output must end in .docx")
    try:
        with open(args.source, encoding="utf-8-sig") as handle:
            text = handle.read()
    except UnicodeDecodeError:
        sys.exit(f"Xəta: {args.source} UTF-8 deyil")
    except OSError as error:
        sys.exit(f"Xəta: {args.source} açılmır: {error.strerror}")
    if not text.strip():
        sys.exit("Xəta: mənbə faylı boşdur")
    LINKS.clear()
    IMAGES.clear()

    width, height, margin = 11906, 16838, 1080
    orient = ""
    if args.landscape:
        width, height, orient = height, width, ' w:orient="landscape"'
    body, count = convert(text, width - 2 * margin, os.path.dirname(os.path.abspath(args.source)))
    document = (f'{HEAD}<w:document xmlns:w="{W}" xmlns:r="{R}"><w:body>{body}<w:sectPr>'
                '<w:footerReference w:type="default" r:id="rId3"/>'
                f'<w:pgSz w:w="{width}" w:h="{height}"{orient}/>'
                f'<w:pgMar w:top="{margin}" w:right="{margin}" w:bottom="{margin}" w:left="{margin}" '
                'w:header="560" w:footer="560" w:gutter="0"/></w:sectPr></w:body></w:document>')
    footer = (f'{HEAD}<w:ftr xmlns:w="{W}"><w:p><w:pPr><w:jc w:val="right"/></w:pPr>'
              '<w:fldSimple w:instr=" PAGE "><w:r><w:t>1</w:t></w:r></w:fldSimple></w:p></w:ftr>')
    ct = "application/vnd.openxmlformats-officedocument.wordprocessingml"
    parts = {
        "[Content_Types].xml": f'{HEAD}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            + "".join(f'<Default Extension="{kind}" ContentType="image/{kind}"/>' for kind in sorted({kind for kind, _ in IMAGES})) +
            f'<Override PartName="/word/document.xml" ContentType="{ct}.document.main+xml"/>'
            + "".join(f'<Override PartName="/word/{n}.xml" ContentType="{ct}.{t}+xml"/>'
                      for n, t in (("styles", "styles"), ("numbering", "numbering"), ("footer1", "footer")))
            + "</Types>",
        "_rels/.rels": f'{HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f'<Relationship Id="rId1" Type="{R}/officeDocument" Target="word/document.xml"/></Relationships>',
        "word/_rels/document.xml.rels": f'{HEAD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            + "".join(f'<Relationship Id="rId{i}" Type="{R}/{t}" Target="{f}.xml"/>' for i, (t, f) in
                      enumerate((("styles", "styles"), ("numbering", "numbering"), ("footer", "footer1")), 1))
            + "".join(f'<Relationship Id="rLink{i}" Type="{R}/hyperlink" Target="{escape(target, {chr(34): "&quot;"})}" TargetMode="External"/>'
                      for i, target in enumerate(LINKS, 1))
            + "".join(f'<Relationship Id="rImage{i}" Type="{R}/image" Target="media/image{i}.{kind}"/>' for i, (kind, _) in enumerate(IMAGES, 1))
            + "</Relationships>",
        "word/document.xml": document, "word/styles.xml": styles(args.lang),
        "word/numbering.xml": numbering(count), "word/footer1.xml": footer,
    }
    try:
        with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, content in parts.items():
                archive.writestr(name, content)
            for i, (kind, data) in enumerate(IMAGES, 1):
                archive.writestr(f"word/media/image{i}.{kind}", data)
    except PermissionError:
        sys.exit(f"Xəta: {args.output} yazılmır. Fayl Word-də açıqdırsa, bağla")
    except OSError as error:
        sys.exit(f"Xəta: {args.output} yazılmır: {error.strerror}")
    print(f"Yazıldı: {args.output}")


if __name__ == "__main__":
    main()
