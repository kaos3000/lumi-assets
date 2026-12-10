#!/usr/bin/env bash
# Procesa fondos: ventana 3:4 con offset -> Real-ESRGAN x4 -> Lanczos 1536x2048 + unsharp -> PNG + WebP q85 + hoja.
# Uso: bash procesar_lote.sh NN:x_offset [NN:x_offset ...]   (fuente: raw/nivelNN_raw.jpg, apaisada 1280x720)
#   x_offset = borde izquierdo de la ventana 3:4 de altura completa (540x720 en 1280x720). "c" = centrada.
# Variables: MODEL (realesrgan-x4plus | realesrgan-x4plus-anime), HOJA (nombre de la hoja de contacto).
set -euo pipefail
cd "$(dirname "$0")"
ESR=/workspace/tools/realesrgan/realesrgan-ncnn-vulkan
MODEL=${MODEL:-realesrgan-x4plus}; HOJA=${HOJA:-hoja_lote1.png}
W=1536; H=2048; nums=()
mkdir -p fondos
for spec in "$@"; do
  n=${spec%%:*}; x=${spec##*:}; src=raw/nivel${n}_raw.jpg; nums+=("$n")
  sh=$(identify -format %h "$src"); sw=$(identify -format %w "$src"); ww=$((sh*3/4))
  [ "$x" = c ] && x=$(((sw-ww)/2))
  convert "$src" -crop ${ww}x${sh}+${x}+0 +repage /tmp/lumi_win_${n}.png
  up=/tmp/lumi_up_${n}.png
  if [ -x "$ESR" ] && "$ESR" -i /tmp/lumi_win_${n}.png -o "$up" -n "$MODEL" -s 4 -m /workspace/tools/realesrgan/models >/dev/null 2>&1 && [ -s "$up" ]; then
    echo "nivel$n: Real-ESRGAN $MODEL -> $(identify -format %wx%h "$up")"
  else
    echo "nivel$n: Real-ESRGAN falló, uso Lanczos"; convert /tmp/lumi_win_${n}.png -filter Lanczos -resize ${W}x${H}! "$up"
  fi
  convert "$up" -filter Lanczos -resize ${W}x${H}! -unsharp 0x0.8+0.35+0.02 -strip -define png:compression-level=9 fondos/nivel${n}.png
  python3 -c "from PIL import Image;Image.open('fondos/nivel${n}.png').convert('RGB').save('fondos/nivel${n}.webp','WEBP',quality=85,method=6)"
done
args=(); for n in "${nums[@]}"; do args+=(-label "Nivel $n" "fondos/nivel${n}.png"); done
montage "${args[@]}" -tile x1 -geometry 384x512+16+16 -pointsize 30 -font DejaVu-Sans-Bold -background '#1B1530' -fill '#FFE94A' -depth 8 fondos/$HOJA
ls -la fondos
