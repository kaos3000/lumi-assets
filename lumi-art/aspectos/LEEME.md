# Aspectos de Lumi: guía de integración

Para: Dev lverage · Paquete: `com.lverage.lumi` · Fecha: 17-10-2026 · **v2 19-10-2026: Dragón de luz rehecho + direcciones (§2.1)**

No se ha modificado nada del APK. Todo lo de esta carpeta son recursos y especificaciones. El catálogo completo está en `catalogo.json`, y su resumen legible en `catalogo.md`.

## 1. Estructura

```
aspectos/
├─ catalogo.json         ← fuente de verdad (ids, rareza, obtención, paletas, estela, partículas, captura, retroceso, archivos)
├─ catalogo.md           ← el mismo catálogo en tablas y fichas
├─ LEEME.md
├─ presentacion.png      ← hoja de presentación agrupada por rareza (nombre + precio)
├─ vista_previa.mp4      ← 32 s, 1280x720, todas las animaciones sobre un fondo de nivel oscurecido
├─ vista_previa.gif      ← bucle perfecto de las animaciones de lobby (640x360)
├─ vista_direcciones.mp4 ← dragón nuevo + criaturas en las 4 direcciones con la regla de transición
├─ para_assets/aspectos/ ← los archivos NUEVOS o CAMBIADOS ya en .webp con tus nombres (copiar encima de app/src/main/assets/aspectos/)
├─ comun/                ← máscaras para teñir la luciérnaga en Canvas (normales y raros)
│   ├─ vientre_normal.png, vientre_dibujando.png   (L 384x384, alineadas con lumi_normal / lumi_dibujando)
│   ├─ llama_dibujando.png, antenas_dibujando.png  (zona de la llama de propulsión y puntas de antena)
│   └─ mascaras.json     (centro y radio del vientre en px del sprite de 384)
├─ miniaturas/<id>.png   ← 256x256 para la Tienda, con marco del color de rareza, sin texto
└─ <id>/                 ← una carpeta por aspecto (19)
    ├─ idle.png          8 fotogramas · 10 fps · bucle
    ├─ movimiento.png    8 fotogramas · 12 fps · bucle · mirando a la DERECHA
    ├─ movimiento_arriba.png / movimiento_abajo.png   8 fotogramas · 12 fps · bucle (solo criaturas, `orientacion: "hojas4"`)
    ├─ lobby.png         12 fotogramas · 10 fps · bucle (portada / Tienda)
    ├─ lobby@2x.png      igual que lobby a 256 px por fotograma (drawBigLumi en pantallas grandes)
    ├─ estela_textura.png  256x64, repetible en horizontal (brasa_azul, épicos y legendarios)
    └─ captura.png       12 fotogramas de 256 px · 24 fps · se reproduce UNA vez (épicos y legendarios)
```
`src/` contiene los generadores en Python (`gen_aspectos.py`, `gen_tienda.py`, `gen_preview.py`, `export_catalogo.py`). Si se cambia un color en `src/catalogo.py`, basta con volver a ejecutarlos.

## 2. Formato de las hojas

- Las tiras son **horizontales** y van de izquierda a derecha. Cada fotograma es un cuadrado de 128x128 en PNG RGBA con alfa limpio, renderizado a 512 y reducido con alfa premultiplicado.
- El **ancla** es el centro del fotograma, (64, 64), y debe coincidir con la posición de Lumi (`lumi.x, lumi.y`).
- **Escala:** el cuerpo ocupa unos 80 px de los 128, es decir 2 celdas (`LUMI_CELLS = 2.0`). El fotograma completo se dibuja a **3,2 celdas** de lado: `dst = RectF(x − 1.6u, y − 1.6u, x + 1.6u, y + 1.6u)`. Las criaturas grandes se generaron a escala 0,84 para no tocar el borde, así que la misma regla sirve para todos.
- **Bucle perfecto:** el fotograma N+1 equivale al 0. Índice: `frame = ((animT * fps).toInt()) % n`.
- **Movimiento:** está dibujado mirando a la derecha. Hacia la izquierda se espeja horizontalmente, igual que ahora con `facingLeft`. Para arriba y abajo, ver §2.1 (hojas4 / rotar).
- **Cuándo usar cada hoja:** `idle` cuando Lumi está quieta; `movimiento` cuando `board.drawing || retracting`, que es el mismo criterio que gNormal/gDrawing. `lobby` va en la portada y en la ficha de la Tienda, en lugar de `drawBigLumi`.
- Las hojas ya llevan su propio balanceo (bob). Con ellas hay que **desactivar el bob/flutter de código**, o reducirlo a la mitad si se prefiere, para no duplicarlo.
- **Captura:** se dibuja centrada en el punto donde se cerró la zona, a `captura.tamCeldas` celdas de lado (10–14), con 12 fotogramas a 24 fps (0,5 s) que se reproducen una sola vez. En el juego, las tiras de captura de 3072x256 conviene cargarlas en el momento y liberarlas después.
- **Memoria:** una tira de 8x128 ocupa unos 0,5 MB decodificada. Se recomienda cargar solo el aspecto activo con `inPreferredConfig = ARGB_8888` e `inScaled = false` (drawable-nodpi o assets).

### 2.1 Dirección del movimiento (v2)

**Lo que hace hoy `GameView.drawLumi`:** solo guarda `lastPx` y pone `facingLeft = px < lastPx` cuando cambia la columna. Después dibuja `sheets.move` (o `idle`) volteando en horizontal. No se registra `py`, así que al subir o bajar se sigue usando la hoja de lado con la última orientación horizontal. Por eso el aspecto mira de lado en vertical.

**Cada tipo de cuerpo tiene su solución** (campo `orientacion` de cada aspecto en `catalogo.json`):

| `orientacion` | Aspectos | Derecha | Izquierda | Arriba | Abajo |
|---|---|---|---|---|---|
| `hojas4` (base 0°) | estrella_fugaz, colibri, mariposa_vitral, medusa, fenix_alba, dragon_luz, ciervo_estelar | movimiento | movimiento volteado | movimiento_arriba (+ volteo si `facingLeft`) | movimiento_abajo (+ volteo si `facingLeft`) |
| `rotar` (base 0°, máx 30°) | las 12 luciérnagas (normales y raros) | movimiento | movimiento volteado | movimiento con rotación −30° (+30° si `facingLeft`) | movimiento con +30° (−30° si `facingLeft`) |
| `voltear` | ninguno de momento; reservado para cuerpos simétricos | movimiento | volteado | sin cambio | sin cambio |

Las hojas verticales están dibujadas mirando un poco a la derecha (≈15° de inclinación). Así, **la orientación horizontal se conserva al girar** y no hace falta un tercer estado. La luciérnaga no lleva hojas verticales porque es redonda y sus accesorios son procedurales: girarla 90° quedaría raro, y con ±30° se lee bien.

**Regla de transición (sin parpadeo):**
1. **Dirección lógica.** Se calcula en cada tick a partir del cambio de celda: `dx = px − lastPx`, `dy = py − lastPy`. Si `dx != 0`, la dirección es H y además `facingLeft = dx < 0`. Si no, y `dy != 0`, es V (arriba si `dy < 0`). Si no hay cambio de celda, se mantiene la anterior. `lastPy` se guarda y se resetea igual que `lastPx` (línea ~831).
2. **Histéresis.** Una dirección nueva solo se aplica cuando se mantiene **1 celda completa o 90 ms**, lo que llegue antes. Un toque rápido de una celda en zigzag no cambia de hoja.
3. **Diagonales y escaleras.** El movimiento siempre es por celdas, así que una diagonal real llega como H, V, H, V… Se guardan las 4 últimas celdas. Si hay ≥ 2 de cada eje en menos de 250 ms, se considera diagonal: se usa la hoja **horizontal** (con su volteo) y se inclina ±20° hacia el eje vertical (`canvas.rotate`). Así no se alternan hojas en cada celda.
4. **Fundido.** Al cambiar de hoja se dibuja la anterior con alfa 1→0 y la nueva con 0→1 durante **80 ms**. Las dos usan el mismo índice de fotograma (`SkinRules.frame(animT, …)`, que depende del tiempo global), así que la fase de la animación no salta. En `rotar`, el ángulo se interpola (`ang += (objetivo − ang) * min(1, dt * 18)`) en vez de hacer un fundido.
5. **Retroceso.** Se usa la dirección del desplazamiento real (al replegarse, Lumi vuelve por el trazo) a ×1,35 fps. La estela sigue en el naranja reservado.
6. **Quieta.** Al parar, se pasa a `idle` con el último `facingLeft`, con el mismo fundido de 80 ms.

**Pseudocódigo (Kotlin):**
```kotlin
// estado
private var lastPy = -1; private var dirV = 0   // 0 = horizontal, -1 = arriba, 1 = abajo
private var pendDir = 0; private var pendT = 0f; private var prevSheet: Bitmap? = null; private var fadeT = 1f
// en drawLumi (o mejor en update)
val dx = if (lastPx >= 0) px - lastPx else 0; val dy = if (lastPy >= 0) py - lastPy else 0
val want = when { dx != 0 -> 0; dy != 0 -> dy.sign; else -> dirV }
if (dx != 0) facingLeft = dx < 0
if (want != dirV) { if (want != pendDir) { pendDir = want; pendT = 0f } else pendT += dt
    if (pendT >= 0.09f || dx != 0 || dy != 0) { prevSheet = currentSheet(); dirV = want; fadeT = 0f } }
lastPx = px; lastPy = py
val sheet = when { !active -> sheets.idle
    skin.orientacion == "hojas4" && dirV < 0 -> sheets.moveUp ?: sheets.move
    skin.orientacion == "hojas4" && dirV > 0 -> sheets.moveDown ?: sheets.move
    else -> sheets.move }
val tilt = if (skin.orientacion == "rotar" && active) 30f * dirV * (if (facingLeft) -1 else 1) else 0f   // interpolar
fadeT = min(1f, fadeT + dt / 0.08f)
if (fadeT < 1f && prevSheet != null) drawFrame(prevSheet, idx, …, alpha = 1 - fadeT)
drawFrame(sheet, idx, …, flip = facingLeft, rotation = tilt, alpha = fadeT)
```
`SkinSheets` necesita dos campos más (`moveUp`, `moveDown`) que se cargan con `decode(context, "$d/movimiento_arriba.webp")` y `decode(context, "$d/movimiento_abajo.webp")` solo si `orientacion == "hojas4"`. Son unos 0,5 MB más por aspecto activo. Si falta una hoja, se usa `move`.

**Poses verticales:**
- estrella: estela hacia abajo o hacia arriba, mirando en la dirección del movimiento;
- colibrí: empinado −50° o en picado +40°;
- mariposa: aletea fuerte al subir y planea con las alas abiertas al bajar;
- medusa: se contrae con los tentáculos estirados al subir y los abre hacia arriba al bajar;
- fénix: aletazos amplios al subir y planeo con las alas alzadas al bajar;
- dragón: ondula en vertical con la melena al viento;
- ciervo: se encabrita y salta al subir, y aterriza con las patas delanteras estiradas al bajar.

### 2.2 Dragón de luz v2
Se ha rehecho entero: serpiente oriental de unos 110 px de 128 en idle, con melena y bigotes de luz, astas, escamas oro/cian con contorno azul y brillos que recorren el cuerpo, aleta dorsal de luz, cuatro patas, cola en llama de luz (cian, crema y blanco, sin naranja) y el sol `#FFE94A` en la frente.

Archivos nuevos: idle, movimiento, movimiento_arriba/abajo, lobby, lobby@2x (renderizado a 1024 para tener más detalle), captura (el dragón se enrosca y estalla su sol), estela_textura y miniatura. El **id, el precio, el paquete y `estadoTienda` no cambian**.

## 3. Qué es procedural y qué es sprite

| Parte | Normal / Raro | Épico / Legendario |
|---|---|---|
| Cuerpo | sprites actuales (`lumi_normal`, `lumi_dibujando`) + tinte del vientre | sprite (`idle` / `movimiento` / `lobby`) |
| Accesorio (brote, gotas, farol, burbuja, semillas, cinta de aurora, luna, pétalos, chispas, llama azul) | Canvas | incluido en el sprite |
| Glow | `RadialGradient` actual con `glow` del catálogo | ídem |
| Estela | 4 trazos actuales con los colores del catálogo | 2 brillos + cuerpo con textura + núcleo |
| Partículas | sistema simple (abajo) | ídem |
| Captura | destello + anillo + `particulasExtra` | `captura.png` + destello |

Para los normales y raros también se entregan `idle/movimiento/lobby.png` ya generados. Pueden usarse tal cual si es más cómodo que dibujar el accesorio en Canvas. El resultado visual es el mismo.

### 3.1 Tinte del vientre (normales y raros)
1. Se carga `comun/vientre_*.png` como máscara ALPHA_8, alineada píxel a píxel con el sprite de 384.
2. Se pinta el sprite. Luego se pinta encima la máscara con un `Paint` que tenga `ColorFilter` de tipo `LightingColorFilter` o `PorterDuffColorFilter(color, MULTIPLY)` en el color `vientre`, y `xfermode = SRC_ATOP` en una capa (`saveLayer`). Así se tiñe solo el vientre y se mantiene el sombreado.
3. Opcionalmente, en `lumi_dibujando` se tiñen `llama_dibujando.png` con `estela.brillo` y `antenas_dibujando.png` con `vientre`, para que la llama de propulsión no sea naranja. **El Clásico se queda como está.**
4. **Arcoíris:** el vientre usa el tono `h = (44 + (animT*90) % 328) % 360` con S 0,65 y V 1.

### 3.2 Accesorios en Canvas (coordenadas en celdas respecto al centro de Lumi; u = celda)
- **brote:** tallo bezier desde la cabeza (+0,35u, −0,6u) hacia arriba 0,45u, con un balanceo de ±0,06u a 1 Hz y dos hojas elípticas `#5CC46B` y `#7FE08A`.
- **rocío:** dos gotas `#9FE8FF` sobre las puntas de las antenas que suben y bajan 0,04u, con un brillo blanco.
- **farol:** sobre el vientre, 3 costillas de arco `#7A5233` (α 200), dos tapas y un cordel con borla `#FF7896` (rosa; no está en la franja naranja).
- **burbuja:** círculo de radio 1,3u con contorno arcoíris (S 0,45, α 150) más un relleno lavanda (α 40), un reflejo blanco y una pulsación de ±2,5 % a 1 Hz.
- **diente de león:** corona de 56 radios blancos (α 120) de 0,95u con penachos detrás de la cabeza.
- **aurora:** dos cintas onduladas `#50EBBE` y `#5ADCFF` sobre la cabeza, desenfocadas, con fase animT.
- **luna:** creciente blanco a azulado detrás, arriba a la izquierda, con 5 destellos que parpadean.
- **rosa / violeta:** 4–6 pétalos o 10 destellos en órbita elíptica (1,2u × 0,45u) a 1 vuelta cada 0,8 s. Los que tengan sin(a) < 0 van detrás del cuerpo.
- **brasa azul:** llama de 3 lóbulos detrás del cuerpo con capas `#2340B8` → `#4F8BFF` → `#9CC4FF` → `#E8F1FF`.
Como referencia exacta sirven las hojas `idle.png` de cada aspecto y el código de `src/criaturas.py` (funciones `acc_back`, `acc_front` y `orbit_fx`).

### 3.3 Estela
Se reutiliza `drawTrail` tal cual y solo cambian los colores y los anchos (`estela.anchosCeldas`):
`brilloExterior` (α `alfaBrillo`, × shimmer) → `brilloInterior` → `cuerpo` → `nucleo` (α 230).

**Textura** (cuando `estela.textura` no es null): el trail es ortogonal, así que se dibuja **por tramo recto**.
```kotlin
val shader = BitmapShader(tex, Shader.TileMode.REPEAT, Shader.TileMode.CLAMP)
// por tramo de (x0,y0) a (x1,y1):
val m = Matrix()
m.setScale(h / tex.height, h / tex.height)          // h = brilloInterior * u * 1.15
m.postTranslate(acumuladoPx - scrollPx, -h / 2)     // continuidad en u entre tramos + desplazamiento (texturaDesplazPxSeg)
m.postRotate(angulo(0/90/180/270), 0f, 0f)
m.postTranslate(x0, y0)
shader.setLocalMatrix(m); paint.shader = shader
canvas.drawRoundRect(rectDelTramo, h/2, h/2, paint)  // o drawLine con strokeWidth = h y STROKE_CAP_ROUND
```
Después se dibuja encima el `nucleo`. `acumuladoPx` es la suma de las longitudes de los tramos anteriores, para que el patrón no salte en las esquinas.

**Arcoíris:** se cambia el cálculo actual `hue = (animT*90) % 360` por **`hue = (44 + (animT*90) % 328) % 360`**. El ciclo es 44° → 360° → 12° y salta el naranja del retroceso.

### 3.4 Partículas (un sistema para todos)
Cada aspecto tiene `estela.particulas` con estos campos: `forma`, `colores[]`, `porSegundo`, `vidaSeg[min,max]`, `tamCeldas[min,max]`, `velCeldas[min,max]` (dirección aleatoria), `gravedadCeldas` (celdas/s²; si es negativa, la partícula sube), `origen` (`estela` = punto aleatorio del trail, `cabeza` = posición de Lumi, `zona` = interior capturado) y `giroGradosSeg`.
- La partícula muere al terminar su vida. Su alfa sigue `sin(π·t)` y su tamaño baja al final.
- Formas, todas dibujables con un `Path` simple:
  - `hoja` / `pétalo` / `pluma`: dos arcos;
  - `gota`;
  - `burbuja`: círculo con contorno y brillo;
  - `semilla`: palito con 7 radios;
  - `chispa` / `estrella`: estrella de 4 o 5 puntas con glow;
  - `brasa`: punto con glow;
  - `esquirla`: triángulo con borde `#1B1530`;
  - `escama`: semicírculo;
  - `farolillo`: rectángulo redondeado con tapas.
- Hay un límite de 60 partículas vivas por pantalla. Si se supera, se descartan las más viejas.

### 3.5 Captura
- **Procedural** (normales y raros): un glow con `captura.destello` que crece de 0,5u a 6u y se desvanece con (1−t)², más un anillo del color `glow` y `particulasExtra.cantidad` partículas lanzadas desde el punto de cierre. Dura 0,8 s.
- **Sprite** (épicos y legendarios): se reproduce `captura.png` encima del destello.
- En los dos casos, la zona recién capturada puede parpadear con el color `glow` a α 120 → 30 en 1,2 s. Así aparece en la vista previa.

### 3.6 Retroceso (no se toca la señal)
- **Todas** las skins usan la misma estela de retroceso `paintTrailRetract` = `#FF963C` con glow argb(70,255,150,60), y el texto «Replegando…» se mantiene.
- Para que el retroceso tenga personalidad sin perder legibilidad, la hoja de movimiento se reproduce a ×1,35 y salen chispas de rebobinado (`retroceso.particulasRebobinado`) en la paleta del aspecto, siempre hacia la cabeza.
- La validación automática garantiza que **ningún color de estela, brillo ni partícula** de ninguna skin cae en la franja H 12–40° con S ≥ 0,40 y V ≥ 0,50. Si se añaden aspectos, hay que ejecutar `python3 src/export_catalogo.py`, que imprime las violaciones.
- Una observación: el sprite actual `lumi_dibujando` del Clásico tiene una llama de propulsión naranja rosada. No es una estela, pero si se quiere máxima claridad se puede teñir con `llama_dibujando.png` (véase 3.1).

## 4. Tienda y economía (resumen; el detalle está en catalogo.md)
- **Ids existentes:** `clasico`, `aurora`, `luna`, `rosa`, `violeta` y `arcoiris` se conservan con su precio. A `arcoiris` solo le cambia el ciclo de tono. Sugerencia: ampliar el `enum LumiStyle` (o pasar a un catálogo cargado del JSON) sin renombrar ids, para que `owned_styles` y `active_style` sigan siendo válidos.
- **Normales:** se desbloquean con la etapa máxima superada (la mayor entre los dos modos). Se pueden comprobar al abrir la Tienda o al ganar, añadiéndolos a `owned_styles`.
- **Épicos:** cuestan monedas y además N anuncios recompensados. Hace falta un nuevo `Placement.SKIN_UNLOCK` en `Rewarded.kt` y un contador por aspecto (`skin_ads_<id>`) que avance con cada anuncio completado y no caduque. Cuenta para el límite diario de 10. Las monedas se cobran al final, cuando ya se han visto todos los anuncios. **Mientras no haya anuncios**, conviene mostrarlos como «Próximamente» con el candado y el progreso visibles. Si se quisiera permitir antes, una alternativa sería cobrar el doble de monedas, pero no la recomiendo porque desequilibra.
- **Legendarios:** el código de activación puede generarse como `LUMI-XXXX-XXXX` a partir de `HMAC-SHA256(secreto, idAspecto | idInstalación)` truncado en base32. También puede validarse en un servidor (lo más robusto), con un solo uso por código.

> ⚠️ **Política de Google Play.** Si el juego se distribuye por Google Play, vender contenido digital, como estas skins, cobrando por fuera (WhatsApp, transferencia, etc.) y activarlo con un código **incumple la política de Pagos de Play**, que obliga a usar Google Play Billing para bienes digitales. Las opciones compatibles son: (a) productos in-app de Play Billing, ya previstos en MONETIZACION.md para la 1.4; (b) códigos promocionales de Play Console. El canje de códigos por WhatsApp solo es razonable en el APK distribuido fuera de Play. Hay que decidirlo antes de lanzar.

## 5. Regenerar
```
cd aspectos/src
python3 gen_aspectos.py        # hojas, texturas y capturas (19 aspectos, ~10 s con 8 núcleos)
python3 gen_tienda.py          # miniaturas + presentacion.png
python3 export_catalogo.py     # catalogo.json + catalogo.md + validación de la franja naranja
python3 gen_preview.py         # vista_previa.mp4 + vista_previa.gif
python3 gen_direcciones.py     # vista_direcciones.mp4
```
Requisitos: Python 3, Pillow y numpy, más ffmpeg para la vista previa. Los sprites base se leen de `app/src/main/res/drawable-nodpi`, solo en lectura.


## 2.3 Iconos «aturdido» (pantalla Fin del juego)
- Hay uno por aspecto (19): `<id>/aturdido.png` y `para_assets/aturdido/<id>.webp`, de 384×384 RGBA con fondo transparente, en el mismo formato que `lumi_atrapada.webp` (drawable-nodpi). El de `clasico` es el actual `lumi_atrapada`.
- **Regla:** en `drawGameOver`, en lugar de `sprites.lumiTrapped` se dibuja el aturdido del aspecto equipado (`catalogo.json → aspectos[].aturdido`). Si falta, se usa `lumi_atrapada` como respaldo. Se mantienen el tamaño `gs`, el balanceo y el glow 70.
- Hoja de revisión: `hoja_aturdidos.png`.


## 2.4 Iconos «feliz» (pantalla de victoria de nivel)
- Hay uno por aspecto (19): `<id>/feliz.png` y `para_assets/feliz/<id>.webp`, de 384×384 RGBA con fondo transparente, en el mismo formato que `lumi_victoria.webp` (drawable-nodpi). El de `clasico` es una copia de `lumi_victoria`.
- **Regla:** donde hoy se dibuja `sprites.lumiVictory` (GameView.kt, línea ~1818 en `drawReveal`/STAGE_CLEAR y línea ~2030), se usa el feliz del aspecto equipado (`catalogo.json → aspectos[].feliz`). Si falta, se usa `lumi_victoria` como respaldo. Se mantienen el tamaño, el salto, el balanceo y el glow.
- Hoja de revisión: `hoja_felices.png`.

## 2.5 Épicos y legendarios: estilo v2 (no infantil)
- Los aturdidos y felices de los 4 épicos (estrella_fugaz, colibri, mariposa_vitral, medusa) y de los 3 legendarios (fenix_alba, dragon_luz, ciervo_estelar) pasan a ser ilustraciones de fantasía tipo emblema, con proporciones realistas, sin cara chibi ni mejillas.
  - **Feliz:** pose triunfal.
  - **Aturdido:** derrota digna.
- El aura de rareza es violeta #B26BFF en los épicos y dorada #FFC93C en los legendarios. Los normales y raros siguen en estilo chibi.
- Los mismos archivos y rutas que en §2.3/§2.4 se sobrescriben. Las versiones v1 están en `work/atur/v1/`. Comparativa: `hoja_epicos_legendarios_v2.png`.

## 2.6 v3 (feedback de George)
- **Aturdidos:** se restauró la v1 chibi de los épicos y legendarios. La excepción es `ciervo_estelar`, rehecho como ciervo cuadrúpedo mareado.
- **Felices** de los 7: actitud victoriosa y segura (sonrisa pícara, mirada de suficiencia, pose de campeón), con anatomía real y sin estilo chibi. Aura violeta en los épicos y dorada en los legendarios.
- Las versiones v2 están en `work/atur/v2/`. Hoja: `hoja_7_v3.png`.
