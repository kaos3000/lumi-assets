#!/usr/bin/env bash
# ventana.sh <imagen> <x_offset> [salida]  -> recorte 3:4 de altura completa (H*3/4 x H) desde x_offset
f=$1; x=$2; o=${3:-/tmp/win.jpg}
H=$(identify -format %h "$f"); W=$((H*3/4))
convert "$f" -crop ${W}x${H}+${x}+0 +repage "$o"
