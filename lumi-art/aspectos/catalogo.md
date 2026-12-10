# Catálogo de aspectos de Lumi

Fuente de verdad: `catalogo.json` (generado desde `src/catalogo.py`). Este documento lo resume para revisión.

## Rarezas

| Rareza | Color | Color oscuro | Cómo se obtiene |
|---|---|---|---|
| Normal | `#A9B4CC` | `#5D6680` | Se desbloquea al superar etapas |
| Raro | `#4DA8FF` | `#1F4F99` | Se compra con monedas |
| Épico | `#B26BFF` | `#4F2A8C` | Monedas + ver anuncios (cuando existan) |
| Legendario | `#FFC93C` | `#8A5A00` | Paquete con dinero real, activación por código |

**Color reservado de retroceso:** `#FF963C`. Ninguna estela, brillo o partícula de aspecto usa tonos HSV entre 12° y 40° con S ≥ 0,40 y V ≥ 0,50 (validado automáticamente).

## Resumen

| # | id | Nombre | Rareza | Obtención | Estela (cuerpo / brillo / núcleo) | Partículas | Textura | Captura | Orientación |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `clasico` | Clásico | Normal | Gratis desde el inicio | `#FFD25A` / `#FFE94A` / `#FFFFEB` | — | — | procedural | rotar |
| 2 | `brote` | Brote | Normal | Supera la etapa 5 | `#7FE08A` / `#B6F28C` / `#F4FFE8` | hoja ×6/s | — | procedural | rotar |
| 3 | `rocio` | Rocío | Normal | Supera la etapa 12 | `#8FE3FF` / `#BDEFFF` / `#FFFFFF` | gota ×8/s | — | procedural | rotar |
| 4 | `farol` | Luciérnaga de farol | Normal | Supera la etapa 25 | `#FFF1A8` / `#FFF6C8` / `#FFFFFF` | chispa ×10/s | — | procedural | rotar |
| 5 | `burbuja` | Burbuja | Normal | Supera la etapa 40 | `#C9F2FF` / `#E6D9FF` / `#FFFFFF` | burbuja ×7/s | — | procedural | rotar |
| 6 | `diente_leon` | Diente de león | Normal | Supera la etapa 60 | `#EEF5E0` / `#FFFFFF` / `#FFFFFF` | semilla ×6/s | — | procedural | rotar |
| 7 | `aurora` | Aurora | Raro | 100 monedas | `#50EBBE` / `#5ADCFF` / `#E6FFFA` | chispa ×8/s | — | procedural | rotar |
| 8 | `luna` | Luna | Raro | 120 monedas | `#C8D7FF` / `#AABEFF` / `#FFFFFF` | estrella ×6/s | — | procedural | rotar |
| 9 | `rosa` | Rosa | Raro | 150 monedas | `#FF78C8` / `#FF96DC` / `#FFEBFA` | petalo ×7/s | — | procedural | rotar |
| 10 | `violeta` | Violeta | Raro | 150 monedas | `#B478FF` / `#C896FF` / `#F5EBFF` | chispa ×10/s | — | procedural | rotar |
| 11 | `brasa_azul` | Chispa de brasa azul | Raro | 200 monedas | `#4F8BFF` / `#7FB2FF` / `#E8F1FF` | brasa ×14/s | sí | procedural | rotar |
| 12 | `arcoiris` | Arcoíris | Raro | 250 monedas | arcoíris (salta 12–40°) | chispa ×10/s | — | procedural | rotar |
| 13 | `estrella_fugaz` | Estrella fugaz | Épico | 600 monedas + 5 anuncios | `#9FCBFF` / `#CFE6FF` / `#FFFFFF` | estrella ×16/s | sí | sprite | hojas4 |
| 14 | `colibri` | Colibrí de luz | Épico | 750 monedas + 6 anuncios | `#2EE6C5` / `#7FFFE6` / `#FFFFFF` | pluma ×9/s | sí | sprite | hojas4 |
| 15 | `mariposa_vitral` | Mariposa de vitral | Épico | 800 monedas + 6 anuncios | `#6F8CFF` / `#9FB8FF` / `#FFFFFF` | esquirla ×10/s | sí | sprite | hojas4 |
| 16 | `medusa` | Medusa de luz | Épico | 900 monedas + 8 anuncios | `#6EF2FF` / `#B9A6FF` / `#FFFFFF` | burbuja ×10/s | sí | sprite | hojas4 |
| 17 | `fenix_alba` | Fénix del amanecer | Legendario | Paquete Fénix (US$ 2,99) | `#FFB8DD` / `#FFE0F0` / `#FFFFFF` | pluma ×12/s | sí | sprite | hojas4 |
| 18 | `dragon_luz` | Dragón de luz | Legendario | Paquete Dragón (US$ 2,99) | `#FFD95A` / `#BFF3FF` / `#FFFFFF` | escama ×12/s | sí | sprite | hojas4 |
| 19 | `ciervo_estelar` | Ciervo de las estrellas | Legendario | Paquete Constelación (US$ 2,99) | `#6F95FF` / `#9FC2FF` / `#FFFFFF` | estrella ×10/s | sí | sprite | hojas4 |

## Fichas

### Clásico — `clasico` (Normal)

*La luz dorada de siempre.*

- **Obtención:** Gratis desde el inicio — *existente en Shop.kt, id y precio sin cambios*
- **Paleta:** `#FFD25A` `#FFE94A` `#FFFFEB` `#8BC34A`
- **Cuerpo:** luciernaga · vientre `#FFE94A` · glow `#FFE94A`
- **Estela:** cuerpo `#FFD25A`, brillo `#FFE94A` (α 70), núcleo `#FFFFEB`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** ninguna
- **Captura:** procedural: destello `#FFFFC8` + anillo
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Brote — `brote` (Normal)

*Un brote verde le crece en la cabeza: la primavera vuelve contigo.*

- **Obtención:** Supera la etapa 5
- **Paleta:** `#7FE08A` `#B6F28C` `#F4FFE8` `#3FA65A`
- **Cuerpo:** luciernaga · vientre `#A6EE7A` · accesorio `brote` · glow `#B6F28C`
- **Estela:** cuerpo `#7FE08A`, brillo `#B6F28C` (α 70), núcleo `#F4FFE8`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** hoja #5CC46B, #A6E86F; 6/s; vida 0.6–1.0 s; tamaño 0.35–0.55 celdas; velocidad 0.5–1.5 celdas/s; gravedad 0.8; origen estela
- **Captura:** procedural: destello `#E8FFD8` + anillo + 24 partículas «hoja»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Rocío — `rocio` (Normal)

*Lleva gotas de rocío de la primera mañana.*

- **Obtención:** Supera la etapa 12
- **Paleta:** `#8FE3FF` `#C8F3FF` `#FFFFFF` `#4BB8E0`
- **Cuerpo:** luciernaga · vientre `#9FE8FF` · accesorio `rocio` · glow `#BDEFFF`
- **Estela:** cuerpo `#8FE3FF`, brillo `#BDEFFF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** gota #E8FBFF, #9FE8FF; 8/s; vida 0.4–0.8 s; tamaño 0.2–0.35 celdas; velocidad 0.2–0.8 celdas/s; gravedad 2.5; origen estela
- **Captura:** procedural: destello `#E6FAFF` + anillo + 30 partículas «gota»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Luciérnaga de farol — `farol` (Normal)

*Su vientre es un farolillo de papel, como los de la tarde de los recuerdos.*

- **Obtención:** Supera la etapa 25
- **Paleta:** `#FFF1A8` `#FFF8D6` `#FFFFFF` `#7A5233`
- **Cuerpo:** luciernaga · vientre `#FFF3B8` · accesorio `farol` · glow `#FFF1B0`
- **Estela:** cuerpo `#FFF1A8`, brillo `#FFF6C8` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** chispa #FFFFFF, #FFF6C8; 10/s; vida 0.3–0.6 s; tamaño 0.15–0.25 celdas; velocidad 0.3–1.0 celdas/s; gravedad -0.5; origen estela
- **Captura:** procedural: destello `#FFFBE6` + anillo + 8 partículas «farolillo»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Burbuja — `burbuja` (Normal)

*Viaja dentro de una pompa de jabón irisada.*

- **Obtención:** Supera la etapa 40
- **Paleta:** `#C9F2FF` `#E6D9FF` `#FFB3F0` `#A8FFE0`
- **Cuerpo:** luciernaga · vientre `#E0D4FF` · accesorio `burbuja` · glow `#E6D9FF`
- **Estela:** cuerpo `#C9F2FF`, brillo `#E6D9FF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** burbuja #FFB3F0, #A8FFE0, #B3C8FF; 7/s; vida 0.6–1.2 s; tamaño 0.25–0.5 celdas; velocidad 0.2–0.6 celdas/s; gravedad -0.8; origen estela
- **Captura:** procedural: destello `#F3EEFF` + anillo + 22 partículas «burbuja»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Diente de león — `diente_leon` (Normal)

*Una corona de semillas que el viento lleva a todas partes.*

- **Obtención:** Supera la etapa 60
- **Paleta:** `#F2F7E8` `#FFFFFF` `#C9E3A6` `#7FA35C`
- **Cuerpo:** luciernaga · vientre `#F4F8EA` · accesorio `diente_leon` · glow `#FFFFFF`
- **Estela:** cuerpo `#EEF5E0`, brillo `#FFFFFF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** semilla #FFFFFF, #F2F7E8; 6/s; vida 0.8–1.4 s; tamaño 0.3–0.45 celdas; velocidad 0.4–1.2 celdas/s; gravedad -0.6; origen estela
- **Captura:** procedural: destello `#FFFFF2` + anillo + 26 partículas «semilla»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Aurora — `aurora` (Raro)

*Estela verde azulada, como luces del norte.*

- **Obtención:** 100 monedas — *existente en Shop.kt, id y precio sin cambios*
- **Paleta:** `#50EBBE` `#5ADCFF` `#E6FFFA` `#2E7DD1`
- **Cuerpo:** luciernaga · vientre `#7FF2D0` · accesorio `aurora` · glow `#5ADCFF`
- **Estela:** cuerpo `#50EBBE`, brillo `#5ADCFF` (α 70), núcleo `#E6FFFA`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** chispa #9FFFE6, #5ADCFF; 8/s; vida 0.5–0.9 s; tamaño 0.15–0.3 celdas; velocidad 0.3–0.8 celdas/s; gravedad -0.3; origen estela
- **Captura:** procedural: destello `#E0FFF7` + anillo + 10 partículas «cinta»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Luna — `luna` (Raro)

*Brillo plateado y frío, con una luna creciente a la espalda.*

- **Obtención:** 120 monedas — *existente en Shop.kt, id y precio sin cambios*
- **Paleta:** `#C8D7FF` `#AABEFF` `#FFFFFF` `#6F7FBF`
- **Cuerpo:** luciernaga · vientre `#DDE6FF` · accesorio `luna` · glow `#AABEFF`
- **Estela:** cuerpo `#C8D7FF`, brillo `#AABEFF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** estrella #FFFFFF, #C8D7FF; 6/s; vida 0.5–1.0 s; tamaño 0.2–0.35 celdas; velocidad 0.1–0.4 celdas/s; gravedad 0.0; origen estela
- **Captura:** procedural: destello `#EEF2FF` + anillo + 20 partículas «estrella»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Rosa — `rosa` (Raro)

*Estela rosa con pétalos que giran a su alrededor.*

- **Obtención:** 150 monedas — *existente en Shop.kt, id y precio sin cambios*
- **Paleta:** `#FF78C8` `#FF96DC` `#FFEBFA` `#C2407F`
- **Cuerpo:** luciernaga · vientre `#FF9AD6` · accesorio `rosa` · glow `#FF96DC`
- **Estela:** cuerpo `#FF78C8`, brillo `#FF96DC` (α 70), núcleo `#FFEBFA`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** petalo #FFB3E1, #FF78C8; 7/s; vida 0.6–1.0 s; tamaño 0.3–0.45 celdas; velocidad 0.3–1.0 celdas/s; gravedad 0.6; origen estela
- **Captura:** procedural: destello `#FFEFF8` + anillo + 26 partículas «petalo»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Violeta — `violeta` (Raro)

*Luz violeta intensa con un anillo de chispas.*

- **Obtención:** 150 monedas — *existente en Shop.kt, id y precio sin cambios*
- **Paleta:** `#B478FF` `#C896FF` `#F5EBFF` `#6A3FC2`
- **Cuerpo:** luciernaga · vientre `#C99BFF` · accesorio `violeta` · glow `#C896FF`
- **Estela:** cuerpo `#B478FF`, brillo `#C896FF` (α 70), núcleo `#F5EBFF`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** chispa #E2CCFF, #B478FF; 10/s; vida 0.4–0.7 s; tamaño 0.15–0.3 celdas; velocidad 0.5–1.2 celdas/s; gravedad 0.0; origen estela
- **Captura:** procedural: destello `#F3EAFF` + anillo + 2 partículas «anillo»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Chispa de brasa azul — `brasa_azul` (Raro)

*Una llama azul que no quema: el fuego frío de la noche de lluvia.*

- **Obtención:** 200 monedas
- **Paleta:** `#4F8BFF` `#7FB2FF` `#E8F1FF` `#2340B8`
- **Cuerpo:** luciernaga · vientre `#6FA3FF` · accesorio `brasa_azul` · glow `#7FB2FF`
- **Estela:** cuerpo `#4F8BFF`, brillo `#7FB2FF` (α 70), núcleo `#E8F1FF`; anchos en celdas 1.3/0.85/0.48/0.16; textura `estela_textura.png` desplazándose 60 px/s
- **Partículas de estela:** brasa #9CC4FF, #4F8BFF, #FFFFFF; 14/s; vida 0.4–0.8 s; tamaño 0.12–0.25 celdas; velocidad 0.5–1.5 celdas/s; gravedad -2.5; origen estela
- **Captura:** procedural: destello `#E3EEFF` + anillo + 40 partículas «brasa»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Arcoíris — `arcoiris` (Raro)

*La estela cambia de color mientras dibujas (sin pasar por el naranja del retroceso).*

- **Obtención:** 250 monedas — *existente en Shop.kt, id y precio sin cambios*
- **Paleta:** `#FF5A7A` `#FFE94A` `#5AE68C` `#4FC3FF` `#B478FF`
- **Cuerpo:** luciernaga · vientre arcoiris · accesorio `arcoiris` · glow `#FFFFFF`
- **Estela:** arcoíris: `h = (44 + (animT*90) % 328) % 360  // recorre 44°→360°→12° y salta la franja naranja (12–40°) con margen`; anchos en celdas 1.3/0.85/0.48/0.16
- **Partículas de estela:** chispa arcoiris; 10/s; vida 0.4–0.8 s; tamaño 0.15–0.3 celdas; velocidad 0.4–1.0 celdas/s; gravedad 0.0; origen estela
- **Captura:** procedural: destello `#FFFFFF` + anillo + 36 partículas «chispa»
- **Orientación:** `rotar` (ángulo base 0° = mirando a la derecha), inclinación máx. 30°
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)

### Estrella fugaz — `estrella_fugaz` (Épico)

*Lumi se vuelve una estrella con cola de cometa. Pide un deseo al cerrar.*

- **Obtención:** 600 monedas + 5 anuncios
- **Paleta:** `#FFFFFF` `#CFE6FF` `#7FB8FF` `#FFF6B0` `#3F6FD8`
- **Cuerpo:** estrella · glow `#CFE6FF`
- **Estela:** cuerpo `#9FCBFF`, brillo `#CFE6FF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.5/0.95/0.5/0.18; textura `estela_textura.png` desplazándose 120 px/s
- **Partículas de estela:** estrella #FFFFFF, #FFF6B0, #CFE6FF; 16/s; vida 0.4–0.9 s; tamaño 0.2–0.4 celdas; velocidad 0.2–0.8 celdas/s; gravedad 0.0; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 10 celdas de lado; destello `#EEF6FF`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

### Colibrí de luz — `colibri` (Épico)

*Un colibrí que liba la luz de los recuerdos y deja una cinta de dos colores.*

- **Obtención:** 750 monedas + 6 anuncios
- **Paleta:** `#2EE6C5` `#3FD17A` `#FF4FA3` `#B8FFF0` `#FFFFFF`
- **Cuerpo:** colibri · glow `#7FFFE6`
- **Estela:** cuerpo `#2EE6C5`, brillo `#7FFFE6` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16; textura `estela_textura.png` desplazándose 90 px/s
- **Partículas de estela:** pluma #2EE6C5, #FF4FA3, #B8FFF0; 9/s; vida 0.6–1.0 s; tamaño 0.3–0.5 celdas; velocidad 0.3–1.0 celdas/s; gravedad 0.5; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 10 celdas de lado; destello `#E6FFF8`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

### Mariposa de vitral — `mariposa_vitral` (Épico)

*Alas de vidrio de colores como el vitral sumergido; deja esquirlas de luz.*

- **Obtención:** 800 monedas + 6 anuncios
- **Paleta:** `#3D7BFF` `#8E5BFF` `#2ED3C6` `#FFE94A` `#1B1530`
- **Cuerpo:** mariposa · glow `#9FB8FF`
- **Estela:** cuerpo `#6F8CFF`, brillo `#9FB8FF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16; textura `estela_textura.png` desplazándose 70 px/s
- **Partículas de estela:** esquirla #3D7BFF, #8E5BFF, #2ED3C6, #FFE94A; 10/s; vida 0.5–1.0 s; tamaño 0.25–0.4 celdas; velocidad 0.3–1.0 celdas/s; gravedad 1.0; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 11 celdas de lado; destello `#EEF0FF`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

### Medusa de luz — `medusa` (Épico)

*Flota como en el fondo del mar de la noche de lluvia, con tentáculos bioluminiscentes.*

- **Obtención:** 900 monedas + 8 anuncios
- **Paleta:** `#6EF2FF` `#FF8AD8` `#B9A6FF` `#FFFFFF` `#2A2F7A`
- **Cuerpo:** medusa · glow `#8AF4FF`
- **Estela:** cuerpo `#6EF2FF`, brillo `#B9A6FF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.3/0.85/0.48/0.16; textura `estela_textura.png` desplazándose 50 px/s
- **Partículas de estela:** burbuja #6EF2FF, #FF8AD8, #FFFFFF; 10/s; vida 0.6–1.2 s; tamaño 0.2–0.45 celdas; velocidad 0.2–0.6 celdas/s; gravedad -1.2; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 12 celdas de lado; destello `#E8FDFF`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

### Fénix del amanecer — `fenix_alba` (Legendario)

*Renace de la última luz y vuela con alas de alba: crema, limón y rosa.*

- **Obtención:** Paquete Fénix (US$ 2,99)
- **Paleta:** `#FFFFFF` `#FFF3B0` `#FFE94A` `#FF8FC7` `#C9A2FF`
- **Cuerpo:** fenix · glow `#FFE0F0`
- **Estela:** cuerpo `#FFB8DD`, brillo `#FFE0F0` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.6/1.0/0.52/0.18; textura `estela_textura.png` desplazándose 80 px/s
- **Partículas de estela:** pluma #FFF3B0, #FF8FC7, #C9A2FF, #FFFFFF; 12/s; vida 0.7–1.3 s; tamaño 0.35–0.6 celdas; velocidad 0.3–1.0 celdas/s; gravedad 0.6; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 13 celdas de lado; destello `#FFF4FA`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

### Dragón de luz — `dragon_luz` (Legendario)

*El dragón del nivel 28: serpiente oriental de luz con melena y bigotes luminosos, escamas de oro y cian, cola en llama de luz y un sol en la frente.*

- **Obtención:** Paquete Dragón (US$ 2,99)
- **Paleta:** `#FFD95A` `#FFF6C8` `#7FE7FF` `#3FA9FF` `#FFFFFF`
- **Cuerpo:** dragon · glow `#FFF0A0`
- **Estela:** cuerpo `#FFD95A`, brillo `#BFF3FF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.7/1.05/0.56/0.2; textura `estela_textura.png` desplazándose 100 px/s
- **Partículas de estela:** escama #FFD95A, #7FE7FF, #FFF6C8; 12/s; vida 0.6–1.1 s; tamaño 0.3–0.5 celdas; velocidad 0.2–0.8 celdas/s; gravedad 0.2; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 14 celdas de lado; destello `#FFFBE0`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

### Ciervo de las estrellas — `ciervo_estelar` (Legendario)

*Una constelación que despierta: el guardián del cielo de los recuerdos.*

- **Obtención:** Paquete Constelación (US$ 2,99)
- **Paleta:** `#0F1E5A` `#3B6BFF` `#9FC2FF` `#FFFFFF` `#FFE94A`
- **Cuerpo:** ciervo · glow `#9FC2FF`
- **Estela:** cuerpo `#6F95FF`, brillo `#9FC2FF` (α 70), núcleo `#FFFFFF`; anchos en celdas 1.6/1.0/0.45/0.16; textura `estela_textura.png` desplazándose 40 px/s
- **Partículas de estela:** estrella #FFFFFF, #9FC2FF, #FFE94A; 10/s; vida 0.8–1.5 s; tamaño 0.2–0.4 celdas; velocidad 0.05–0.2 celdas/s; gravedad 0.0; origen estela
- **Captura:** sprite `captura.png` (12 fotogramas, 24 fps, una vez) a 14 celdas de lado; destello `#EEF3FF`
- **Orientación:** `hojas4` (ángulo base 0° = mirando a la derecha) · hojas movimiento / movimiento_arriba / movimiento_abajo
- **Retroceso:** estela `#FF963C` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.
- **Implementación:** sprites (cuerpo y captura) + estela texturizada

## Orientación al moverse

| Tipo de cuerpo | Aspectos | `orientacion` | Cómo |
|---|---|---|---|
| luciérnaga | los 12 normales y raros | `rotar` (base 0°, máx. 30°) | movimiento.png volteado para la izquierda + inclinación ±30° en vertical |
| criaturas | estrella_fugaz, colibri, mariposa_vitral, medusa, fenix_alba, dragon_luz, ciervo_estelar | `hojas4` (base 0°) | movimiento / movimiento_arriba / movimiento_abajo; izquierda = voltear |

Poses verticales: estrella con la estela hacia abajo/arriba; colibrí empinado (−50°) o en picado (+40°); mariposa aleteando fuerte al subir y planeando al bajar; medusa contrayéndose al subir y con tentáculos abiertos al bajar; fénix con aletazos amplios al subir y planeando con alas alzadas al bajar; dragón ondulando en vertical; ciervo encabritado/saltando al subir y aterrizando al bajar.

## Paquetes (legendarios)

| id | Nombre | Incluye | Precio |
|---|---|---|---|
| `paquete_fenix` | Paquete Fénix | fenix_alba | US$ 2,99 |
| `paquete_dragon` | Paquete Dragón | dragon_luz | US$ 2,99 |
| `paquete_constelacion` | Paquete Constelación | ciervo_estelar | US$ 2,99 |
| `paquete_leyenda` | Trilogía de leyenda | fenix_alba, dragon_luz, ciervo_estelar | US$ 6,99 |

## Economía

- Monedas por etapa: 20–35 (estrellas×10 + (combo−1)×5).
- Raros 100–250 monedas ≈ 4–9 etapas. Se conservan los ids y precios de los 5 estilos de pago de Shop.kt; `brasa_azul` (200) rellena el hueco entre 150 y 250.
- Épicos 600–900 monedas ≈ 22–33 etapas + 5–8 anuncios recompensados (límite actual 10/día → se reparten en varios días).
- Normales: etapa máxima superada (la mayor de los dos modos): 1, 5, 12, 25, 40, 60.
- Comprar todos los aspectos con monedas: 4020 monedas ≈ 146 etapas a 27,5 de media.
- Legendarios: solo cosméticos (no dan ventaja). Ver LEEME.md sobre la política de pagos de Google Play.
