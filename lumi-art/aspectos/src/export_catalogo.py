import sys, os, json, copy, colorsys
sys.path.insert(0, os.path.dirname(__file__))
from catalogo import SKINS, RAREZAS, PAQUETES, RETRACT, ORANGE_BAND
from PIL import Image
OUT = '/workspace/lumi-art/aspectos'
PREV = {}
if os.path.exists(f'{OUT}/catalogo.json'):
    _old = json.load(open(f'{OUT}/catalogo.json'))
    PREV = {a['id']: a for a in _old.get('aspectos', [])}
    PREV_TOP = {k: v for k, v in _old.items() if k != 'aspectos'}
else:
    PREV_TOP = {}
FICHEROS = dict(idle=dict(archivo='idle.png', frames=8, fps=10), movimiento=dict(archivo='movimiento.png', frames=8, fps=12),
                movimiento_arriba=dict(archivo='movimiento_arriba.png', frames=8, fps=12, soloSi='orientacion == hojas4'),
                movimiento_abajo=dict(archivo='movimiento_abajo.png', frames=8, fps=12, soloSi='orientacion == hojas4'),
                lobby=dict(archivo='lobby.png', frames=12, fps=10, version2x='lobby@2x.png'))

def obtencion(s):
    r = s['rareza']
    if r == 'normal': return dict(tipo='etapa', etapa=s['etapa'], texto='Gratis desde el inicio' if s['etapa'] == 1 else f"Supera la etapa {s['etapa']}")
    if r == 'raro': return dict(tipo='monedas', monedas=s['precio'], texto=f"{s['precio']} monedas")
    if r == 'epico': return dict(tipo='monedas+anuncios', monedas=s['precio'], anuncios=s['anuncios'], texto=f"{s['precio']} monedas + {s['anuncios']} anuncios",
                                 mientrasNoHayaAnuncios='Mostrar como «Próximamente» (bloqueado); ver LEEME.md')
    return dict(tipo='paquete', paquete=s['paquete'], precioReal=s['precioReal'], texto=f"{s['paquete']} ({s['precioReal']})")

def implementacion(s):
    sprite = s['rareza'] in ('epico', 'legendario')
    if not sprite:
        return dict(cuerpo='sprites existentes lumi_normal / lumi_dibujando con vientre teñido (máscara en comun/)', vientre='procedural (tinte sobre máscara)',
                    accesorio='procedural (Canvas)' if s.get('accesorio') else None, glow='procedural (RadialGradient)', estela='procedural (4 trazos)' + (' + textura BitmapShader' if s['estela'].get('textura') else ''),
                    particulas='procedural', captura='procedural (destello + anillo + particulasExtra)', hojasDeReferencia='idle/movimiento/lobby.png (alternativa si se prefiere todo en sprites)')
    return dict(cuerpo='sprite (idle/movimiento/lobby)', glow='procedural (RadialGradient)', estela='procedural (brillos) + textura BitmapShader (cuerpo)', particulas='procedural (formas simples) ',
                captura='sprite captura.png (12 fotogramas, 24 fps, una vez)')

def retroceso(s):
    cols = [c for c in s['paleta'] if c.startswith('#')][:3]
    return dict(colorEstela=RETRACT, brillo='argb(70,255,150,60)', nucleo='#FFEBD2', nota='Igual para todos los aspectos: la estela pasa al naranja reservado.',
                hojaPersonaje='movimiento.png', fpsMultiplicador=1.35, particulasRebobinado=dict(forma='chispa', colores=cols, porSegundo=8, vidaSeg=[0.25, 0.45], tamCeldas=[0.15, 0.25], origen='cabeza', direccion='hacia la cabeza'))

ORIENT = dict(
    luciernaga=dict(orientacion='rotar', anguloBaseGrados=0, inclinacionMaxGrados=30,
                    nota='Usa movimiento.png. Arriba: rotar −30°; abajo: +30° (signo invertido si mira a la izquierda, tras voltear). No hay hojas verticales: el cuerpo es redondo y los accesorios son procedurales.'),
    hojas4=dict(orientacion='hojas4', anguloBaseGrados=0,
                nota='movimiento.png (derecha; izquierda = voltear), movimiento_arriba.png y movimiento_abajo.png. Las verticales están dibujadas mirando un poco a la derecha y se voltean si la última dirección horizontal fue la izquierda.'))
def orient(s):
    return dict(ORIENT['luciernaga' if s['cuerpo'] == 'luciernaga' else 'hojas4'])

def tam_frame(s):
    # 128 px de fotograma; el cuerpo ocupa ~80 px = 2 celdas (LUMI_CELLS) en luciérnagas; criaturas a escala 0.84
    return dict(framePx=128, celdasPorFrame=3.2, anclaPx=[64, 64])

out = dict(version=1, generado='2026-10-17', coherenciaMonedas='20–35 monedas por etapa (estrellas×10 + (combo−1)×5)',
           rarezas=RAREZAS, colorRetrocesoReservado=RETRACT, franjaNaranjaReservada=dict(tonoGrados=list(ORANGE_BAND), saturacionMin=0.40, brilloMin=0.50),
           formatoHojas=FICHEROS, paquetes=PAQUETES, aspectos=[])
for s in SKINS:
    d = copy.deepcopy(s)
    d['obtencion'] = obtencion(s); d['implementacion'] = implementacion(s); d['retroceso'] = retroceso(s); d['sprite'] = tam_frame(s)
    d['archivos'] = dict(carpeta=f"{s['id']}/", miniatura=f"miniaturas/{s['id']}.png", idle='idle.png', movimiento='movimiento.png', lobby='lobby.png', lobby2x='lobby@2x.png')
    d['orientacion'] = orient(s)
    if s['cuerpo'] != 'luciernaga':
        d['archivos']['movimientoArriba'] = 'movimiento_arriba.png'; d['archivos']['movimientoAbajo'] = 'movimiento_abajo.png'
    # conservar lo que el dev añadió al JSON (estadoTienda, textoTienda, …)
    for kk, vv in PREV.get(s['id'], {}).items():
        if kk not in d: d[kk] = vv
    if s['estela'].get('textura'): d['archivos']['estelaTextura'] = 'estela_textura.png'
    if s['captura']['tipo'] == 'sprite': d['archivos']['captura'] = 'captura.png'
    out['aspectos'].append(d)
for kk, vv in PREV_TOP.items():
    if kk not in out: out[kk] = vv
out['version'] = 2; out['generado'] = '2026-10-19'
out['reglaDireccion'] = 'Ver LEEME.md §2.1 (histéresis de 1 celda / 90 ms, fundido de 80 ms, misma fase de animación, diagonales por eje dominante).'
json.dump(out, open(f'{OUT}/catalogo.json', 'w'), ensure_ascii=False, indent=2)

# ---------------- markdown
def sw(c): return f"`{c}`"
L = ['# Catálogo de aspectos de Lumi', '', 'Fuente de verdad: `catalogo.json` (generado desde `src/catalogo.py`). Este documento lo resume para revisión.', '',
     '## Rarezas', '', '| Rareza | Color | Color oscuro | Cómo se obtiene |', '|---|---|---|---|']
for k, r in RAREZAS.items(): L.append(f"| {r['nombre']} | {sw(r['color'])} | {sw(r['color2'])} | {r['obtener']} |")
L += ['', f"**Color reservado de retroceso:** `{RETRACT}`. Ninguna estela, brillo o partícula de aspecto usa tonos HSV entre {ORANGE_BAND[0]}° y {ORANGE_BAND[1]}° con S ≥ 0,40 y V ≥ 0,50 (validado automáticamente).", '',
      '## Resumen', '', '| # | id | Nombre | Rareza | Obtención | Estela (cuerpo / brillo / núcleo) | Partículas | Textura | Captura | Orientación |', '|---|---|---|---|---|---|---|---|---|---|']
for i, s in enumerate(SKINS, 1):
    e = s['estela']; p = e['particulas']
    est = 'arcoíris (salta 12–40°)' if e.get('arcoiris') else f"{sw(e['cuerpo'])} / {sw(e['brillo'])} / {sw(e['nucleo'])}"
    L.append(f"| {i} | `{s['id']}` | {s['nombre']} | {RAREZAS[s['rareza']]['nombre']} | {obtencion(s)['texto']} | {est} | {(p['forma'] + ' ×' + str(p['porSegundo']) + '/s') if p else '—'} | {'sí' if e.get('textura') else '—'} | {s['captura']['tipo']} | {orient(s)['orientacion']} |")
L += ['', '## Fichas', '']
for s in SKINS:
    e = s['estela']; p = e['particulas']; c = s['captura']; W = e['anchosCeldas']
    L += [f"### {s['nombre']} — `{s['id']}` ({RAREZAS[s['rareza']]['nombre']})", '', f"*{s['desc']}*", '',
          f"- **Obtención:** {obtencion(s)['texto']}" + (' — *existente en Shop.kt, id y precio sin cambios*' if s.get('existente') else ''),
          f"- **Paleta:** {' '.join(sw(x) for x in s['paleta'])}",
          f"- **Cuerpo:** {s['cuerpo']}" + (f" · vientre {sw(s['vientre']) if s.get('vientre', '').startswith('#') else s.get('vientre')}" if s.get('vientre') else '') + (f" · accesorio `{s['accesorio']}`" if s.get('accesorio') else '') + f" · glow {sw(s['glow']) if s['glow'].startswith('#') else s['glow']}",
          f"- **Estela:** " + ('arcoíris: `' + e['arcoiris']['formula'] + '`' if e.get('arcoiris') else f"cuerpo {sw(e['cuerpo'])}, brillo {sw(e['brillo'])} (α {e['alfaBrillo']}), núcleo {sw(e['nucleo'])}") +
          f"; anchos en celdas {W['brilloExterior']}/{W['brilloInterior']}/{W['cuerpo']}/{W['nucleo']}" + (f"; textura `estela_textura.png` desplazándose {e['texturaDesplazPxSeg']} px/s" if e.get('textura') else ''),
          f"- **Partículas de estela:** " + (f"{p['forma']} {', '.join(p['colores'])}; {p['porSegundo']}/s; vida {p['vidaSeg'][0]}–{p['vidaSeg'][1]} s; tamaño {p['tamCeldas'][0]}–{p['tamCeldas'][1]} celdas; velocidad {p['velCeldas'][0]}–{p['velCeldas'][1]} celdas/s; gravedad {p['gravedadCeldas']}; origen {p['origen']}" if p else 'ninguna'),
          f"- **Captura:** " + (f"sprite `captura.png` ({c['frames']} fotogramas, {c['fps']} fps, una vez) a {c['tamCeldas']} celdas de lado; destello {sw(c['destello'])}" if c['tipo'] == 'sprite'
                                else f"procedural: destello {sw(c['destello'])} + anillo" + (f" + {c['particulasExtra']['cantidad']} partículas «{c['particulasExtra']['forma']}»" if c.get('particulasExtra') else '')),
          f"- **Orientación:** `{orient(s)['orientacion']}` (ángulo base 0° = mirando a la derecha)" + (f", inclinación máx. {orient(s)['inclinacionMaxGrados']}°" if s['cuerpo'] == 'luciernaga' else ' · hojas movimiento / movimiento_arriba / movimiento_abajo'),
          f"- **Retroceso:** estela `{RETRACT}` (común) + hoja de movimiento a ×1,35 + chispas de rebobinado en la paleta del aspecto.",
          f"- **Implementación:** " + ('procedural sobre los sprites existentes (vientre teñido + accesorio en Canvas)' if s['rareza'] in ('normal', 'raro') else 'sprites (cuerpo y captura) + estela texturizada'), '']
L += ['## Orientación al moverse', '',
      '| Tipo de cuerpo | Aspectos | `orientacion` | Cómo |', '|---|---|---|---|',
      '| luciérnaga | los 12 normales y raros | `rotar` (base 0°, máx. 30°) | movimiento.png volteado para la izquierda + inclinación ±30° en vertical |',
      '| criaturas | estrella_fugaz, colibri, mariposa_vitral, medusa, fenix_alba, dragon_luz, ciervo_estelar | `hojas4` (base 0°) | movimiento / movimiento_arriba / movimiento_abajo; izquierda = voltear |', '',
      'Poses verticales: estrella con la estela hacia abajo/arriba; colibrí empinado (−50°) o en picado (+40°); mariposa aleteando fuerte al subir y planeando al bajar; medusa contrayéndose al subir y con tentáculos abiertos al bajar; fénix con aletazos amplios al subir y planeando con alas alzadas al bajar; dragón ondulando en vertical; ciervo encabritado/saltando al subir y aterrizando al bajar.', '',
      '## Paquetes (legendarios)', '', '| id | Nombre | Incluye | Precio |', '|---|---|---|---|']
for p in PAQUETES: L.append(f"| `{p['id']}` | {p['nombre']} | {', '.join(p['incluye'])} | {p['precioReal']} |")
L += ['', '## Economía', '',
      '- Monedas por etapa: 20–35 (estrellas×10 + (combo−1)×5).',
      '- Raros 100–250 monedas ≈ 4–9 etapas. Se conservan los ids y precios de los 5 estilos de pago de Shop.kt; `brasa_azul` (200) rellena el hueco entre 150 y 250.',
      '- Épicos 600–900 monedas ≈ 22–33 etapas + 5–8 anuncios recompensados (límite actual 10/día → se reparten en varios días).',
      '- Normales: etapa máxima superada (la mayor de los dos modos): 1, 5, 12, 25, 40, 60.',
      '- Comprar todos los aspectos con monedas: ' + str(sum(s.get('precio', 0) or 0 for s in SKINS)) + ' monedas ≈ ' + f"{sum(s.get('precio', 0) or 0 for s in SKINS) / 27.5:.0f}" + ' etapas a 27,5 de media.',
      '- Legendarios: solo cosméticos (no dan ventaja). Ver LEEME.md sobre la política de pagos de Google Play.', '']
open(f'{OUT}/catalogo.md', 'w').write('\n'.join(L))
# validación franja naranja
bad = []
def chk(c, where):
    if not isinstance(c, str) or not c.startswith('#'): return
    r, g, b = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; h, s_, v = colorsys.rgb_to_hsv(r, g, b)
    if ORANGE_BAND[0] <= h * 360 <= ORANGE_BAND[1] and s_ >= 0.4 and v >= 0.5: bad.append((where, c))
for s in SKINS:
    e = s['estela']
    for c in (e['cuerpo'], e['brillo'], e['nucleo'], s['glow']): chk(c, s['id'])
    for P in (e['particulas'], s['captura'].get('particulasExtra')):
        if P: [chk(c, s['id']) for c in P['colores']]
print('json ok', len(SKINS), 'violaciones', bad)
