"""Plata Sin Humo · video v4 (1-dic-2026): formatos con movimiento desde el frame 0.

Uso: python3 kit/psh_v4.py kit/Archivo.ttf SPEC.json OUT.mp4 [seed]

Por qué existe: con v3 (8 slides fijas, 31,7 s) la gente miraba 1-3 s y se iba, y todo el
feed se veía como el mismo bloque naranja. v4 cambia tres cosas:
1. Movimiento en el primer segundo (el recibo se imprime, las opciones entran, las cifras corren).
2. Formatos distintos que se reconocen en el feed: "recibo" y "quiz" (ver kit/ejemplos_v4/).
3. ~18 s en 4 escenas, con el mismo tiempo de lectura por escena que v3 (≤4 palabras por segundo).

Fondos: "verde" (#0F3D2E), "ink" (#121212), "crema" (#F2EEE6). El naranja queda como acento
de marca (cifras, sellos, opción ganadora), no como fondo de todo.
"""
import sys, os, json, subprocess, wave, math, tempfile, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = sys.argv[1]
SPEC = json.load(open(sys.argv[2]))
OUTFILE = sys.argv[3]
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 1
CRF = os.environ.get("CRF", "26")
W, H, FPS, M = 1080, 1920, 30, 90
ORANGE, INK, CREMA, VERDE, PAPEL = "#FF5B1F", "#121212", "#F2EEE6", "#0F3D2E", "#FBF8F1"
GRIS = "#8A857C"
FONDOS = {"verde": (VERDE, CREMA, ORANGE), "ink": (INK, CREMA, ORANGE), "crema": (CREMA, INK, ORANGE)}
_fc = {}


def font(size, weight=800, width=100):
    k = (size, weight, width)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size)
        f.set_variation_by_axes([weight, width])
        _fc[k] = f
    return _fc[k]


def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                if cur:
                    out.append(cur)
                cur = w
        out.append(cur)
    return out


def block(d, x, y, text, f, fill, maxw=W - 2 * M, lh=1.12, align="left"):
    for line in wrap(d, text, f, maxw):
        lx = x + (maxw - d.textlength(line, font=f)) / 2 if align == "center" else x
        d.text((lx, y), line, font=f, fill=fill)
        y += int(f.size * lh)
    return y


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def money(v, dec=False):
    s = f"{v:,.2f}" if dec else f"{int(round(v)):,}"
    return "$" + s.replace(",", "X").replace(".", ",").replace("X", ".")


def fit(d, text, maxw, start, weight=900, floor=60, width=100):
    s = start
    while s > floor and d.textlength(text, font=font(s, weight, width)) > maxw:
        s -= 4
    return font(s, weight, width)


# ---------- piezas comunes ----------
def base(fondo):
    bg, fg, acc = FONDOS[fondo]
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im), bg, fg, acc


def hook(d, text, fg, t_local):
    f = fit(d, text, W - 2 * M, 88)
    y = 190 + int(30 * (1 - ease(t_local / 0.35)))
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fg)
    return y + int(f.size * 1.3)


def chrome(d, fg, progress, seguir=None, t=1.0):
    d.rectangle((0, 0, int(W * progress), 12), fill=ORANGE)
    if seguir:  # v6: pastilla para seguir, desde la segunda escena (no al final, donde solo queda ~8 %)
        f = font(46, 900)
        w = int(d.textlength(seguir, font=f))
        x = M - int((w + 200) * (1 - ease(t / 0.4)))
        d.rounded_rectangle((x, 1462, x + w + 130, 1552), radius=45, fill=ORANGE)
        d.rectangle((x + 34, 1503, x + 66, 1511), fill=INK); d.rectangle((x + 46, 1491, x + 54, 1523), fill=INK)
        d.text((x + 90, 1479), seguir, font=f, fill=INK)
        return
    f = font(30, 900)
    d.text((M, 1560), "PLATA SIN HUMO", font=f, fill=fg)


# ---------- portada (18-dic-2026) ----------
# El primer fotograma es la portada en TikTok (por defecto), Reels (thumbnailOffset 0) y Shorts.
# Antes el frame 0 tenía el recibo/opciones a medio entrar y el gancho arriba (y=190), que la
# cuadrícula del perfil recorta (muestra 3:4 = y 240..1680). Ahora: 0,6 s de portada con el gancho
# grande y centrado, todo entre y 420 y 1500; el texto crece apenas (sí hay movimiento desde el frame 0).
# v6 (29-dic-2026): la portada dura 2 s (antes 0,6: no se alcanzaba a leer y el video cambiaba de texto justo
# antes del segundo 2, donde se va la mayoría) y la cifra "golpea" para que haya movimiento.
COVER_S = 2.0
SEGUIR = "Síguenos: un video al día"
# 22-dic-2026: la primera escena arranca adelantada y sin empuje, para que después de la portada no
# haya casi un segundo de pantalla vacía (la gente se iba en el segundo 2).
ADELANTO = {"quiz": 0.85, "recibo": 0.8}


def portada(fondo, texto, sub=None, t=0.0, cifra=None, abajo=None):
    """v5 (22-dic-2026): si el spec trae portada.cifra, la cifra va gigante sobre un tiquete de papel
    (arriba = texto corto, abajo = remate). Sin cifra, usa la portada de solo texto."""
    im, d, bg, fg, acc = base(fondo)
    z = 1 + 0.03 * ease(t / COVER_S)
    golpe = 0.09 * math.sin(math.pi * min(1, max(0, (t - 0.25) / 0.35)))
    if cifra:
        f = font(112, 900)
        ls = wrap(d, texto, f, W - 2 * M)
        while len(ls) > 3 and f.size > 84:
            f = font(f.size - 6, 900); ls = wrap(d, texto, f, W - 2 * M)
        lh = int(f.size * 1.08)
        d.rounded_rectangle((M, 440, M + 360, 504), radius=32, fill=ORANGE)
        d.text((M + 28, 452), "PLATA SIN HUMO", font=font(32, 900), fill=INK)
        y = 550
        for ln in ls:
            d.text((M, y), ln, font=f, fill=fg); y += lh
        # tiquete con la cifra, girado y a sangre
        tw, th = 1000, 400
        tk = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        td = ImageDraw.Draw(tk)
        td.rectangle((0, 22, tw, th - 22), fill="#FFFFFF" if fondo == "crema" else PAPEL)
        for x in range(0, tw, 40):
            col = "#FFFFFF" if fondo == "crema" else PAPEL
            td.polygon([(x, 23), (x + 20, 0), (x + 40, 23)], fill=col)
            td.polygon([(x, th - 23), (x + 20, th), (x + 40, th - 23)], fill=col)
        def centrado(txt, fc, cy):
            bb = td.textbbox((0, 0), txt, font=fc)
            td.text(((tw - (bb[2] - bb[0])) / 2 - bb[0], cy - (bb[1] + bb[3]) / 2), txt, font=fc, fill=ORANGE)
        if cifra.endswith(" millones"):  # "$3,7 millones" en dos pisos: la cifra manda
            centrado(cifra[:-9], fit(td, cifra[:-9], tw - 90, 240 if "," in cifra else 290, 900, 90, 88), 148)
            centrado("MILLONES", font(96 if "," in cifra else 104, 900, 88), 325)
        else:
            centrado(cifra, fit(td, cifra, tw - 90, 330, 900, 90, 88), th / 2)
        if fondo == "crema":
            sh = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); sh.paste((18, 18, 18, 255), (0, 0), tk.split()[3])
            sh = sh.rotate(3, expand=True, resample=Image.BICUBIC)
            im.paste(sh, ((W - sh.width) // 2 + 12, y + 34), sh)
        k = int(tw * (z + golpe)), int(th * (z + golpe))
        tk = tk.resize(k, Image.LANCZOS).rotate(3, expand=True, resample=Image.BICUBIC)
        im.paste(tk, ((W - tk.width) // 2, y + 20 + (int(th * 1.05) - int(k[1])) // 2), tk)
        y += 20 + 450 + 40
        if abajo:
            block(d, M, y, abajo, fit(d, abajo, W - 2 * M, 84, 900, 58), fg, lh=1.08)
        return im
    f = font(int(132 * z), 900)
    ls = wrap(d, texto, f, W - 2 * M)
    while len(ls) > 4 and f.size > 90:
        f = font(f.size - 8, 900); ls = wrap(d, texto, f, W - 2 * M)
    lh = int(f.size * 1.08)
    fs = font(60, 800)
    ss = wrap(d, sub, fs, W - 2 * M) if sub else []
    h = len(ls) * lh + (40 + len(ss) * 72 if ss else 0)
    y = int(930 - h / 2)
    d.rounded_rectangle((M, y - 110, M + 360, y - 46), radius=32, fill=ORANGE)
    d.text((M + 28, y - 98), "PLATA SIN HUMO", font=font(32, 900), fill=INK)
    for ln in ls:
        d.text((M, y), ln, font=f, fill=fg)
        y += lh
    if ss:
        d.rectangle((M, y + 34, M + 160, y + 42), fill=acc)
        y += 70
        for ln in ss:
            d.text((M, y), ln, font=fs, fill=acc)
            y += 72
    return im


# ---------- escenas ----------
def esc_recibo(s, t, fondo):
    im, d, bg, fg, acc = base(fondo)
    hook(d, s["hook"], fg, t)
    lineas, total = s["lineas"], s["total"]
    pw, x0 = 900, (W - 900) // 2
    n = len(lineas)
    t_lines = [0.35 + 0.45 * i for i in range(n)]
    t_total = t_lines[-1] + 0.6
    t_sello = t_total + 1.1
    # el recibo sube desde abajo en 0,35 s
    y_top = 400 + int(900 * (1 - ease(t / 0.35)))
    alto = 250 + 112 * n + 210
    d.rectangle((x0, y_top, x0 + pw, y_top + alto), fill=PAPEL)
    for k in range(0, pw, 30):  # borde de papel rasgado
        d.polygon([(x0 + k, y_top + alto), (x0 + k + 15, y_top + alto + 18), (x0 + k + 30, y_top + alto)], fill=PAPEL)
    fm = font(50, 700, 66)
    y = y_top + 50
    tit = s.get("titulo_recibo", "RECIBO")
    ft = font(58, 900, 66)
    d.text((x0 + (pw - d.textlength(tit, font=ft)) / 2, y), tit, font=ft, fill=INK)
    y += 95
    for xx in range(x0 + 40, x0 + pw - 40, 22):
        d.line((xx, y, xx + 11, y), fill=GRIS, width=3)
    y += 40
    for i, (lab, val) in enumerate(lineas):
        if t >= t_lines[i]:
            col = ORANGE if (len(lineas[i]) > 2 or i == n - 1) else INK
            d.text((x0 + 40, y), lab.upper(), font=fm, fill=INK)
            d.text((x0 + pw - 40 - d.textlength(val, font=fm), y), val, font=font(50, 900, 66), fill=col if i == n - 1 else INK)
        y += 112
    for xx in range(x0 + 40, x0 + pw - 40, 22):
        d.line((xx, y, xx + 11, y), fill=GRIS, width=3)
    y += 40
    if t >= t_total:
        v = total[1] * ease((t - t_total) / 0.9)
        fbig = fit(d, money(total[1]), pw - 110 - d.textlength(total[0], font=font(66, 900, 66)), 124, 900, 60, 66)
        d.text((x0 + 40, y + 22), total[0], font=font(66, 900, 66), fill=INK)
        txt = money(v)
        d.text((x0 + pw - 40 - d.textlength(txt, font=fbig), y), txt, font=fbig, fill=INK)
    if t >= t_sello and s.get("sello"):
        # sello naranja girado
        k = ease((t - t_sello) / 0.25)
        fs = font(60, 900, 80)
        tw = int(d.textlength(s["sello"], font=fs)) + 60
        st = Image.new("RGBA", (tw, 125), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((3, 3, tw - 3, 122), radius=14, outline=ORANGE, width=7)
        sd.text((30, 24), s["sello"], font=fs, fill=ORANGE)
        sc = 1.6 - 0.6 * k
        st = st.resize((int(tw * sc), int(125 * sc))).rotate(-8, expand=True, resample=Image.BICUBIC)
        im.paste(st, ((W - st.width) // 2, y_top + alto + 60 - st.height // 4), st)
    return im


def esc_quiz(s, t, fondo):
    im, d, bg, fg, acc = base(fondo)
    y = hook(d, s["hook"], acc, t)
    y = block(d, M, y + 40, s["pregunta"], font(64, 800), fg, lh=1.15) + 60
    cw = W - 2 * M
    for i, op in enumerate(s["opciones"]):
        ti = 0.15 + 0.25 * i
        dx = int((1 - ease((t - ti) / 0.4)) * (W + 100)) * (-1 if i == 0 else 1)
        if t < ti:
            continue
        x = M + dx
        d.rounded_rectangle((x, y, x + cw, y + 300), radius=30, fill=ORANGE if i == 0 else CREMA if fondo != "crema" else INK)
        cf = INK if i == 0 or fondo != "crema" else CREMA
        d.text((x + 40, y + 40), op["letra"], font=font(180, 900), fill=cf)
        block(d, x + 210, y + 60, op["titulo"], font(66, 900), cf, maxw=cw - 250, lh=1.05)
        d.text((x + 210, y + 175), op["detalle"], font=font(54, 700), fill=cf)
        y += 340
    if t > 1.2:
        block(d, M, y + 30, s.get("pide", "Comenta A o B antes de ver la respuesta"), font(52, 800), fg)
    return im


def esc_revela(s, t, fondo):
    im, d, bg, fg, acc = base(fondo)
    y = block(d, M, 330, s["titulo"], font(76, 900), fg) + 70
    for i, (lab, v, gana) in enumerate(s["filas"]):
        ti = 0.2 + 0.5 * i
        if t < ti:
            continue
        col = ORANGE if gana else fg
        d.text((M, y), lab, font=font(58, 800), fill=fg)
        texto = isinstance(v, str)  # "1 año", "4 años": se muestra tal cual, sin contar
        fb = fit(d, v if texto else money(v), W - 2 * M, 220)
        d.text((M - 8, y + 70), v if texto else money(v * ease((t - ti) / 0.8)), font=fb, fill=col)
        y += 360
    if s.get("nota") and t > 1.6:
        block(d, M, y + 20, s["nota"], font(62, 900), acc)
    return im


def esc_compara(s, t, fondo):
    im, d, bg, fg, acc = base(fondo)
    y = block(d, M, 360, s["titulo"], font(78, 900), fg) + 70
    for i, (lab, val, hi) in enumerate(s["filas"]):
        ti = 0.15 + 0.35 * i
        if t < ti:
            continue
        w = int((W - 2 * M) * ease((t - ti) / 0.35))
        d.rounded_rectangle((M, y, M + max(w, 60), y + 270), radius=28, fill=ORANGE if hi else (INK if fondo == "crema" else CREMA))
        cf = INK if hi or fondo != "crema" else CREMA
        if w > W - 2 * M - 10:
            d.text((M + 44, y + 40), lab, font=font(58, 800), fill=cf)
            fv = fit(d, val, W - 2 * M - 88, 140)  # que la cifra larga no toque el borde
            d.text((W - M - 44 - d.textlength(val, font=fv), y + 95), val, font=fv, fill=cf)
        y += 305
    if s.get("nota") and t > 1.2:
        block(d, M, y + 40, s["nota"], font(64, 900), fg)
    return im


def esc_pasos(s, t, fondo):
    im, d, bg, fg, acc = base(fondo)
    y = block(d, M, 380, s["titulo"], font(78, 900), fg) + 70
    for i, txt in enumerate(s["pasos"], 1):
        ti = 0.1 + 0.45 * (i - 1)
        if t < ti:
            continue
        off = int(40 * (1 - ease((t - ti) / 0.3)))
        d.ellipse((M + off, y + 4, M + off + 96, y + 100), fill=ORANGE)
        fn = font(60, 900)
        d.text((M + off + 48 - d.textlength(str(i), font=fn) / 2, y + 14), str(i), font=fn, fill=INK)
        y = block(d, M + 135 + off, y + 8, txt, font(62, 700), fg, maxw=W - 2 * M - 135, lh=1.15) + 60
    return im


def esc_cta(s, t, fondo):
    im, d, bg, fg, acc = base(fondo)
    y = block(d, M, 380, s["a"], font(96, 900), fg, lh=1.06) + 60
    y = block(d, M, y, s["b"], font(62, 800), acc, lh=1.12) + 90
    y = block(d, M, y, s["supuestos"], font(34, 600), GRIS if fondo == "crema" else "#BDB7AA", lh=1.3) + 20
    block(d, M, y, "Contenido educativo. No es asesoría financiera personalizada.", font(30, 600), GRIS, lh=1.3)
    return im


ESC = {"recibo": esc_recibo, "quiz": esc_quiz, "revela": esc_revela, "compara": esc_compara, "pasos": esc_pasos, "cta": esc_cta}


def musica(total, seed, ticks):
    sr = 44100
    rng = np.random.default_rng(seed)
    bpm = [100, 104, 96, 108][seed % 4]
    beat = 60 / bpm
    t = np.arange(int(total * sr)) / sr
    a = np.zeros_like(t)
    roots = [[220, 261.63, 196, 246.94], [196, 233.08, 174.61, 220], [246.94, 293.66, 220, 261.63], [174.61, 207.65, 155.56, 196]][seed % 4]
    bar = beat * 4
    for b in range(int(total / bar) + 1):
        f0 = roots[b % 4]
        s0, e0 = int(b * bar * sr), int(min((b + 1) * bar, total) * sr)
        if s0 >= len(t):
            break
        tt = t[s0:e0] - t[s0]
        env = np.minimum(1, tt / 0.05) * np.exp(-tt / (bar * 0.9))
        for mult, amp in [(1, 0.08), (1.5, 0.05), (2, 0.04), (0.5, 0.06)]:
            a[s0:e0] += amp * env * np.sin(2 * np.pi * f0 * mult * tt)
    for k in range(int(total / beat) + 1):
        s0 = int(k * beat * sr)
        if s0 >= len(t):
            break
        seg = t[s0:s0 + int(0.25 * sr)] - t[s0]
        a[s0:s0 + len(seg)] += 0.5 * np.exp(-seg * 18) * np.sin(2 * np.pi * (55 + 60 * np.exp(-seg * 30)) * seg)
        hs = int((k + 0.5) * beat * sr)
        if hs < len(t):
            hseg = t[hs:hs + int(0.05 * sr)] - t[hs]
            a[hs:hs + len(hseg)] += rng.standard_normal(len(hseg)) * np.exp(-hseg * 80) * 0.08
    for tk in ticks:  # "clic" de impresora / aparición
        s0 = int(tk * sr)
        seg = t[s0:s0 + int(0.04 * sr)] - t[s0]
        a[s0:s0 + len(seg)] += 0.35 * np.sin(2 * np.pi * 1800 * seg) * np.exp(-seg * 120)
    fade = np.ones_like(a)
    nf = int(1.2 * sr)
    fade[-nf:] = np.linspace(1, 0, nf)
    a = 0.85 * a * fade / np.max(np.abs(a))
    return a, sr


def main():
    fondo = SPEC.get("fondo", "verde")
    escenas = SPEC["escenas"]
    tmp = tempfile.mkdtemp(prefix="psh4_")
    n, t0, prev, ticks = 0, 0.0, None, []
    pt = SPEC.get("portada", {})
    for k in range(int(COVER_S * FPS)):
        prev = portada(pt.get("fondo", fondo), pt.get("texto", SPEC["hook"]), pt.get("sub", escenas[0].get("pregunta") or escenas[0].get("titulo")), k / FPS, pt.get("cifra"), pt.get("abajo"))
        prev.save(os.path.join(tmp, f"f{n:05d}.jpg"), quality=90)
        n += 1
    t0 = COVER_S
    total = COVER_S + sum(e["dur"] for e in escenas)
    for e in escenas:
        if e["type"] == "recibo":
            ticks += [max(0.0, t0 + 0.35 + 0.45 * i - (ADELANTO["recibo"] if e is escenas[0] else 0)) for i in range(len(e["lineas"]))]
        nf = int(round(e["dur"] * FPS))
        for k in range(nf):
            t = k / FPS
            te = t + (ADELANTO.get(e["type"], 0) if e is escenas[0] else 0)
            im = ESC[e["type"]](dict(e, hook=e.get("hook", SPEC["hook"])), te, e.get("fondo", fondo))
            d = ImageDraw.Draw(im)
            chrome(d, FONDOS[e.get("fondo", fondo)][1], (t0 + t) / total,
                   SPEC.get("seguir", SEGUIR) if e is not escenas[0] else None, t if e is escenas[1] else 1.0)
            if prev is not None and k < 6 and e is not escenas[0]:  # empuje corto entre escenas
                p = ease(k / 6)
                c = Image.new("RGB", (W, H))
                c.paste(prev, (int(-W * p), 0))
                c.paste(im, (int(W * (1 - p)), 0))
                im = c
            im.save(os.path.join(tmp, f"f{n:05d}.jpg"), quality=90)
            n += 1
        prev = im
        t0 += e["dur"]
    a, sr = musica(total, SEED, ticks)
    wav = os.path.join(tmp, "m.wav")
    with wave.open(wav, "w") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%05d.jpg"), "-i", wav,
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-crf", CRF, "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", OUTFILE], check=True)
    shutil.rmtree(tmp)
    print(OUTFILE, round(total, 1), "s")


if __name__ == "__main__":
    main()
