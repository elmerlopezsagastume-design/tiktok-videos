#!/bin/sh
# Instala Lemo-Opuscar en una versión fija ya revisada. Uso: . agente/lemo/preparar.sh   (deja LIB, PY y PATH listos)
LIB=${LIB:-$HOME/lemo-opuscar}; COMMIT=439b98af08b04400f8fd8a8dd19cd773c0c96532
if [ ! -d "$LIB/core/render" ]; then
  git clone --quiet --filter=blob:none --no-checkout https://github.com/lemomo-ai/lemo-opuscar.git "$LIB" && git -C "$LIB" checkout --quiet $COMMIT
fi
LEMO_OPUSCAR_HOME="$LIB" sh "$LIB/plugin/skills/lemo-opuscar/scripts/setup.sh" deps
PY="$LIB/.venv/bin/python"
if command -v uv >/dev/null; then uv pip install --quiet --python "$PY" edge-tts certifi soundfile scipy imageio-ffmpeg
else "$PY" -m pip install --quiet edge-tts certifi soundfile scipy imageio-ffmpeg; fi
mkdir -p "$HOME/lemo-bin"; ln -sf "$("$PY" -c 'import imageio_ffmpeg,glob,os;print(glob.glob(os.path.join(os.path.dirname(imageio_ffmpeg.__file__),"binaries","ffmpeg*"))[0])')" "$HOME/lemo-bin/ffmpeg"
PATH="$HOME/lemo-bin:$PATH"; export LIB PY PATH
ffmpeg -version | head -1; echo "LISTO LIB=$LIB"
