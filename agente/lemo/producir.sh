#!/bin/sh
# Render completo. Uso (tras ". agente/lemo/preparar.sh"): sh agente/lemo/producir.sh <proyecto> <salida.mp4>
set -e; K=$(cd "$(dirname "$0")" && pwd); P=$(cd "$1" && pwd); O=$(cd "$(dirname "$2")" && pwd)/$(basename "$2"); mkdir -p "$P/out"; cd "$LIB"
node core/render/events.mjs "$P" --size 1080x1920 | tail -1
"$PY" "$K/mezcla.py" "$P"
node core/render/video.mjs "$P" --size 1080x1920 --fps 30 --workers 4 --out "$P/out/video.mp4" 2>&1 | tail -1
LEMO_COLOR=bt709 sh core/render/mux.sh "$P/out/video.mp4" "$P/out/mix.wav" "$O" 30 0 2>&1 | tail -3
ffmpeg -hide_banner -i "$O" 2>&1 | grep -E "Duration|Video:|Audio:"
