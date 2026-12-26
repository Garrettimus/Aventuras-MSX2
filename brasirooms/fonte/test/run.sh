#!/bin/sh
# Uso: test/run.sh <pasta> [carregar] — partida automática da versão em disquete (BDOS simulada)
set -e
cd "$(dirname "$0")/.."
OUT=$1; rm -rf "$OUT"; mkdir -p "$OUT"
python3 test/play_disk.py "$OUT/play.tcl" "$OUT" $2
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout 900 openmsx -machine C-BIOS_MSX2 \
  -script "$OUT/play.tcl" >"$OUT/openmsx.log" 2>&1 || true
python3 test/topng.py "$OUT"
echo "capturas: $(ls $OUT/*.png 2>/dev/null | wc -l)"
