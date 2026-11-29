"""Renderitzador de carrusels (1080x1350), portades de vídeo i stories (1080x1920) per a @acartoonteacher.
Ús: python3 render.py spec.json carpeta_sortida
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KIT = os.path.dirname(os.path.abspath(__file__))
C = {"crema": "#F7F1E5", "verd": "#5C7C60", "vermell": "#C94A38", "blau": "#3B5875",
     "carbo": "#2B2B2B", "groc": "#E8B54A"}
DARK = {"verd", "vermell", "blau"}
INK = C["carbo"]


def hexrgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def title_font(size):
    return ImageFont.truetype(os.path.join(KIT, "fonts", "BowlbyOne-Regular.ttf"), size)


def body_font(size, weight="Bold"):
    f = ImageFont.truetype(os.path.join(KIT, "fonts", "Montserrat-VF.ttf"), size)
    f.set_variation_by_name(weight)
    return f


def wrap(draw, text, font, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=font) <= width:
                cur = t
            else:
                if cur: lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def text_block(draw, xy, text, font, fill, width, spacing=1.18, align="left"):
    x, y = xy
    lines = wrap(draw, text, font, width)
    lh = int(font.size * spacing)
    for ln in lines:
        lx = x
        if align == "center":
            lx = x + (width - draw.textlength(ln, font=font)) / 2
        draw.text((lx, y), ln, font=font, fill=fill)
        y += lh
    return y


def shadow_text(draw, xy, text, font, fill, width, off=6, spacing=1.05, align="left", shadow=INK):
    x, y = xy
    text_block(draw, (x + off, y + off), text, font, shadow, width, spacing, align)
    return text_block(draw, (x, y), text, font, fill, width, spacing, align)


def background(w, h, color):
    im = Image.new("RGB", (w, h), C[color])
    d = ImageDraw.Draw(im)
    base = hexrgb(C[color])
    dot = tuple(max(0, v - 14) for v in base) if color == "crema" else tuple(min(255, v + 12) for v in base)
    step = 26
    for yy in range(0, h, step):
        for xx in range((yy // step % 2) * step // 2, w, step):
            d.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=dot)
    return im


def card(im, box, fill, radius=34, border=10, shadow=14):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + shadow, y0 + shadow, x1 + shadow, y1 + shadow), radius, fill=INK)
    d.rounded_rectangle(box, radius, fill=fill, outline=INK, width=border)


def pill(im, xy, text, font, fill, fg, pad=(26, 12), border=6, shadow=6, anchor="left"):
    d = ImageDraw.Draw(im)
    tw = d.textlength(text, font=font)
    asc, desc = font.getmetrics()
    w, h = tw + pad[0] * 2, asc + desc + pad[1] * 2 - 6
    x, y = xy
    if anchor == "right": x = x - w
    if anchor == "center": x = x - w / 2
    card(im, (x, y, x + w, y + h), fill, radius=h / 2, border=border, shadow=shadow)
    d.text((x + pad[0], y + pad[1] - 2), text, font=font, fill=fg)
    return (x, y, x + w, y + h)


def avatar(im, name, box_h, anchor_xy, shadow=16, flip=False):
    av = Image.open(os.path.join(KIT, "avatars_png", f"{name}.png")).convert("RGBA")
    av = av.crop(av.getchannel("A").getbbox())
    if flip: av = av.transpose(Image.FLIP_LEFT_RIGHT)
    s = box_h / av.height
    av = av.resize((int(av.width * s), int(av.height * s)), Image.LANCZOS)
    # contorn crema tipus adhesiu + ombra sòlida carbó
    a = av.getchannel("A")
    halo = a.filter(ImageFilter.MaxFilter(11))
    x, y = int(anchor_xy[0] - av.width / 2), int(anchor_xy[1] - av.height)
    sh = Image.new("RGBA", av.size, hexrgb(INK) + (0,)); sh.putalpha(halo)
    im.paste(sh, (x + shadow, y + shadow), sh)
    st = Image.new("RGBA", av.size, hexrgb(C["crema"]) + (0,)); st.putalpha(halo)
    im.paste(st, (x, y), st)
    im.paste(av, (x, y), av)


def chrome(im, i, n, lang, last):
    W, H = im.size
    pill(im, (W - 56, 52), f"{i}/{n}", body_font(30, "Black"), C["crema"], INK, anchor="right")
    pill(im, (56, H - 112), "@acartoonteacher", body_font(28, "ExtraBold"), C["crema"], INK)
    if not last:
        pill(im, (W - 56, H - 112), "LLISCA →" if lang == "ca" else "DESLIZA →",
             body_font(28, "Black"), C["groc"], INK, anchor="right")


def sh_for(color):
    return INK if color in DARK else C["vermell"]


def fg_for(color):
    return C["crema"] if color in DARK else INK


def slide_cover(s, i, n, lang):
    W, H = 1080, 1350
    im = background(W, H, s["bg"]); d = ImageDraw.Draw(im)
    fg = fg_for(s["bg"])
    pill(im, (56, 52), s.get("kicker", ""), body_font(30, "Black"), C["groc"], INK)
    y = shadow_text(d, (64, 170), s["title"], title_font(s.get("title_size", 104)), fg if s["bg"] in DARK else INK, 940, off=7, shadow=sh_for(s["bg"]))
    if s.get("subtitle"):
        y = text_block(d, (68, y + 40), s["subtitle"], body_font(42, "Bold"), fg, 520)
    avatar(im, s["avatar"], s.get("avatar_h", 700), (W - 300, H - 150), flip=s.get("flip", False))
    chrome(im, i, n, lang, False)
    return im


def slide_tips(s, i, n, lang):
    W, H = 1080, 1350
    im = background(W, H, s["bg"]); d = ImageDraw.Draw(im)
    fg = fg_for(s["bg"])
    y = shadow_text(d, (64, 150), s["title"], title_font(64), fg if s["bg"] in DARK else INK, 950, off=5, shadow=sh_for(s["bg"])) + 26
    items = s["items"]
    tf, bf = title_font(48), body_font(40, "SemiBold")
    x0, x1 = 64, W - 78
    tw = x1 - x0 - 34 - 120 - 40
    hs = []
    for it in items:
        th = len(wrap(d, it["title"], tf, tw)) * int(48 * 1.1)
        bh = len(wrap(d, it["body"], bf, tw)) * int(40 * 1.32)
        hs.append(max(160, 40 + th + 18 + bh + 44))
    top, bottom = y, H - 150
    gap = max(36, (bottom - top - sum(hs)) // (len(items) + 1))
    y = top + gap // 2
    for k, it in enumerate(items):
        y0, y1 = y, y + hs[k]
        card(im, (x0, y0, x1, y1), C["crema"] if s["bg"] in DARK else "#FFFDF7")
        num = it.get("num", str(k + 1))
        bx = x0 + 34
        d.rounded_rectangle((bx, y0 + 38, bx + 92, y0 + 130), 22, fill=C[it.get("color", "vermell")], outline=INK, width=6)
        d.text((bx + 46, y0 + 84), num, font=title_font(52), fill=C["crema"], anchor="mm")
        ty = text_block(d, (bx + 120, y0 + 40), it["title"], tf, INK, tw, 1.1)
        text_block(d, (bx + 120, ty + 18), it["body"], bf, INK, tw, 1.32)
        y = y1 + gap
    chrome(im, i, n, lang, False)
    return im


def slide_cta(s, i, n, lang):
    W, H = 1080, 1350
    im = background(W, H, s["bg"]); d = ImageDraw.Draw(im)
    fg = fg_for(s["bg"])
    y = shadow_text(d, (64, 150), s["title"], title_font(84), fg if s["bg"] in DARK else INK, 950, off=6, shadow=sh_for(s["bg"]))
    bf = body_font(40, "Bold")
    hh = sum(len(wrap(d, ln, bf, 500)) * int(40 * 1.28) + 30 for ln in s["lines"]) + 50
    card(im, (64, y + 50, 640, y + 50 + hh), "#FFFDF7")
    yy = y + 90
    for ln in s["lines"]:
        yy = text_block(d, (104, yy), ln, bf, INK, 500, 1.28) + 30
    avatar(im, s["avatar"], s.get("avatar_h", 640), (W - 230, H - 150))
    chrome(im, i, n, lang, True)
    return im


def video_cover(s, out):
    W, H = 1080, 1920
    im = background(W, H, s["bg"]); d = ImageDraw.Draw(im)
    fg = fg_for(s["bg"])
    # zona segura: el text principal dins del 4:5 central (y 285–1635)
    pill(im, (W / 2, 330), s.get("kicker", ""), body_font(36, "Black"), C["groc"], INK, anchor="center")
    y = shadow_text(d, (60, 440), s["title"], title_font(s.get("title_size", 112)), fg if s["bg"] in DARK else INK, 960, off=8, align="center", shadow=sh_for(s["bg"]))
    avatar(im, s["avatar"], s.get("avatar_h", 980), (W / 2, H - 170), flip=s.get("flip", False))
    if s.get("badge"):
        pill(im, (W - 60, H - 620), s["badge"], body_font(34, "Black"), C["vermell"] if s["bg"] != "vermell" else C["verd"], C["crema"], anchor="right")
    pill(im, (W / 2, H - 120), "@acartoonteacher", body_font(30, "ExtraBold"), C["crema"], INK, anchor="center")
    im.save(out, quality=95)


def story(s, out, base_dir="."):
    """Story vertical 1080x1920. Zona segura: el contingut entre y=280 i y=1560
    (a dalt hi ha la barra de progrés i el perfil; a baix, el quadre de resposta)."""
    W, H = 1080, 1920
    im = background(W, H, s["bg"]); d = ImageDraw.Draw(im)
    fg = fg_for(s["bg"]); tfill = fg if s["bg"] in DARK else INK
    kind = s.get("type", "tip")
    if s.get("kicker"):
        pill(im, (W / 2, 290), s["kicker"], body_font(36, "Black"), C["groc"], INK, anchor="center")
    y = shadow_text(d, (60, 400), s["title"], title_font(s.get("title_size", 96)), tfill, 960, off=7,
                    align="center", shadow=sh_for(s["bg"]))
    bottom = 1560
    if kind == "promo":
        img = Image.open(os.path.join(base_dir, s["image"])).convert("RGB")
        cw = s.get("image_w", 600)
        img = img.resize((cw, int(img.height * cw / img.width)), Image.LANCZOS)
        x0, y0 = (W - cw) // 2, y + 50
        card(im, (x0 - 10, y0 - 10, x0 + cw + 10, y0 + img.height + 10), INK, radius=28, border=10, shadow=16)
        im.paste(img, (x0, y0))
        if s.get("badge"):
            pill(im, (W / 2, y0 + img.height + 50), s["badge"], body_font(38, "Black"),
                 C["vermell"] if s["bg"] != "vermell" else C["verd"], C["crema"], anchor="center")
    else:
        if s.get("body"):
            bf = body_font(s.get("body_size", 46), "Bold")
            lines = wrap(d, s["body"], bf, 800)
            lh = int(bf.size * 1.3)
            hh = len(lines) * lh + 90
            y0 = y + 50
            card(im, (90, y0, W - 90, y0 + hh), "#FFFDF7")
            text_block(d, (140, y0 + 45), s["body"], bf, INK, 800, 1.3, align="center")
            y = y0 + hh
        if s.get("avatar"):
            ah = min(s.get("avatar_h", 620), bottom - y - 60)
            if ah > 250:
                avatar(im, s["avatar"], ah, (W / 2, bottom), flip=s.get("flip", False))
        if s.get("badge"):
            pill(im, (W / 2, bottom - 40), s["badge"], body_font(36, "Black"),
                 C["vermell"] if s["bg"] != "vermell" else C["verd"], C["crema"], anchor="center")
    pill(im, (W / 2, bottom + 40), "@acartoonteacher", body_font(30, "ExtraBold"), C["crema"], INK, anchor="center")
    im.save(out, quality=95)


def main(spec_path, outdir):
    spec = json.load(open(spec_path, encoding="utf-8"))
    os.makedirs(outdir, exist_ok=True)
    lang = spec.get("lang", "ca")
    if "carousel" in spec:
        slides = spec["carousel"]; n = len(slides)
        for i, s in enumerate(slides, 1):
            fn = {"cover": slide_cover, "tips": slide_tips, "cta": slide_cta}[s["type"]]
            fn(s, i, n, lang).save(os.path.join(outdir, f"{spec['slug']}_{i}.jpg"), quality=95)
    if "video_cover" in spec:
        video_cover(spec["video_cover"], os.path.join(outdir, f"{spec['slug']}_portada.jpg"))
    if "stories" in spec:
        base = os.path.dirname(os.path.abspath(spec_path))
        for i, s in enumerate(spec["stories"], 1):
            story(s, os.path.join(outdir, f"{spec['slug']}_story{i}.jpg"), base)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
