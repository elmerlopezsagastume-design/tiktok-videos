"""Narra un texto con edge-tts confiando en el CA del proxy de la sesion si existe.
Uso: python3 tts.py VOZ "texto" salida.mp3"""
import asyncio, os, ssl, sys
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

voz, texto, out = sys.argv[1], sys.argv[2], sys.argv[3]
rate = sys.argv[4] if len(sys.argv) > 4 else "+8%"
asyncio.run(edge_tts.Communicate(texto, voz, rate=rate).save(out))
