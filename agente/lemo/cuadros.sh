#!/bin/sh
# Hoja de revisión. Uso: sh agente/lemo/cuadros.sh <proyecto> <hoja.jpg> 0 2 6 10 ...
P=$(cd "$1" && pwd); O=$2; case "$O" in /*) ;; *) O=$PWD/$O;; esac; shift 2; rm -rf "$P/stills"; cd "$LIB"
node core/render/still.mjs "$P" "$@" --size 1080x1920 2>&1 | grep -iE "error|fail"; "$PY" core/render/sheet.py "$O" $(ls -v "$P"/stills/*.jpg) --cols 6 --w 330
