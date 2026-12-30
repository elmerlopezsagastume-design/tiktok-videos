"""Genera un video vertical 1080x1920 estilo TikTok a partir de un guion JSON.
- Voz neural (edge-tts via tts.py) con respaldo espeak-ng
- Subtitulos grandes palabra por palabra sincronizados con la voz
- Ilustracion (emoji) animada por escena, tarjeta con el dato clave
- Transiciones entre escenas, barra de progreso
- Musica de fondo original (sintetizada) + efectos de sonido
Uso: python3 render.py guion.json salida.mp4 [--sin-voz]
  --sin-voz: la voz neural solo se usa para medir los tiempos; el video sale con musica y efectos,
             sin narracion, para que Elmer grabe su propia voz leyendo los subtitulos (aporte original).
Guion: {"idioma":"es|en","titulo","caption","escenas":[{"titulo","texto","voz","emoji"(opcional)}],
        "portada": {"etiqueta","texto","resalta","emoji"} (opcional; si falta se arma con la escena 1)}
MODO 3D: si las escenas traen "escena3d": {"set","efecto","camara","cielo","letrero","pose","direccion","variante"},
  el fondo de cada escena es un escenario 3D animado (agente/escenas3d/mundo.html, renderizado con render3d.js):
  sets: taller garaje oficina ciudad banco fabrica tienda escenario dinero grafica casa mundo
  efectos: ninguno fuego lluvia confeti monedas billetes brillos | camaras: orbita acercar alejar paneo arriba frente primerplano descenso
  cielos: dia atardecer noche tormenta | poses: parado celebrando triste trabajando pensando señalando caminando
PORTADA: el primer cuadro del video es la portada que TikTok muestra en el perfil y en el feed.
  Se dibuja una portada llamativa (etiqueta de serie, emoji gigante, titular enorme con palabras
  resaltadas en amarillo) que se ve el primer segundo y luego pasa a la escena 1.
"""
import json, os, re, subprocess, sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FE = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
VOCES = {"es": ("es-MX-JorgeNeural", "mb-es2"), "en": ("en-US-ChristopherNeural", "en-us")}
PALETAS = [((10, 32, 24), (18, 74, 52), (46, 204, 113)),
           ((12, 18, 44), (30, 46, 110), (90, 170, 255)),
           ((40, 10, 30), (100, 24, 70), (255, 99, 160)),
           ((36, 22, 6), (110, 64, 10), (255, 190, 60)),
           ((24, 10, 44), (66, 30, 120), (180, 130, 255))]
EMOJI_DEF = ["💰", "🤔", "📉", "💸", "📊", "🧠", "✅", "🏦", "🚀", "📌", "🔥", "💡", "👇", "🎯"]

args = [a for a in sys.argv[1:] if not a.startswith("--")]
SIN_VOZ = "--sin-voz" in sys.argv
src, out = args[0], args[1]
work = os.path.join(os.path.dirname(os.path.abspath(out)), "tmp_render")
os.makedirs(work, exist_ok=True)
g = json.load(open(src))
idioma = g.get("idioma", "es")
random.seed(len(g.get("titulo", "")))


def sin_emoji(s):
    return re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]", "", s).strip()


def dur_audio(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())


def leer_audio(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def narrar(texto, base):
    neural, respaldo = VOCES[idioma]
    neural = g.get("voz_neural") or neural  # p. ej. es-MX-DaliaNeural, es-US-AlonsoNeural
    rate = g.get("velocidad", "+14%")
    mp3 = base + ".mp3"
    for _ in range(2):
        r = subprocess.run([sys.executable, os.path.join(AQUI, "tts.py"), neural, texto, mp3, rate], capture_output=True)
        if r.returncode == 0 and os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
            words = json.load(open(mp3 + ".json")) if os.path.exists(mp3 + ".json") else []
            return mp3, words, "neural"
    wav = base + ".wav"
    subprocess.run(["espeak-ng", "-v", respaldo, "-s", "145", "-w", wav, texto], check=True, capture_output=True)
    return wav, [], "respaldo"


def tiempos_estimados(texto, dur):
    ws = texto.split()
    tot = sum(len(w) + 2 for w in ws) or 1
    t, res = 0.1, []
    for w in ws:
        d = (dur - 0.2) * (len(w) + 2) / tot
        res.append([w, t, t + d]); t += d
    return res


def wrap(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw: cur = t
            else:
                if cur: lines.append(cur)
                cur = w
        if cur: lines.append(cur)
    return lines


def emoji_img(ch, size):
    f = ImageFont.truetype(FE, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
    bb = im.getbbox()
    if not bb:
        return None
    im = im.crop(bb)
    s = size / max(im.size)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    sh = Image.new("RGBA", (im.width + 80, im.height + 80), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 140), (40, 60), im)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    sh.alpha_composite(im, (40, 40))
    return sh


def fondo(pal, seed):
    a, b, acc = pal
    y = np.linspace(0, 1, H)[:, None, None]
    img = (np.array(a)[None, None, :] * (1 - y) + np.array(b)[None, None, :] * y).repeat(W, axis=1)
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H:4, 0:W:4]
    for _ in range(3):
        cx, cy, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(300, 600)
        m = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))
        m = np.kron(m, np.ones((4, 4)))[:H, :W, None]
        img = img + m * np.array(acc)[None, None, :] * 0.18
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def capa_titulo(txt, acc):
    f = ImageFont.truetype(FB, 80)
    im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ls = wrap(d, sin_emoji(txt).upper(), f, W - 120)[:3]
    y = 165 - (len(ls) - 1) * 48
    for ln in ls:
        d.text((W // 2, y), ln, font=f, fill=acc, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0)); y += 96
    return im


def capa_tarjeta(txt, acc):
    txt = sin_emoji(txt)
    if not txt:
        return None
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    for tam in (54, 48, 42, 38):
        f = ImageFont.truetype(FB, tam)
        ls = wrap(tmp, txt, f, W - 240)
        if len(ls) <= 4: break
    ls = ls[:5]; lh = int(tam * 1.3)
    h = 60 + lh * len(ls)
    im = Image.new("RGBA", (W - 140, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 141, h - 1], 36, fill=(255, 255, 255, 236))
    d.rounded_rectangle([0, 0, 18, h - 1], 9, fill=acc + (255,))
    y = 30 + lh // 2
    for ln in ls:
        d.text(((W - 140) // 2 + 6, y), ln, font=f, fill=(20, 20, 28), anchor="mm"); y += lh
    return im


def ease_back(t):
    t = min(max(t, 0), 1); c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def ease_out(t):
    t = min(max(t, 0), 1)
    return 1 - (1 - t) ** 3


# ---------- 1. Narracion por escena ----------
escenas, usadas = [], set()
for i, e in enumerate(g["escenas"]):
    f, words, tipo = narrar(e["voz"], f"{work}/a{i}"); usadas.add(tipo)
    a = leer_audio(f)
    dur = len(a) / SR + 0.12  # cortes rapidos: menos silencio entre escenas
    if not words:
        words = tiempos_estimados(e["voz"], len(a) / SR)
    escenas.append(dict(e=e, audio=a, dur=dur, words=words))

TR = 0.28  # duracion transicion
starts, t = [], 0.0
for s in escenas:
    starts.append(t); t += s["dur"]
TOTAL = t
NF = int(math.ceil(TOTAL * FPS))
MODO3D = all(e.get("escena3d") for e in g["escenas"])
BG3D = None
if MODO3D:
    CAMS = ["orbita", "acercar", "paneo", "alejar", "arriba", "orbita"]
    tomas = []
    for i, s_ in enumerate(escenas):
        o = dict(s_["e"]["escena3d"]); o.setdefault("variante", i + 1)
        o.setdefault("camara", CAMS[i % len(CAMS)])
        n = int(round(s_["dur"] * FPS)) if i < len(escenas) - 1 else NF - sum(int(round(x["dur"] * FPS)) for x in escenas[:-1]) + 2
        o["dur"] = n / FPS; tomas.append(o)
    with open(f"{work}/plan3d.json", "w") as fp:
        json.dump({"fps": FPS, "w": 720, "h": 1280, "tomas": tomas}, fp)
    BG3D = f"{work}/fondo3d.mp4"
    subprocess.run(["node", os.path.join(AQUI, "escenas3d", "render3d.js"), f"{work}/plan3d.json", BG3D], check=True)

# ---------- 2. Audio: voz + musica + efectos ----------
n = int(TOTAL * SR) + SR
voz = np.zeros(n, np.float32)
for s, st in zip(escenas, starts):
    i0 = int(st * SR); voz[i0:i0 + len(s["audio"])] += s["audio"]
pk = np.max(np.abs(voz)) or 1
voz = voz / pk * 0.89

tt = np.arange(n) / SR
bpm = 92; beat = 60 / bpm
prog = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)] if idioma == "es" else [(52, 55, 59), (48, 52, 55), (55, 59, 62), (50, 54, 57)]
mus = np.zeros(n, np.float32)
bar = beat * 4
for k in range(int(TOTAL / bar) + 2):
    ch = prog[k % 4]; i0 = int(k * bar * SR); i1 = min(n, int((k + 1) * bar * SR))
    if i0 >= n: break
    tl = tt[i0:i1] - k * bar
    env = np.minimum(1, tl / 0.4) * np.exp(-tl * 0.35)
    for m in ch:
        fr = 440 * 2 ** ((m - 69) / 12)
        mus[i0:i1] += (0.5 * np.sin(2 * np.pi * fr * tl) + 0.15 * np.sin(4 * np.pi * fr * tl)) * env * 0.09
    fb = 440 * 2 ** ((ch[0] - 12 - 69) / 12)
    mus[i0:i1] += np.sin(2 * np.pi * fb * tl) * np.exp(-((tl % beat) * 5)) * 0.10
for k in range(int(TOTAL / beat) + 2):  # bombo y hi-hat suaves
    i0 = int(k * beat * SR)
    if i0 >= n: break
    L = min(int(0.25 * SR), n - i0); tl = np.arange(L) / SR
    if k % 2 == 0:
        mus[i0:i0 + L] += np.sin(2 * np.pi * (50 + 80 * np.exp(-tl * 30)) * tl) * np.exp(-tl * 14) * 0.35
    j0 = int((k + 0.5) * beat * SR); L2 = min(int(0.05 * SR), max(0, n - j0))
    if L2 > 0:
        hh = np.random.default_rng(k).standard_normal(L2) * np.exp(-np.arange(L2) / SR * 90) * 0.04
        mus[j0:j0 + L2] += np.diff(np.concatenate([[0], hh])).astype(np.float32)
mus = mus / (np.max(np.abs(mus)) or 1) * 0.12
mus[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))

sfx = np.zeros(n, np.float32)
rng = np.random.default_rng(7)
for st in starts[1:]:  # whoosh en cada transicion
    L = int(0.45 * SR); i0 = max(0, int((st - 0.18) * SR)); tl = np.arange(L) / SR
    nz = rng.standard_normal(L)
    sm = np.convolve(nz, np.ones(25) / 25, mode="same")
    w = (nz - sm) * np.sin(np.pi * tl / tl[-1]) ** 2 * 0.05 + sm * np.sin(np.pi * tl / tl[-1]) ** 2 * 0.25
    sfx[i0:i0 + L] += w[:max(0, min(L, n - i0))]
for st in starts:  # pop al aparecer la ilustracion
    L = int(0.12 * SR); i0 = int((st + 0.12) * SR); tl = np.arange(L) / SR
    p = np.sin(2 * np.pi * (600 + 900 * tl / tl[-1]) * tl) * np.exp(-tl * 35) * 0.12
    sfx[i0:i0 + L] += p[:max(0, min(L, n - i0))]

if SIN_VOZ:
    voz[:] = 0
    mus = mus * 0.8
mix = voz + mus + sfx
mix = np.clip(mix / max(1.0, np.max(np.abs(mix)) / 0.97), -1, 1)
wav_final = f"{work}/mix.f32"
(np.repeat(mix[:, None], 2, axis=1)).astype(np.float32).tofile(wav_final)

# ---------- 3. Capas por escena ----------
for i, s in enumerate(escenas):
    pal = PALETAS[i % len(PALETAS)]; acc = pal[2]
    s["bg"] = None if MODO3D else fondo(pal, i)
    s["tit"] = capa_titulo(s["e"]["titulo"], (255, 255, 255) if MODO3D else acc)
    s["card"] = capa_tarjeta(s["e"].get("texto", ""), acc)
    em = s["e"].get("emoji") or EMOJI_DEF[i % len(EMOJI_DEF)]
    s["emo"] = emoji_img(em, 330) or emoji_img("💰", 330)
    # subtitulos: grupos de hasta 3 palabras
    grupos, cur = [], []
    for w in s["words"]:
        cur.append(w)
        if len(cur) == 3 or re.search(r"[.,;:?!]$", w[0]):
            grupos.append(cur); cur = []
    if cur: grupos.append(cur)
    s["grupos"] = grupos
    s["tr"] = ["slide", "up", "zoom"][i % 3]

FCAP = ImageFont.truetype(FB, 84)
FMARCA = ImageFont.truetype(FR, 36)
FNUM = ImageFont.truetype(FB, 96); FNUMT = ImageFont.truetype(FB, 34); FCONT = ImageFont.truetype(FB, 40)
# marcador que baja hasta el final (retención): "marcador": {"desde": 10, "hasta": 0, "texto": "para el final"}
MARCADOR = g.get("marcador")


SOMBRA = None
if MODO3D:  # degradado oscuro arriba y abajo para que se lean los textos sobre la escena 3D
    a_ = np.zeros((H, 1), np.float32); yv = np.arange(H)[:, None]
    a_ += np.clip(1 - yv / 560, 0, 1) * 150 + np.clip((yv - 1180) / 740, 0, 1) * 185
    SOMBRA = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat(a_, W, 1).astype(np.uint8)]), "RGBA")


def frame_escena(i, ts, bg=None):
    s = escenas[i]; acc = PALETAS[i % len(PALETAS)][2]
    if MODO3D:
        im = bg.convert("RGBA"); im.alpha_composite(SOMBRA)
        k = ease_out(ts / 0.35); tl = s["tit"].copy()
        if k < 1: tl.putalpha(tl.getchannel("A").point(lambda v: int(v * k)))
        im.alpha_composite(tl, (0, int(90 - 60 * (1 - k))))
        return subtitulos(im, s, ts, 1450)
    im = s["bg"].copy()
    # titulo: entra desde arriba
    k = ease_out(ts / 0.35)
    tl = s["tit"].copy()
    if k < 1: tl.putalpha(tl.getchannel("A").point(lambda v: int(v * k)))
    im.alpha_composite(tl, (0, int(170 - 60 * (1 - k))))
    # ilustracion: pop con rebote y flotacion
    e = s["emo"]; sc = max(0.05, ease_back((ts - 0.1) / 0.45))
    bob = math.sin(ts * 2.2) * 14
    ew, eh = max(1, int(e.width * sc)), max(1, int(e.height * sc))
    ei = e.resize((ew, eh), Image.BILINEAR)
    im.alpha_composite(ei, (W // 2 - ew // 2, int(820 - eh // 2 + bob)))
    # tarjeta con dato clave
    if s["card"] is not None and ts > 0.45:
        kc = ease_out((ts - 0.45) / 0.35); c = s["card"]
        if kc < 1:
            c = c.copy(); c.putalpha(c.getchannel("A").point(lambda v: int(v * kc)))
        im.alpha_composite(c, (70, int(1080 + 50 * (1 - kc))))
    return subtitulos(im, s, ts, 1530)


def subtitulos(im, s, ts, ybase):
    # subtitulos palabra por palabra
    d = ImageDraw.Draw(im)
    g_act = None
    for gr in s["grupos"]:
        if gr[0][1] - 0.05 <= ts:
            g_act = gr
    if g_act and ts <= g_act[-1][2] + 0.6:
        palabras = [sin_emoji(w[0]) for w in g_act]
        textos = [p.upper() for p in palabras]
        anchos = [d.textlength(p, font=FCAP) for p in textos]
        esp = d.textlength(" ", font=FCAP)
        total = sum(anchos) + esp * (len(textos) - 1)
        if total > W - 100:
            f2 = ImageFont.truetype(FB, int(84 * (W - 100) / total)); anchos = [d.textlength(p, font=f2) for p in textos]
            esp = d.textlength(" ", font=f2); total = sum(anchos) + esp * (len(textos) - 1)
        else:
            f2 = FCAP
        x = W / 2 - total / 2
        pop = 1 - ease_out((ts - g_act[0][1]) / 0.12)
        y = ybase - pop * 18
        for w, p, aw in zip(g_act, textos, anchos):
            activo = w[1] - 0.03 <= ts <= w[2] + 0.08
            col = (255, 225, 40) if activo else (255, 255, 255)
            d.text((x, y), p, font=f2, fill=col, anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0))
            x += aw + esp
    return im



# ---------- Portada (primer cuadro = miniatura de TikTok) ----------
PORTADA_DUR = 0.5  # portada breve: la voz y la accion arrancan casi de inmediato
# El perfil de TikTok recorta la miniatura al centro (3:4) y pone el contador de vistas abajo:
# el titular va en el centro (no abajo) para que no lo tape el contador.
Y_TITULAR = 1080


def portada_img():
    pc = g.get("portada") or {}
    e0 = g["escenas"][0]
    etiqueta = sin_emoji(pc.get("etiqueta") or g.get("titulo", "")).upper()
    texto = sin_emoji(pc.get("texto") or e0["titulo"]).upper()
    resalta = set(sin_emoji(pc.get("resalta", "")).upper().split())
    em = pc.get("emoji") or e0.get("emoji") or "💰"
    # fondo oscuro con rayos de luz y brillo central
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ang = np.arctan2(yy - 760, xx - W / 2)
    rayos = (np.sin(ang * 14) > 0.35).astype(np.float32)
    dist = np.sqrt((xx - W / 2) ** 2 + (yy - 760) ** 2)
    glow = np.exp(-(dist / 520) ** 2)
    base = np.array((12, 8, 30), np.float32)
    col1 = np.array((255, 80, 40), np.float32); col2 = np.array((255, 200, 40), np.float32)
    img = base[None, None, :] + (rayos * 0.16 * (1 - np.minimum(dist / 1100, 1)))[:, :, None] * col2 + glow[:, :, None] * col1 * 0.55
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    if MODO3D:
        o = dict(pc.get("escena3d") or e0["escena3d"]); o.setdefault("variante", 1)
        jpg = f"{work}/portada3d.jpg"
        subprocess.run(["node", os.path.join(AQUI, "escenas3d", "render3d.js"), "--foto", json.dumps(o), "3", jpg], check=True)
        im = Image.open(jpg).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
        yv = np.arange(H)[:, None]
        # banda oscura detras del titular (centro de la miniatura) para que se lea sobre cualquier escena
        a_ = np.clip(1 - yv / 520, 0, 1) * 120 + np.exp(-((yv - Y_TITULAR) / 430.0) ** 2) * 190
        im.alpha_composite(Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat(a_, W, 1).astype(np.uint8)]), "RGBA"))
    d = ImageDraw.Draw(im)
    # etiqueta tipo cinta roja
    if etiqueta:
        fe = ImageFont.truetype(FB, 54)
        tw = d.textlength(etiqueta, font=fe)
        if tw > W - 200:
            fe = ImageFont.truetype(FB, int(54 * (W - 200) / tw)); tw = d.textlength(etiqueta, font=fe)
        x0 = W / 2 - tw / 2 - 40
        d.rounded_rectangle([x0, 290, x0 + tw + 80, 390], 50, fill=(230, 20, 50))
        d.text((W / 2, 340), etiqueta, font=fe, fill=(255, 255, 255), anchor="mm")
    # emoji gigante (en 3D la escena ya es la ilustracion)
    if not MODO3D:
        e = emoji_img(em, 470) or emoji_img("💰", 470)
        im.alpha_composite(e, (W // 2 - e.width // 2, 690 - e.height // 2))
    # titular enorme
    for tam in (150, 136, 122, 110, 98, 88):
        ft = ImageFont.truetype(FB, tam)
        ls = wrap(d, texto, ft, W - 110)
        if len(ls) <= 4: break
    lh = int(tam * 1.12)
    y = Y_TITULAR - (len(ls) - 1) * lh / 2
    esp = d.textlength(" ", font=ft)
    for ln in ls:
        ws = ln.split(); anchos = [d.textlength(w, font=ft) for w in ws]
        x = W / 2 - (sum(anchos) + esp * (len(ws) - 1)) / 2
        for w, aw in zip(ws, anchos):
            limpio = re.sub(r"[^\wÁÉÍÓÚÑÜ]", "", w)
            col = (255, 225, 40) if (w in resalta or limpio in {re.sub(r"[^\wÁÉÍÓÚÑÜ]", "", r) for r in resalta}) else (255, 255, 255)
            d.text((x, y), w, font=ft, fill=col, anchor="lm", stroke_width=12, stroke_fill=(0, 0, 0))
            x += aw + esp
        y += lh
    return im


PORTADA = portada_img()


ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error",
                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav_final,
                       "-map", "0:v", "-map", "1:a", "-t", f"{TOTAL:.2f}",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
marca = "@reactionvideo502"
lector = None
if MODO3D:
    lector = subprocess.Popen(["ffmpeg", "-v", "error", "-i", BG3D, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
bg_prev, ultimo = None, {}
for fi in range(NF):
    t = fi / FPS
    i = max(j for j, st in enumerate(starts) if st <= t + 1e-9)
    ts = t - starts[i]
    bg = None
    if MODO3D:
        raw = lector.stdout.read(W * H * 3)
        bg = Image.frombytes("RGB", (W, H), raw) if len(raw) == W * H * 3 else bg_prev
        bg_prev = bg
    im = frame_escena(i, ts, bg)
    ultimo[i] = im
    if i > 0 and ts < TR:  # transicion desde la escena anterior
        old = ultimo.get(i - 1) if MODO3D else frame_escena(i - 1, escenas[i - 1]["dur"] - 0.01)
        k = ease_out(ts / TR); tipo = escenas[i]["tr"]
        base = old.copy()
        if tipo == "slide":
            base.alpha_composite(im, (int(W * (1 - k)), 0)); im = base
        elif tipo == "up":
            base.alpha_composite(im, (0, int(H * (1 - k)))); im = base
        else:
            sc = 0.6 + 0.4 * k; z = im.resize((int(W * sc), int(H * sc)), Image.BILINEAR)
            z.putalpha(int(255 * k)); base.alpha_composite(z, ((W - z.width) // 2, (H - z.height) // 2)); im = base
    if t < PORTADA_DUR:  # portada al inicio, luego se desvanece hacia la escena 1
        k = 0.0 if t < PORTADA_DUR - 0.3 else ease_out((t - (PORTADA_DUR - 0.3)) / 0.3)
        pc = PORTADA.copy()
        if k > 0:
            pc.putalpha(pc.getchannel("A").point(lambda v: int(v * (1 - k))))
        im = im.copy(); im.alpha_composite(pc)
        if k == 0:
            ff.stdin.write(im.convert("RGB").tobytes()); continue
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, int(W * t / TOTAL), 12], fill=(255, 225, 40))
    d.text((W // 2, 1760), marca, font=FMARCA, fill=(230, 230, 230), anchor="mm")
    cont = escenas[i]["e"].get("contador")  # p. ej. "3/8" arriba del título
    if cont:
        d.text((64, 62), cont, font=FCONT, fill=(255, 225, 40), stroke_width=4, stroke_fill=(0, 0, 0))
    if MARCADOR:
        a0, a1 = float(MARCADOR.get("desde", 10)), float(MARCADOR.get("hasta", 0))
        k = min(1.0, max(0.0, (t - PORTADA_DUR) / max(0.1, TOTAL - PORTADA_DUR - 1.0)))
        v = a0 + (a1 - a0) * k; num = f"{v:.0f}"
        d.text((64, 1640), num, font=FNUM, fill=(255, 255, 255), anchor="ls", stroke_width=5, stroke_fill=(0, 0, 0))
        d.text((64 + d.textlength(num, font=FNUM) + 16, 1636), MARCADOR.get("texto", ""), font=FNUMT, fill=(255, 255, 255), anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0))
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
if lector: lector.kill()
print("VOZ:", ",".join(sorted(usadas)), "(sin voz en el video)" if SIN_VOZ else "")
# guion para leer, con el tiempo de inicio de cada escena
with open(os.path.splitext(out)[0] + "-guion.txt", "w") as gt:
    gt.write(g.get("titulo", "") + "\n\nCAPTION PARA TIKTOK:\n" + g.get("caption", "") + "\n\nGUION PARA LEER (sigue los subtitulos del video):\n\n")
    for s_, st in zip(escenas, starts):
        gt.write(f"[{int(st // 60)}:{int(st % 60):02d}] {s_['e']['voz']}\n\n")
print(f"{dur_audio(out):.2f}")
