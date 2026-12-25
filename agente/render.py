import json, subprocess, sys, os, re, shutil

# Voces neurales de Microsoft (las mas usadas en videos de narracion en TikTok)
VOCES = {"es": ("es-MX-JorgeNeural", "mb-es2"), "en": ("en-US-ChristopherNeural", "en-us")}

def dur_audio(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())

def narrar(texto, idioma, base):
    neural, respaldo = VOCES[idioma]
    mp3 = base + ".mp3"
    if shutil.which("edge-tts"):
        r = subprocess.run(["edge-tts", "--voice", neural, "--rate", "+8%", "--text", texto,
                            "--write-media", mp3], capture_output=True)
        if r.returncode == 0 and os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
            return mp3, "neural"
    wav = base + ".wav"
    subprocess.run(["espeak-ng", "-v", respaldo, "-s", "140", "-w", wav, texto], check=True, capture_output=True)
    return wav, "respaldo"
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
src, out = sys.argv[1], sys.argv[2]
work = os.path.join(os.path.dirname(out), "tmp"); os.makedirs(work, exist_ok=True)
g = json.load(open(src))

def clean(s):  # quitar emojis que la fuente no tiene
    return re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF]", "", s).strip()

def wrap(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines

bg = Image.new("RGB", (W, H))
px = bg.load()
for y in range(H):
    c = (int(8 + 10 * y / H), int(20 + 40 * y / H), int(18 + 20 * y / H))
    for x in range(W): px[x, y] = c

idioma = g.get("idioma", "es"); usadas = set()
n = len(g["escenas"]); parts = []
for i, e in enumerate(g["escenas"]):
    wav, tipo = narrar(e["voz"], idioma, f"{work}/a{i}"); usadas.add(tipo)
    dur = dur_audio(wav) + 0.35
    im = bg.copy(); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, int(W * (i + 1) / n), 14], fill=(46, 204, 113))
    ft = ImageFont.truetype(B, 84); fb = ImageFont.truetype(B, 66)
    y = 430
    for ln in wrap(d, clean(e["titulo"]), ft, W - 140):
        d.text((W // 2, y), ln, font=ft, fill=(46, 204, 113), anchor="mm"); y += 100
    y += 120
    for ln in wrap(d, clean(e["texto"]), fb, W - 160):
        d.text((W // 2, y), ln, font=fb, fill="white", anchor="mm", stroke_width=3, stroke_fill="black"); y += 88
    d.text((W // 2, H - 260), "@reactionvideo502", font=ImageFont.truetype(R, 40), fill=(200, 200, 200), anchor="mm")
    png = f"{work}/s{i}.png"; im.save(png)
    seg = f"{work}/seg{i}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav,
        "-filter_complex", f"[0]scale=1188:-1,zoompan=z='min(zoom+0.0006,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(dur*30)}:s={W}x{H}:fps=30[v];[1]apad[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", seg], check=True)
    parts.append(seg)

lst = f"{work}/list.txt"
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                "-c", "copy", "-movflags", "+faststart", out], check=True)
print("VOZ:", ",".join(sorted(usadas)))
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
                     capture_output=True, text=True).stdout.strip())
