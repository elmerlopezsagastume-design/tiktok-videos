"""Narra un texto con edge-tts (voz neural) y guarda los tiempos de cada palabra.
Confia en el CA del proxy de la sesion si existe.
Uso: python3 tts.py VOZ "texto" salida.mp3 [rate]
Escribe salida.mp3 y salida.mp3.json con [[palabra, inicio_seg, fin_seg], ...]"""
import asyncio, json, os, ssl, sys
import edge_tts
import edge_tts.communicate as com

CA = "/root/.ccr/ca-bundle.crt"
if os.path.exists(CA):
    ctx = ssl.create_default_context(cafile=CA)
    com.SSL_CTX = ctx
    try:
        import edge_tts.network as net
        net.SSL_CTX = ctx
    except Exception:
        pass


async def main(voz, texto, out, rate):
    c = edge_tts.Communicate(texto, voz, rate=rate, boundary="WordBoundary")
    words = []
    with open(out, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append([ch["text"], s, s + ch["duration"] / 1e7])
    json.dump(words, open(out + ".json", "w"), ensure_ascii=False)


voz, texto, out = sys.argv[1], sys.argv[2], sys.argv[3]
rate = sys.argv[4] if len(sys.argv) > 4 else "+14%"
asyncio.run(main(voz, texto, out, rate))
