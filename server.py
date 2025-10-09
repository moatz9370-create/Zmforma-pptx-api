# -*- coding: utf-8 -*-
from flask import Flask, request, send_file, jsonify
import io, os, base64, json, tempfile, requests
from typing import Optional, Tuple, Dict, Any
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.enum.text import PP_ALIGN, MSO_AUTO_SIZE
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn
from PIL import Image

app = Flask(__name__)

def parse_color(col: Optional[str]) -> Optional[Tuple[int,int,int]]:
    if not col:
        return None
    col = str(col).strip()
    try:
        if col.startswith("#") and len(col) == 7:
            return tuple(int(col[i:i+2], 16) for i in (1,3,5))
        if col.lower().startswith("rgb(") and col.endswith(")"):
            r,g,b = [int(x.strip()) for x in col[4:-1].split(",")[:3]]
            return (r,g,b)
        if "," in col:
            r,g,b = [int(x.strip()) for x in col.split(",")[:3]]
            return (r,g,b)
    except Exception:
        return None
    return None

def set_bg_color(slide, rgb: Tuple[int,int,int]):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*rgb)

def add_textbox(slide, x, y, w, h, text="", font="Calibri", size=22, bold=False, italic=False,
                align="left", color="#000000", auto_size=True, bullet=False, level=0, line_spacing=None):
    box = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = box.text_frame
    tf.word_wrap = True
    if auto_size:
        tf.auto_size = MSO_AUTO_SIZE.SHAPE_TO_FIT_TEXT
    lines = text.split("\n") if text else [""]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.level = level
        p.font.name = font
        p.font.size = Pt(size)
        rgb = parse_color(color)
        if rgb: p.font.color.rgb = RGBColor(*rgb)
        p.font.bold = bold
        p.font.italic = italic
        if line_spacing is not None: p.line_spacing = line_spacing
        p.alignment = PP_ALIGN.CENTER if align=="center" else PP_ALIGN.RIGHT if align=="right" else PP_ALIGN.LEFT
        if bullet:
            if p._pPr is None: p._pPr = OxmlElement('a:pPr')
            bu = OxmlElement('a:buChar'); bu.set(qn('a:char'), u'•'); p._pPr.insert(0, bu)
    return box

def add_bullets(slide, x, y, w, h, items, font="Calibri", size=22, color="#000000"):
    box = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    def walk(lst, lvl=0):
        for it in lst:
            if isinstance(it, dict):
                yield (it.get("text",""), lvl)
                for ch in it.get("children", []):
                    if isinstance(ch, list):
                        for z in ch: yield from walk([z], lvl+1)
                    else:
                        yield from walk([ch], lvl+1)
            else:
                yield (str(it), lvl)
    for i,(txt,lvl) in enumerate(walk(items)):
        p = tf.add_paragraph() if i else tf.paragraphs[0]
        p.text = txt
        p.level = lvl
        p.font.name = font
        p.font.size = Pt(size)
        rgb = parse_color(color)
        if rgb: p.font.color.rgb = RGBColor(*rgb)
        if p._pPr is None: p._pPr = OxmlElement('a:pPr')
        bu = OxmlElement('a:buChar'); bu.set(qn('a:char'), u'•'); p._pPr.insert(0, bu)
    return box

def add_image(slide, x, y, w=None, h=None, mode="contain", url=None, data_uri=None):
    if url:
        r = requests.get(url, timeout=30)
        r.raise_for_status()
        img_bytes = io.BytesIO(r.content)
    elif data_uri and data_uri.startswith("data:"):
        header, b64 = data_uri.split(",", 1)
        img_bytes = io.BytesIO(base64.b64decode(b64))
    else:
        raise ValueError("Image requires 'url' or 'data_uri'.")
    import tempfile
    with tempfile.NamedTemporaryFile(delete=False, suffix=".img") as tmp:
        tmp.write(img_bytes.getvalue())
        tmp_path = tmp.name
    from PIL import Image as PILImage
    with PILImage.open(tmp_path) as im:
        iw, ih = im.size
        ratio = iw / ih
    L, T = Cm(x), Cm(y)
    if w and h:
        target_ratio = w / h
        if mode == "contain":
            if ratio > target_ratio:
                new_w, new_h = Cm(w), int(Cm(w) / ratio)
            else:
                new_h, new_w = Cm(h), int(Cm(h) * ratio)
        else:
            if ratio < target_ratio:
                new_h, new_w = Cm(h), int(Cm(h) * ratio)
            else:
                new_w, new_h = Cm(w), int(Cm(w) / ratio)
        L += (Cm(w) - new_w) // 1
        T += (Cm(h) - new_h) // 1
        pic = slide.shapes.add_picture(tmp_path, L, T, width=new_w, height=new_h)
    else:
        kwargs = {}
        if w: kwargs["width"] = Cm(w)
        if h: kwargs["height"] = Cm(h)
        pic = slide.shapes.add_picture(tmp_path, L, T, **kwargs)
    try: os.remove(tmp_path)
    except: pass
    return pic

def add_table(slide, x, y, w, h, rows, cols, data=None, font="Calibri", size=16):
    tbl = slide.shapes.add_table(rows, cols, Cm(x), Cm(y), Cm(w), Cm(h)).table
    if data:
        for r in range(min(rows, len(data))):
            for c in range(min(cols, len(data[r]))):
                cell = tbl.cell(r, c)
                cell.text = str(data[r][c])
                for p in cell.text_frame.paragraphs:
                    p.font.name = font
                    p.font.size = Pt(size)
    return tbl

def add_shape(slide, shape="rectangle", x=1, y=1, w=5, h=2, fill="#EEEEEE", outline="#000000"):
    from pptx.enum.shapes import MSO_SHAPE
    m = {"rectangle": MSO_SHAPE.RECTANGLE, "rounded": MSO_SHAPE.ROUNDED_RECTANGLE, "oval": MSO_SHAPE.OVAL}
    shp = slide.shapes.add_shape(m.get(shape, MSO_SHAPE.RECTANGLE), Cm(x), Cm(y), Cm(w), Cm(h))
    rgb = parse_color(fill)
    if rgb: shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(*rgb)
    rgb = parse_color(outline)
    if rgb: shp.line.color.rgb = RGBColor(*rgb)
    return shp

def set_notes(slide, text: str):
    notes = slide.notes_slide.notes_text_frame
    notes.clear()
    notes.paragraphs[0].text = text

def build_presentation(spec: Dict[str, Any]) -> io.BytesIO:
    prs = Presentation()
    prs.slide_width = Cm(33.867)
    prs.slide_height = Cm(19.05)

    theme = spec.get("theme", {})
    default_font = theme.get("font", "Calibri")
    default_title_size = theme.get("title_size", 40)
    default_text_size = theme.get("text_size", 22)
    default_color = theme.get("color", "#000000")
    global_bg = parse_color(theme.get("background")) if theme.get("background") else None

    for s in spec.get("slides", []):
        slide = prs.slides.add_slide(prs.slide_layouts[6])

        if (col := parse_color(s.get("background_color"))) is not None:
            set_bg_color(slide, col)
        elif global_bg:
            set_bg_color(slide, global_bg)

        if "header" in s:
            add_textbox(slide, 1.0, 0.4, 31.8, 1.0, s["header"], font=default_font, size=12, align="right", color="#666666")
        if "footer" in s:
            add_textbox(slide, 1.0, 18.2, 31.8, 0.8, s["footer"], font=default_font, size=12, align="center", color="#666666")

        if "title" in s:
            add_textbox(slide, 1.2, 1.2, 31.0, 2.5, s["title"], font=default_font,
                        size=s.get("title_size", default_title_size), bold=True,
                        align=s.get("title_align","left"), color=s.get("title_color", default_color))

        for b in s.get("blocks", []):
            t = b.get("type", "text")
            if t == "text":
                add_textbox(slide, b.get("x", 1.2), b.get("y", 4.0), b.get("w", 15.5), b.get("h", 11.0),
                            b.get("text",""), font=b.get("font", default_font), size=b.get("size", default_text_size),
                            bold=b.get("bold", False), italic=b.get("italic", False), align=b.get("align","left"),
                            color=b.get("color", default_color), auto_size=b.get("auto_size", True),
                            bullet=b.get("bullet", False), level=b.get("level", 0), line_spacing=b.get("line_spacing"))
            elif t == "bullets":
                add_bullets(slide, b.get("x", 1.2), b.get("y", 4.0), b.get("w", 15.5), b.get("h", 11.0),
                            b.get("items", []), font=b.get("font", default_font), size=b.get("size", default_text_size),
                            color=b.get("color", default_color))
            elif t == "image":
                add_image(slide, b.get("x", 18.2), b.get("y", 4.0), b.get("w"), b.get("h"),
                          b.get("mode","contain"), url=b.get("url"), data_uri=b.get("data_uri"))
            elif t == "table":
                data = b.get("data", [])
                rows = b.get("rows", len(data) if data else 2)
                cols = b.get("cols", len(data[0]) if data and data[0] else 2)
                add_table(slide, b.get("x", 1.2), b.get("y", 4.0), b.get("w", 31.0), b.get("h", 10.0),
                          rows, cols, data, font=b.get("font", default_font), size=b.get("size", 16))
            elif t == "shape":
                add_shape(slide, b.get("shape","rectangle"), b.get("x",1.0), b.get("y",1.0), b.get("w",5.0), b.get("h",2.0),
                          fill=b.get("fill","#EEEEEE"), outline=b.get("outline","#000000"))

        if "notes" in s:
            set_notes(slide, s["notes"])

    out = io.BytesIO()
    prs.save(out)
    out.seek(0)
    return out

@app.route("/", methods=["GET"])
def index():
    return jsonify({"ok": True, "service": "ZM Forma PPTX API", "endpoint": "/generate"})

@app.route("/generate", methods=["POST"])
def generate():
    try:
        spec = request.get_json(force=True)
        if not spec or "slides" not in spec:
            return jsonify({"error": "JSON invalide: 'slides' manquant"}), 400
        stream = build_presentation(spec)
        return send_file(stream,
                         as_attachment=True,
                         download_name="ZM_Forma_PowerPoint.pptx",
                         mimetype="application/vnd.openxmlformats-officedocument.presentationml.presentation")
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
