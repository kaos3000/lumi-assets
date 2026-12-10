# Lumi — Biblia de arte

> *Lumi es una chispa de luz que recupera los recuerdos que las sombras borraron del mundo. Cada nivel destapa una imagen: un recuerdo que vuelve.*

Documento de dirección de arte. Lote 1 (niveles 01–05) pendiente de aprobación de George antes de pintar los 25 restantes.

## 0. Lo que dice el código (y cómo nos alineamos)

| Dato | Valor en el proyecto | Decisión de arte |
|---|---|---|
| Tablero | `GameView.COLS = 48`, `ROWS = 64` → **3:4 vertical** | Todos los fondos se pintan y entregan en **3:4 vertical**. |
| Resolución de juego | `ART_W = 768`, `ART_H = 1024` (16 px por celda); `ImageStore.loadLevelBitmap` decodifica y hace **center-crop** a 768×1024 | Entregamos **1536×2048** (2× el arte del tablero): proporción exacta → **cero recorte** y margen de nitidez para galería/visor. 1440×2560 (9:16) se recortaría a 1440×1920 y perdería el 25 % de la altura, así que se descarta. |
| Encaje en pantalla | El campo se ajusta a 3:4 dentro del área libre (letterbox), no se estira | Nada importante pegado a los bordes; margen de seguridad del 6 %. |
| Bordes | El borde del tablero es la zona inicial ya reclamada | Los bordes llevan detalle bonito pero secundario; la sorpresa está en el centro. |
| Niveles | `levels.json` (asset + remoto) lista 979 URLs externas; `Story.memoryTitle()` solo da «Recuerdo N»; no hay títulos por nivel | Esta biblia propone títulos para 30 recuerdos (el código no los define). |
| Textos de recuerdo | `Story.flavor(stage0)`: frases especiales en los niveles 1, 2, 3 y 9 y un ciclo de 16 frases | **Cada recuerdo ilustra exactamente la frase que el juego muestra en ese nivel** (verificado con la misma fórmula). Ej.: nivel 3 = menhires («Hay piedras que ni las sombras mueven»), nivel 9 = estática. |
| Color de Lumi | Estela `#FFE94A` (GameView), cian UI `#6ECDE6` | La chispa pintada usa el mismo **#FFE94A**: la chispa del fondo *es* Lumi. |

## 1. El arco: de lo luminoso a lo legendario

| Cap. | Niveles | Título | Hora / clima | Emoción |
|---|---|---|---|---|
| 1 | 01–05 | **El Amanecer de los Recuerdos** | Amanecer, niebla que se retira | Asombro, ternura |
| 2 | 06–10 | **La Tarde de los Farolillos** | Tarde dorada | Vida en común; primeras amenazas |
| 3 | 11–15 | **El Crepúsculo de los Puentes** | Crepúsculo rosa-violeta | Melancolía, inmensidad |
| 4 | 16–20 | **La Noche de Lluvia** | Noche de lluvia | Nostalgia íntima, fragilidad |
| 5 | 21–25 | **El Reino de las Sombras** | Reino de ceniza y brasas | Peligro, resistencia |
| 6 | 26–30 | **La Leyenda de Lumi** | Noche abismal partida por el alba | Épica, victoria, renacimiento |

La luz del mundo baja capítulo a capítulo (valor medio de la imagen cada vez más oscuro) mientras la chispa de Lumi se mantiene igual de cálida: cuanto más oscuro el mundo, más protagonista es ella. El capítulo 6 invierte la curva: nace en la oscuridad máxima y termina en el amanecer total del nivel 30, que recoge en constelaciones los recuerdos anteriores.

## 2. Estilo pictórico

- **Pintura digital original** con aspecto de óleo/gouache: pincelada visible, bordes pintados, textura de lienzo suave. Sensación de ilustración de cuento épico y arte conceptual de fantasía. Nunca imitar a un artista concreto ni una obra existente.
- **Nada fotográfico**: sin fotorrealismo, sin bokeh de lente, sin aspecto de render 3D.
- **Sin personas**: los recuerdos se cuentan con lugares y objetos (un molino, un carrusel, un faro). Cero rostros o figuras reconocibles. Animales y criaturas de sombra sí.
- **Sin texto**: ni letras, números, runas legibles, letreros, firmas ni marcas de agua. Letreros, esferas de reloj, páginas y barcos van en blanco.
- **Luz volumétrica** y una fuente principal clara por escena; contraste cálido (chispa) / frío (sombras).
- **Las sombras** se pintan como niebla, humo o tinta violácea que se retira hacia los bordes: el mismo gesto que hace el jugador al reclamar territorio.

## 3. Reglas de composición vertical (tablero 48×64)

1. **Formato 3:4 vertical** siempre; entrega 1536×2048.
2. **Detalle repartido por todo el lienzo**: el jugador destapa por zonas y cada trozo debe recompensar. Nada de cielos lisos o mares vacíos de más de ~25 % del área.
3. **Margen de seguridad del 6 %** por lado (≈3 celdas): nada esencial ahí.
4. **Lectura de abajo arriba**: primer plano rico abajo, motivo principal en el tercio central, horizonte/cielo arriba. Caminos, ríos y escaleras que llevan la vista hacia arriba.
5. **Motivo principal** centrado o en el tercio central, nunca cortado por el borde.
6. **Legible a escala de celda** (16 px): masas grandes claras + detalle fino encima.
7. **Blancos en crema** (#FFF4D6 / #FFF8E7), nunca grandes zonas de blanco puro que compitan con la UI.

## 4. La chispa de Lumi en cada imagen

- **Una sola chispa por imagen**, siempre presente: punto de luz cálida **#FFE94A** con núcleo casi blanco (#FFF8E7) y halo suave (#FFD23C). Núcleo ≈1,5–2,5 % del ancho; halo ≈6–8 %. Ilumina de forma creíble su entorno.
- **Integrada en la escena**, no pegada encima: la luz de un faro, una gota de fuente, un farol, la cima de una piedra. Cada nivel indica su sitio.
- **Dentro del 70 % central**, preferentemente en el tercio medio: es la recompensa al destapar el centro.
- **Consistencia** de temperatura, tamaño relativo y halo en los 30 niveles. En los capítulos 4–6 es la única luz cálida del cuadro.
- Puede dejar **una estela tenue** (niveles 02, 27, 29), eco de la estela que traza el jugador.

## 5. Paletas por capítulo

### Capítulo 1 — El Amanecer de los Recuerdos

| Nombre | Hex |
|---|---|
| Oro amanecer | `#F6C453` |
| Melocotón | `#F4A27A` |
| Verde prado | `#8DBF6A` |
| Cielo claro | `#BFE3F2` |
| Crema | `#FFF4D6` |
| Sombra que huye | `#6B6FA8` |

### Capítulo 2 — La Tarde de los Farolillos

| Nombre | Hex |
|---|---|
| Ámbar | `#E8A33D` |
| Terracota | `#C8643B` |
| Teja | `#A84A2E` |
| Turquesa tarde | `#3FA7A0` |
| Arena | `#F2DDB0` |
| Sombra | `#4B3F6B` |

### Capítulo 3 — El Crepúsculo de los Puentes

| Nombre | Hex |
|---|---|
| Rosa crepúsculo | `#E58FA6` |
| Malva | `#9B6BB0` |
| Violeta | `#5B3F8C` |
| Naranja último sol | `#F08A4B` |
| Lavanda | `#D9C6EE` |
| Sombra | `#2E2350` |

### Capítulo 4 — La Noche de Lluvia

| Nombre | Hex |
|---|---|
| Azul noche | `#1F3A68` |
| Índigo | `#2A2F5E` |
| Azul lluvia | `#5C86B8` |
| Cian farola | `#6ECDE6` |
| Plata | `#C9D6E3` |
| Sombra | `#0F1630` |

### Capítulo 5 — El Reino de las Sombras

| Nombre | Hex |
|---|---|
| Carbón | `#1A1416` |
| Ceniza | `#4A4247` |
| Carmesí | `#9E1F2E` |
| Brasa | `#E2572B` |
| Óxido | `#7A3B22` |
| Hueso | `#D8CFC2` |

### Capítulo 6 — La Leyenda de Lumi

| Nombre | Hex |
|---|---|
| Noche abismal | `#0B0A1F` |
| Púrpura real | `#3B1E6E` |
| Oro legendario | `#FFC94A` |
| Lumi | `#FFE94A` |
| Blanco alba | `#FFF8E7` |
| Cian estelar | `#7FD8F0` |

Constante en todos: chispa de Lumi `#FFE94A` (núcleo `#FFF8E7`, halo `#FFD23C`).

## 6. Plantilla de prompt

Cada prompt de abajo ya incluye literalmente: **BASE + ESCENA (con sitio de la chispa y paleta) + CIERRE**.

- **BASE**: `Pintura digital original de fantasía épica en formato vertical retrato 3:4, estilo ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, atmósfera de leyenda.`
- **CIERRE**: `Detalle rico y repartido por todo el lienzo, sin zonas vacías grandes; elementos clave dentro del 80 % central. Una única chispa diminuta de luz cálida amarilla dorada (#FFE94A) con halo suave, integrada en la escena como se indica. Sin personas, sin rostros, sin texto, sin letras, sin runas legibles, sin firmas, sin marcas de agua, nada fotográfico.`

Parámetros: relación de aspecto 3:4 vertical a la mayor resolución disponible; después `procesar_lote.sh` (recorte central exacto a 3:4 → Real-ESRGAN x4plus → Lanczos a 1536×2048 + leve unsharp → WebP q85).

## 7. Los 30 recuerdos

### Capítulo 1 — El Amanecer de los Recuerdos

*Valle del primer sol: el mundo despierta, las sombras apenas se retiran.*

#### Nivel 01 — El primer claro

- **Recuerdo (texto del juego):** «Las sombras se apartan un poco. Encierra tu primer recuerdo.»
- **Escena (v2, repintada tras la revisión de George; pendiente de su visto bueno):** recorrido de abajo arriba. Primer plano: arroyo con piedras y musgo, flores violetas y helechos. Plano medio: puente de piedra en arco y un sendero que sube junto a un arco en ruinas cubierto de hiedra. Arriba: loma coronada por un árbol dorado monumental de raíces enormes. Detrás: rayos del sol naciente, colinas, nubes con volumen y aves. La niebla y la sombra violeta se retiran por los bordes.
- **Chispa de Lumi:** junto a las raíces del árbol, al borde del sendero, a media altura del cuadro (~55 % desde arriba, ~70 % del ancho).
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720 con x=340.
- **Prompt exacto (v2):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica de amanecer. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo en esa franja. De abajo arriba en la franja central: en primer plano un arroyo cristalino con piedras redondeadas y musgo cruzado por un pequeño puente de piedra en arco, helechos, hongos, flores silvestres variadas (amapolas, margaritas, campanillas violetas) y mariposas; en el plano medio un sendero que sube hasta una loma donde se alza un árbol dorado monumental de tronco ancho y grandes raíces visibles, con un antiguo arco de piedra en ruinas cubierto de hiedra junto al sendero; junto al tronco, a media altura de la imagen, flota una única chispa diminuta de luz cálida amarilla dorada con halo suave que ilumina las raíces; al fondo colinas con un pueblito lejano y una cascada fina; arriba nubes con volumen, rayos del sol naciente entre las ramas y bandadas de aves. Niebla-sombra violeta azulada retirándose hacia los bordes izquierdo y derecho. Paleta: oro #F6C453, melocotón #F4A27A, verde prado #8DBF6A, cielo #BFE3F2, crema #FFF4D6, sombra #6B6FA8. Sin personas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 02 — El camino de vuelta

- **Recuerdo (texto del juego):** «Suelta el control si hace falta: tu luz sabe volver sola.»
- **Escena:** Sendero de tierra que serpentea de abajo arriba entre trigales y amapolas hasta un molino y una casita de piedra en la colina; golondrinas regresando al nido.
- **Chispa de Lumi:** Sobre el sendero, en el centro, dejando una tenue estela de luz que sigue el camino a casa.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=480.
- **Prompt exacto:**

```
Pintura digital original de fantasía épica en formato vertical retrato 3:4, estilo ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, atmósfera de leyenda. Escena: un camino de tierra serpentea desde la parte inferior hasta lo alto del lienzo entre colinas doradas y trigales con amapolas y cercas de madera, llevando a un molino de viento y una casita de piedra en la cima en el tercio superior; bandadas de golondrinas regresan al nido bajo un cielo melocotón con nubes esponjosas; restos de sombra azulada se disuelven en las esquinas inferiores. La chispa flota sobre el sendero en el centro, dejando una tenue estela luminosa sobre el camino. Paleta: oro #F6C453, melocotón #F4A27A, verde prado #8DBF6A, cielo #BFE3F2, crema #FFF4D6; restos de sombra azulada #6B6FA8 en los bordes. Detalle rico y repartido por todo el lienzo, sin zonas vacías grandes; elementos clave dentro del 80 % central. Una única chispa diminuta de luz cálida amarilla dorada (#FFE94A) con halo suave, integrada en la escena como se indica. Sin personas, sin rostros, sin texto, sin letras, sin runas legibles, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 03 — Las piedras que guardan

- **Recuerdo (texto del juego):** «Hay piedras que ni las sombras mueven. Rodéalas.»
- **Escena:** Círculo de menhires con musgo y flores en lo alto de una pradera; el sol asoma entre las dos piedras centrales; las sombras largas no logran moverlas. (Eco directo de los obstáculos que aparecen en el nivel 3.)
- **Chispa de Lumi:** Posada en la cima de la piedra más alta, como una vela encendida.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=370.
- **Prompt exacto:**

```
Pintura digital original de fantasía épica en formato vertical retrato 3:4, estilo ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, atmósfera de leyenda. Escena: un antiguo círculo de grandes piedras erguidas cubiertas de musgo y flores en lo alto de una pradera, vistas desde dentro del círculo de modo que las piedras se reparten por todo el alto del lienzo; el sol de la mañana asoma entre las dos piedras centrales; largas sombras azuladas intentan cubrir el suelo pero las piedras permanecen firmes; un río brillante y colinas al fondo; tréboles y flores blancas en primer plano. La chispa descansa sobre la cima de la piedra más alta como una vela encendida. Paleta: oro #F6C453, melocotón #F4A27A, verde prado #8DBF6A, cielo #BFE3F2, crema #FFF4D6; restos de sombra azulada #6B6FA8 en los bordes. Detalle rico y repartido por todo el lienzo, sin zonas vacías grandes; elementos clave dentro del 80 % central. Una única chispa diminuta de luz cálida amarilla dorada (#FFE94A) con halo suave, integrada en la escena como se indica. Sin personas, sin rostros, sin texto, sin letras, sin runas legibles, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 04 — El color que esperaba

- **Recuerdo (texto del juego):** «Detrás de esta sombra hay un color que te espera.»
- **Escena:** Jardín escondido entre acantilados: cascada alta, estanque turquesa, arcoíris en la bruma, explosión de flores; en los bordes aún queda gris desaturado que el color va venciendo.
- **Chispa de Lumi:** Dentro de la bruma, al pie de la cascada, justo donde nace el arcoíris.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=370.
- **Prompt exacto:**

```
Pintura digital original de fantasía épica en formato vertical retrato 3:4, estilo ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, atmósfera de leyenda. Escena: un jardín escondido en un valle de acantilados verdes; una cascada alta cae desde el tercio superior hasta un estanque turquesa; un arcoíris nace de la bruma; alrededor una explosión de color: flores rojas, violetas, naranjas y azules, árboles en flor rosados y mariposas; en los bordes del lienzo quedan restos de sombra gris desaturada que el color va venciendo. La chispa brilla dentro de la bruma al pie de la cascada, justo donde nace el arcoíris. Paleta: oro #F6C453, melocotón #F4A27A, verde prado #8DBF6A, cielo #BFE3F2, crema #FFF4D6; restos de sombra azulada #6B6FA8 en los bordes. Detalle rico y repartido por todo el lienzo, sin zonas vacías grandes; elementos clave dentro del 80 % central. Una única chispa diminuta de luz cálida amarilla dorada (#FFE94A) con halo suave, integrada en la escena como se indica. Sin personas, sin rostros, sin texto, sin letras, sin runas legibles, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 05 — El puerto de la mañana

- **Recuerdo (texto del juego):** «Cada trazo cuenta. Cada cierre devuelve algo.»
- **Escena:** Pueblo pesquero en una bahía: casas blancas con tejas de terracota escalonadas, faro blanco y rojo en lo alto, veleros y barcas de colores, redes y boyas en el muelle. Cierre luminoso del capítulo.
- **Chispa de Lumi:** En la linterna del faro: la primera luz que el mundo vuelve a encender.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=300.
- **Prompt exacto:**

```
Pintura digital original de fantasía épica en formato vertical retrato 3:4, estilo ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, atmósfera de leyenda. Escena: un pueblo pesquero en una bahía, casas blancas con tejados de terracota escalonadas por la colina, un faro de piedra blanco y rojo en el promontorio más alto en el tercio superior, veleros con velas crema y barcas de pesca de colores en el agua turquesa del puerto, gaviotas, y en la parte inferior un muelle de piedra con redes, cuerdas, boyas y macetas con flores; reflejos brillantes en el agua. La chispa brilla en la linterna del faro. Sin nombres en las barcas ni banderas con símbolos. Paleta: oro #F6C453, melocotón #F4A27A, verde prado #8DBF6A, cielo #BFE3F2, crema #FFF4D6; restos de sombra azulada #6B6FA8 en los bordes. Detalle rico y repartido por todo el lienzo, sin zonas vacías grandes; elementos clave dentro del 80 % central. Una única chispa diminuta de luz cálida amarilla dorada (#FFE94A) con halo suave, integrada en la escena como se indica. Sin personas, sin rostros, sin texto, sin letras, sin runas legibles, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 2 — La Tarde de los Farolillos

*El mundo recuerda su vida en común: mercados, plazas, bibliotecas. Las sombras empiezan a moverse (polillas, estática).*

#### Nivel 06 — El mercado de farolillos

- **Recuerdo (texto del juego):** «Las polillas huelen tu luz. Sé rápida.»
- **Escena:** Calle de mercado en cuesta al caer la tarde, toldos de colores, cientos de farolillos de papel; polillas de sombra revolotean entre ellos.
- **Chispa de Lumi:** Dentro del farolillo más grande, a media altura, con polillas oscuras a su alrededor.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=370.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz cálida de atardecer temprano. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano escalones de piedra con cestas de frutas, granadas, especias de colores en sacos, jarras de cerámica y flores; en el plano medio una calle de mercado empinada que sube entre puestos con toldos de tela ámbar, terracota y turquesa, casas de piedra con balcones y arcos; por encima, cientos de farolillos de papel encendidos colgando en guirnaldas que cruzan la calle y suben hacia el cielo; a media altura de la imagen, en el centro, el farolillo más grande contiene una única chispa diminuta de luz cálida amarilla dorada con halo suave, más brillante que los demás, rodeada de pequeñas polillas de sombra oscuras que revolotean; al fondo una torre de campanario y un cielo ámbar con nubes. Sombras violáceas en las esquinas. Paleta: ámbar #E8A33D, terracota #C8643B, teja #A84A2E, turquesa #3FA7A0, arena #F2DDB0, sombras #4B3F6B. Sin personas, sin texto, sin letreros, sin letras, sin caracteres escritos, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 07 — La plaza de la fuente

- **Recuerdo (texto del juego):** «Un recuerdo más y el mundo respira mejor.»
- **Escena:** Plaza empedrada con una fuente de piedra, palomas, balcones con geranios y un gran árbol; tarde serena.
- **Chispa de Lumi:** En el chorro más alto de la fuente, como una gota que no cae.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=360.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz dorada de media tarde. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano adoquines de piedra, macetas de barro con geranios rojos, una bicicleta antigua sin nadie apoyada en una farola, palomas picoteando migas; en el plano medio una fuente de piedra tallada de tres pisos con agua que cae en cascadas brillantes, palomas alzando el vuelo; en el chorro más alto de la fuente, a media altura de la imagen, una única chispa diminuta de luz cálida amarilla dorada con halo suave, como una gota de luz suspendida; detrás, fachadas de casas color arena y terracota con balcones de hierro llenos de flores, ropa tendida, un gran plátano de sombra a un lado y un campanario con cúpula turquesa; arriba cielo ámbar con nubes. Sombras violáceas en los bordes. Paleta: ámbar #E8A33D, terracota #C8643B, teja #A84A2E, turquesa #3FA7A0, arena #F2DDB0, sombras #4B3F6B. Sin personas, sin texto, sin letreros, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 08 — La biblioteca de los vientos

- **Recuerdo (texto del juego):** «Las sombras susurran que no vale la pena. Mienten.»
- **Escena:** Biblioteca circular altísima, escaleras de caracol, páginas en blanco que vuelan como pájaros; sombras susurrantes en los rincones.
- **Chispa de Lumi:** En el centro de un remolino de páginas que suben hacia la cúpula.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=380 (variante B; la A tenía la chispa débil y una vela que competía).
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz ámbar cálida entrando en haces. Toma panorámica del interior de una biblioteca circular altísima en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba: en primer plano una mesa de lectura de madera tallada con libros abiertos de páginas en blanco, un globo terráqueo antiguo, un tintero con pluma, un reloj de arena, un catalejo de latón y mapas enrollados; en el plano medio una escalera de caracol de madera tallada que sube en el centro rodeada de estanterías curvas llenas de libros de lomos de colores sin letras, pasarelas, escaleras de mano y lámparas apagadas; cientos de páginas en blanco vuelan en espiral como una bandada de pájaros alrededor de la escalera; en el centro exacto de ese remolino de páginas, a media altura de la imagen y algo por encima de la escalera, brilla con claridad una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave visible, que ilumina las páginas cercanas; arriba una cúpula de cristal ámbar. Sombras violáceas susurrantes con forma de humo se enroscan en los rincones inferiores. No hay velas ni otras llamas. Paleta: ámbar #E8A33D, terracota #C8643B, teja #A84A2E, turquesa #3FA7A0, arena #F2DDB0, sombras #4B3F6B. Sin personas, sin texto, sin letras en libros ni páginas ni mapas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 09 — Los acantilados de estática

- **Recuerdo (texto del juego):** «Chispas de estática corren por los bordes. Mira antes de volver.»
- **Escena:** Acantilados sobre el mar con una tormenta eléctrica que se acerca: chispas de estática recorren los bordes de las rocas. Primer aviso de lo que viene. (Eco de las chispas enemigas que aparecen en el nivel 9.)
- **Chispa de Lumi:** En la punta de una hierba alta del borde del acantilado, quieta y cálida frente a la estática azul.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=515.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz baja de final de tarde con tormenta. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano rocas mojadas, pozas de marea con conchas y estrellas de mar, olas rompiendo con espuma teñida de ámbar; en el plano medio un acantilado alto con hierbas altas, flores silvestres doblándose al viento y un pequeño faro de piedra apagado en ruinas; en la punta de una hierba alta al borde del acantilado, a media altura de la imagen, brilla quieta una única chispa diminuta de luz cálida amarilla dorada con halo suave; finas chispas y rayos de estática azul eléctrica recorren los bordes de las rocas y el contorno del acantilado; arriba una gran tormenta de nubes moradas y violetas avanzando, con un último rayo de sol ámbar abriéndose paso y gaviotas. Paleta: ámbar #E8A33D, terracota #C8643B, turquesa #3FA7A0, arena #F2DDB0, sombras #4B3F6B, acentos azul eléctrico. Sin personas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 10 — El festival de las luces

- **Recuerdo (texto del juego):** «Este recuerdo brilla más que los otros.»
- **Escena:** Festival al anochecer sobre un río: barquitas con velas, faroles flotantes subiendo al cielo, puentes adornados. Clímax festivo antes del crepúsculo.
- **Chispa de Lumi:** El farol flotante más alto, el que guía a los demás.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=440.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz de anochecer temprano. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano una orilla de piedra con barquitas de madera adornadas con flores y velas encendidas, nenúfares y pétalos flotando en el agua; en el plano medio un río ancho que sube en diagonal con reflejos dorados, cruzado por un puente de piedra en arco adornado con guirnaldas de farolillos, casas ribereñas con ventanas cálidas y tejados de teja; cientos de faroles de papel flotantes ascienden desde el río hacia el cielo; el farol flotante más alto, ligeramente más brillante y algo por encima de la mitad de la imagen, contiene una única chispa diminuta de luz cálida amarilla dorada con halo suave que guía a los demás; arriba cielo ámbar, rosado y violeta del anochecer con las primeras estrellas. Sombras violáceas en los bordes. Paleta: ámbar #E8A33D, terracota #C8643B, teja #A84A2E, turquesa #3FA7A0, arena #F2DDB0, sombras #4B3F6B. Sin personas, sin texto, sin letreros, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 3 — El Crepúsculo de los Puentes

*La luz se vuelve rosa y violeta; lo borrado empieza a notarse; todo es más grande, lejano y melancólico.*

#### Nivel 11 — Las terrazas que vuelven

- **Recuerdo (texto del juego):** «Lo que las sombras borraron, tu luz lo devuelve.»
- **Escena:** Ladera de terrazas de jardines y viñedos al crepúsculo, mitad gris borrada por la sombra y mitad recuperando su color a partir de la chispa.
- **Chispa de Lumi:** En el centro de la ladera, justo en la frontera entre lo borrado y lo recuperado.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=390 (variante B; la A tenía demasiado cielo y poco detalle en la ventana).
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz rosada de crepúsculo. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), llena de detalle de arriba abajo, con muy poco cielo (solo el sexto superior). De abajo arriba en la franja central: en primer plano un muro de piedra con macetas de barro, una carretilla de madera con cestas de uvas, un gato dormido sobre el muro, lavandas y rosales; luego una escalinata de piedra que sube en zigzag por una ladera de terrazas con viñedos, huertos, cipreses, pérgolas con glicinias, fuentes pequeñas y casitas de piedra con tejados de teja y ventanas cálidas, apiladas hasta lo alto del cuadro; la mitad izquierda de la ladera aparece gris y desvaída como borrada por la sombra y la mitad derecha recupera colores cálidos rosa, naranja y verde; en la frontera entre ambas mitades, en el centro de la imagen a media altura, en un rellano de la escalinata, brilla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave visible, de la que el color se extiende como una onda; arriba del todo un pueblo en la cima y un cielo rosa y malva. Paleta: rosa #E58FA6, malva #9B6BB0, violeta #5B3F8C, naranja #F08A4B, lavanda #D9C6EE, sombras #2E2350. Sin personas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 12 — Un respiro en el lago

- **Recuerdo (texto del juego):** «Un respiro, un trazo, un recuerdo.»
- **Escena:** Lago de montaña en calma perfecta al crepúsculo, embarcadero de madera, nenúfares, reflejo especular del cielo.
- **Chispa de Lumi:** Sobre el agua al final del embarcadero, con su reflejo debajo.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=390 (variante B; la A era demasiado sencilla).
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz de crepúsculo en calma. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico y variado de arriba abajo. De abajo arriba en la franja central: en primer plano una orilla con piedras cubiertas de musgo, juncos, lirios, nenúfares rosas y blancos en flor, libélulas, un farol de papel apagado y una barca de remos de madera vacía amarrada con flores dentro; en el plano medio un embarcadero de madera con postes, cuerdas y una pequeña caseta de pesca con tejado de tablas avanza hacia el centro del lago en calma que refleja el cielo; al final del embarcadero, en el centro de la imagen a media altura, flota sobre el agua una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave visible y su reflejo en el agua; detrás una isla pequeña con un sauce llorón y un pequeño templete de piedra, una orilla con pinos y una cabaña con chimenea humeante; al fondo montañas nevadas teñidas de rosa y un cielo malva y lavanda con nubes y aves. Sombras violetas en las esquinas. Paleta: rosa #E58FA6, malva #9B6BB0, violeta #5B3F8C, naranja #F08A4B, lavanda #D9C6EE, sombras #2E2350. Sin personas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 13 — El bosque que se espesa

- **Recuerdo (texto del juego):** «Cuanto más lejos vuelas, más espesas son las sombras.»
- **Escena:** Bosque de árboles gigantes y retorcidos; la luz violeta se filtra en rayos finos; las sombras se enredan en las raíces.
- **Chispa de Lumi:** Bajo el arco de piedra cubierto de enredaderas, junto a un helecho joven que ilumina (algo por debajo de la mitad del cuadro).
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=410 (variante B; en la A la chispa quedaba al 87 % de altura, demasiado abajo).
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz malva de crepúsculo filtrándose en rayos finos. Toma panorámica de un bosque antiguo en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano raíces enormes y retorcidas cubiertas de musgo, helechos, setas luminiscentes lavanda y un pequeño arroyo entre piedras; en el plano medio un sendero de piedras con musgo sube hacia un arco de piedra antiguo cubierto de enredaderas entre troncos gigantes y retorcidos; justo bajo el arco, en el centro de la imagen y a media altura (algo por debajo de la mitad), brilla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave visible que ilumina un pequeño helecho joven a su lado; al fondo los troncos se pierden en niebla violeta y rayos finos de luz rosa caen desde lo alto entre las copas, con búhos y polillas en las ramas. Sombras espesas de tinta violeta oscura se enredan en las raíces y avanzan desde los bordes izquierdo y derecho, más densas que antes. Paleta: rosa #E58FA6, malva #9B6BB0, violeta #5B3F8C, naranja #F08A4B, lavanda #D9C6EE, sombras #2E2350. Sin personas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 14 — El puente de los candados

- **Recuerdo (texto del juego):** «Alguien, en algún lugar, recordará esto contigo.»
- **Escena:** Viejo puente de piedra sobre un desfiladero, barandillas cubiertas de pequeños candados y cintas; niebla violeta abajo.
- **Chispa de Lumi:** Prendida en una cinta atada a mitad del puente.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=420.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz de crepúsculo rosa y violeta. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano el inicio de un puente sobre un desfiladero: losas de piedra, una farola de hierro apagada, flores silvestres en las grietas y una barandilla de piedra cubierta de cientos de pequeños candados de metal y cintas de colores ondeando al viento; en el plano medio el viejo puente de piedra en arco cruza el abismo hacia el centro de la imagen, con niebla violeta muy abajo en el fondo del desfiladero y una cascada fina cayendo por la pared rocosa; en una cinta atada a mitad del puente, en el centro de la imagen a media altura, brilla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave; al otro lado del puente una torre de vigía antigua con ventana; arriba montañas recortadas contra un cielo rosa, malva y naranja con nubes y aves. Paleta: rosa #E58FA6, malva #9B6BB0, violeta #5B3F8C, naranja #F08A4B, lavanda #D9C6EE, sombras #2E2350. Sin personas, sin texto, sin inscripciones, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 15 — El observatorio del cielo

- **Recuerdo (texto del juego):** «Pequeña luz, gran cielo. Sigue.»
- **Escena:** Observatorio de cúpula abierta en una cumbre; inmenso cielo de crepúsculo con las primeras estrellas; el mundo diminuto abajo.
- **Chispa de Lumi:** En la boca del gran telescopio, mirando al cielo.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=430.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, crepúsculo avanzado. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano una escalinata de piedra con flores de lavanda, un astrolabio de latón y esferas armilares sobre pedestales; en el plano medio un antiguo observatorio de piedra con la cúpula abierta en la cumbre de una montaña, del que asoma un gran telescopio de latón apuntando al cielo; en la boca del telescopio, en el centro de la imagen y algo por encima de la mitad (a unos dos quintos de altura desde arriba), brilla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave; abajo a los lados, valles con ríos diminutos y un pueblo lejano; arriba un cielo inmenso de crepúsculo que se degrada de naranja en el horizonte a violeta profundo, con las primeras estrellas, constelaciones tenues, una luna creciente fina y nubes rosadas. Paleta: rosa #E58FA6, malva #9B6BB0, violeta #5B3F8C, naranja #F08A4B, lavanda #D9C6EE, sombras #2E2350. Sin personas, sin texto, sin letras, sin números, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 4 — La Noche de Lluvia

*Cae la noche (nivel 16, la última luz) y llega la lluvia azul; recuerdos íntimos y nostálgicos que las sombras casi han ahogado.*

#### Nivel 16 — La última luz del día

- **Recuerdo (texto del juego):** «Hasta la noche más larga guarda un amanecer.»
- **Escena:** Llanura con un árbol enorme; el sol se hunde en el horizonte; la noche avanza desde arriba. Apertura del capítulo: la puerta a la noche.
- **Chispa de Lumi:** El último destello dorado, en lo alto de la copa (~25 % desde arriba); el sol ya se ha puesto y solo queda una franja tenue en el horizonte.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=340 (variante B; la A tenía un primer plano demasiado sencillo).
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, momento justo después de la puesta de sol, cuando cae la noche. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con mucho detalle variado de arriba abajo. De abajo arriba en la franja central: en primer plano un pequeño arroyo con piedras planas, lirios y campanillas violetas cerrándose, helechos, una vieja rueda de carro caída entre la hierba, un búho posado en un poste de cerca y conejos que se esconden; luego un sendero de tierra entre trigales oscuros y muros bajos de piedra que sube hasta una loma; en la loma un árbol inmenso y antiguo de copa ancha con raíces visibles y un columpio de cuerda vacío colgando de una rama; en lo alto de la copa, a media altura del cuadro (entre el 35 y el 45 % desde arriba), brilla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave, el último destello dorado del día y la única luz cálida de la escena; detrás, colinas, un molino lejano en silueta y una franja tenue naranja y rosa en el horizonte sin disco solar; arriba el cielo pasa de violeta a azul noche con las primeras estrellas y nubes iluminadas por la luna. Luz lunar azul fría que revela texturas en todo el cuadro, sin zonas negras planas. Paleta: naranja #F08A4B, rosa #E58FA6, violeta #5B3F8C, azul noche #1F3A68, índigo #2A2F5E, plata #C9D6E3. Sin personas, sin ventanas encendidas, sin farolas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 17 — Olor a lluvia vieja

- **Recuerdo (texto del juego):** «Un olor a lluvia vieja se asoma entre las sombras.»
- **Escena:** Callejón de una ciudad antigua bajo la lluvia nocturna, adoquines brillantes, faroles, charcos con reflejos.
- **Chispa de Lumi:** Reflejada en el charco más grande, como si la luz estuviera bajo el agua.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=450.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, noche de lluvia azul. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano adoquines mojados y brillantes, un gran charco, macetas con plantas empapadas, un paraguas viejo cerrado apoyado en un portal, un gato acurrucado bajo un alero; en el charco grande, en la mitad inferior de la imagen (hacia el 65 % desde arriba), se refleja una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave, que flota justo encima del charco, la única luz cálida de toda la escena; en el plano medio un callejón empinado de una ciudad antigua con escaleras de piedra, arcos, balcones de hierro, enredaderas, canalones que gotean y ropa tendida mojada; al fondo tejados, chimeneas y una torre bajo nubes de lluvia, la lluvia cae en trazos finos plateados. Todas las ventanas a oscuras y faroles apagados; la escena se ilumina solo por luz de luna azul fría y reflejos plateados que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: azul noche #1F3A68, índigo #2A2F5E, azul lluvia #5C86B8, cian #6ECDE6, plata #C9D6E3, sombras #0F1630. Sin personas, sin texto, sin letreros, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 18 — El carrusel dormido

- **Recuerdo (texto del juego):** «Aquí alguien reía. Las sombras todavía lo esconden.»
- **Escena:** Carrusel antiguo abandonado en un parque bajo la lluvia, caballitos detenidos, guirnaldas apagadas.
- **Chispa de Lumi:** La única bombilla encendida, en la punta del techo del carrusel (~21 % desde arriba); todas las demás bombillas, apagadas.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=370 (variante B; en la A la bombilla quedaba al 9 % del borde superior y las guirnaldas encendidas competían).
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, noche de lluvia azul en un parque. Vista con la cámara alejada y algo elevada, de modo que hay bastante cielo y árboles por encima del carrusel. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano un sendero de grava mojada con charcos, hojas caídas, un banco de hierro forjado, una cometa rota y un osito de peluche empapado; en el plano medio un carrusel antiguo ornamentado y detenido, con caballitos de madera de colores apagados, espejos y columnas doradas descoloridas, completamente apagado, todas sus bombillas apagadas y grises; en la punta del techo del carrusel, a media altura de la imagen (entre el 40 y el 50 % desde arriba), brilla una única bombilla encendida: una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave, la única luz cálida de toda la escena; sombras de tinta se enroscan en los postes; arriba y detrás árboles altos mojados, una noria quieta y nubes de lluvia con la luna velada, lluvia en trazos finos plateados. Ninguna farola ni ventana encendida; luz de luna azul fría que revela texturas en todo el cuadro, sin zonas negras planas. Paleta: azul noche #1F3A68, índigo #2A2F5E, azul lluvia #5C86B8, cian #6ECDE6, plata #C9D6E3, sombras #0F1630. Sin personas, sin texto, sin letreros, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 19 — La luz que tiembla

- **Recuerdo (texto del juego):** «Tu luz tiembla, pero no se apaga.»
- **Escena:** Gruta de cristales azules goteando; una corriente de aire hace temblar todo.
- **Chispa de Lumi:** En el centro de la gruta, temblorosa, reflejada en cientos de cristales.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=380.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, interior de una gruta de cristales. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano un arroyo subterráneo cristalino con piedras pulidas, musgo azul luminiscente tenue, pequeños cristales y gotas cayendo en ondas; en el plano medio grandes cristales azules, cian y plateados que crecen del suelo y del techo, columnas de estalactitas y estalagmitas, un puente natural de roca; en el centro de la gruta, a media altura de la imagen (hacia el 50 %), tiembla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave, la única luz cálida de la escena, y su reflejo dorado tembloroso se repite en cientos de facetas de cristal a su alrededor; al fondo galerías que se pierden en penumbra azul y una abertura alta por la que entra una luz de luna fría. Toda la gruta se ilumina con brillos fríos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: azul noche #1F3A68, índigo #2A2F5E, azul lluvia #5C86B8, cian #6ECDE6, plata #C9D6E3, sombras #0F1630. Sin personas, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 20 — El vitral sumergido

- **Recuerdo (texto del juego):** «Detrás de esta sombra hay un color que te espera.»
- **Escena:** Catedral hundida bajo el agua; un gran rosetón de vitrales aún conserva color; peces y burbujas.
- **Chispa de Lumi:** En el centro del rosetón, haciendo que los colores revivan.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=375.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, interior de una catedral gótica hundida bajo el agua de noche. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano el suelo de mosaico cubierto de arena, conchas, corales, algas que ondean, bancos de piedra volcados y un cofre cerrado; en el plano medio la nave central con columnas cubiertas de algas que suben a los lados, bancos de peces plateados y burbujas, medusas pálidas; en la pared del fondo, centrado en la imagen y algo por encima de la mitad (hacia el 35-40 % desde arriba, nunca pegado al borde superior), un gran rosetón de vitrales geométricos que aún conserva colores apagados azules, violetas y rojos; en el centro exacto del rosetón brilla una única chispa pequeña de luz cálida amarilla dorada #FFE94A con halo suave, la única luz cálida de la escena, y los colores del vitral reviven a su alrededor; arriba la bóveda con nervaduras y rayos de luna atravesando el agua. Brillos fríos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: azul noche #1F3A68, índigo #2A2F5E, azul lluvia #5C86B8, cian #6ECDE6, plata #C9D6E3, sombras #0F1630. Sin personas, sin figuras en los vitrales, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 5 — El Reino de las Sombras

*En tren hacia el reino de ceniza (nivel 21): Lumi entra en la tierra de quienes borran: ceniza, brasas y carmesí. Lo más oscuro del viaje.*

#### Nivel 21 — El tren al reino de ceniza

- **Recuerdo (texto del juego):** «Cada trazo cuenta. Cada cierre devuelve algo.»
- **Escena:** Tren de vapor cruzando un viaducto altísimo hacia el reino de las sombras: valle de ceniza, ríos de brasa abajo. Puerta del capítulo.
- **Chispa de Lumi:** En el farol delantero de la locomotora.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=440.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y amenazante, ilustración pictórica con pinceladas visibles de óleo y gouache, cielo carmesí y humo. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano rocas negras de basalto, vías de tren oxidadas, raíles retorcidos, ceniza gris y pavesas rojas flotando; en el plano medio un tren de vapor antiguo de hierro negro con detalles de latón cruza un viaducto de piedra altísimo de muchos arcos que atraviesa el cuadro a media altura, con humo gris y vapor; el farol delantero de la locomotora, a media altura de la imagen (hacia el 45 % desde arriba), es una única chispa pequeña de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo suave, claramente distinta del rojo-naranja de las brasas; muy abajo bajo el viaducto un valle de ceniza surcado por ríos de brasa carmesí y naranja oscuro; al fondo montañas negras dentadas y torres en ruinas del reino de las sombras, siluetas de enormes criaturas de sombra sin rostro entre la niebla; arriba un cielo carmesí con nubes de humo. Brillos rojizos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: carbón #1A1416, ceniza #4A4247, carmesí #9E1F2E, brasa #E2572B, óxido #7A3B22, hueso #D8CFC2. Sin personas, sin gore, sin texto, sin letras ni números en el tren, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 22 — El enjambre

- **Recuerdo (texto del juego):** «Las polillas huelen tu luz. Sé rápida.»
- **Escena:** Ruinas de una ciudad cubierta de ceniza; un enjambre gigantesco de polillas de sombra forma un remolino.
- **Chispa de Lumi:** En el ojo del remolino de polillas (~32 % desde arriba), sin apagarse.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=410.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y amenazante, ilustración pictórica con pinceladas visibles de óleo y gouache, ciudad en ruinas bajo un cielo de ceniza. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano escombros de piedra tallada, una estatua de león de piedra rota, columnas caídas, una fuente seca cubierta de ceniza y brasas rojas dispersas; en el plano medio una avenida en ruinas entre torres rotas y arcos colosales que suben por los lados; en el centro un enjambre gigantesco de miles de polillas de sombra negras y violáceas forma un remolino en espiral que gira alrededor de un ojo; en el ojo del remolino, en el centro de la imagen y a media altura (hacia el 45 % desde arriba), brilla sin apagarse una única chispa pequeña de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo suave, claramente distinta del rojo-naranja de las brasas; arriba torres rotas y un cielo carbón y carmesí con pavesas flotando. Brillos rojizos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: carbón #1A1416, ceniza #4A4247, carmesí #9E1F2E, brasa #E2572B, óxido #7A3B22, hueso #D8CFC2. Sin personas, sin gore, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 23 — La torre del reloj roto

- **Recuerdo (texto del juego):** «Un recuerdo más y el mundo respira mejor.»
- **Escena:** Torre de reloj colosal en ruinas, engranajes gigantes al aire, agujas detenidas; cielo carmesí.
- **Chispa de Lumi:** Atrapada en el engranaje central de la torre (~47 % desde arriba), a punto de ponerlo en marcha.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=378.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y amenazante, ilustración pictórica con pinceladas visibles de óleo y gouache, cielo carmesí con humo. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano una plaza de losas rotas con engranajes de bronce caídos, muelles, péndulos, cadenas, ceniza y brasas rojas; en el plano medio la base de una torre de reloj colosal en ruinas vista desde abajo, con contrafuertes, gárgolas de sombra sin rostro y escaleras; la torre sube por todo el cuadro con su maquinaria al aire: engranajes gigantes de bronce oxidado, ejes y cadenas colgando; atrapada entre dos engranajes enormes, en el centro de la imagen y a media altura (hacia el 45-50 % desde arriba), brilla una única chispa pequeña de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo suave, claramente distinta del rojo-naranja de las brasas, como a punto de volver a ponerlos en marcha; más arriba la esfera rota del reloj sin números ni agujas legibles, y un cielo carmesí con humo y siluetas de grandes alas de sombra. Brillos rojizos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: carbón #1A1416, ceniza #4A4247, carmesí #9E1F2E, brasa #E2572B, óxido #7A3B22, hueso #D8CFC2. Sin personas, sin gore, sin texto, sin números, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 24 — El bosque de los susurros

- **Recuerdo (texto del juego):** «Las sombras susurran que no vale la pena. Mienten.»
- **Escena:** Bosque muerto de árboles negros cuyas ramas parecen garras; niebla roja; ojos tenues en la oscuridad.
- **Chispa de Lumi:** Sobre un pequeño brote verde en el suelo, el único ser vivo del bosque.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=380.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y amenazante, ilustración pictórica con pinceladas visibles de óleo y gouache, bosque muerto con niebla carmesí. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano suelo de ceniza con raíces negras retorcidas, hojas secas, piedras con líquenes grises, un pequeño claro donde crece un único brote verde fresco con dos hojas; sobre ese brote verde, en la mitad inferior de la imagen (hacia el 60 % desde arriba), brilla una única chispa pequeña de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo suave, claramente distinta del rojo de la niebla; en el plano medio un sendero entre árboles muertos negros y altísimos cuyas ramas retorcidas parecen garras que se cierran hacia el centro, telarañas y lianas secas; entre los troncos del fondo, pares de ojos tenues de sombra y siluetas de criaturas de sombra altas y sin rostro que observan; arriba las ramas forman una bóveda y una niebla carmesí con una luna roja velada. Brillos rojizos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: carbón #1A1416, ceniza #4A4247, carmesí #9E1F2E, brasa #E2572B, óxido #7A3B22, hueso #D8CFC2, un único toque verde. Sin personas, sin gore, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 25 — Las brasas que no duermen

- **Recuerdo (texto del juego):** «Las brasas no duermen. Tú tampoco.»
- **Escena:** Fragua volcánica: ríos de lava, yunques gigantes, cadenas; la forja donde las sombras funden los recuerdos.
- **Chispa de Lumi:** Sobre el yunque central, más pura y cálida que la lava.
- **Encuadre usado:** fuente 1280×720 → ventana 3:4 de 540×720, x=378.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y amenazante, ilustración pictórica con pinceladas visibles de óleo y gouache, interior de una fragua volcánica colosal. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano suelo de roca volcánica agrietado con brasas, tenazas y martillos gigantes de hierro, moldes con formas de objetos olvidados (una llave, una campana, una rueda) y cadenas; en el plano medio un yunque colosal de hierro negro sobre un pedestal de roca; sobre el yunque, en el centro de la imagen y a media altura (hacia el 50 % desde arriba), descansa una única chispa pequeña de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo suave, más pura y clara que la lava y claramente distinta de su rojo-naranja; detrás, ríos de lava carmesí y naranja oscuro bajan en cascada por las paredes de roca, fuelles gigantes, chimeneas y pasarelas de hierro; arriba estructuras de hierro oscuro, humo, pavesas y una gran figura de sombra con cuernos y sin rostro que vigila desde lo alto. Brillos rojizos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: carbón #1A1416, ceniza #4A4247, carmesí #9E1F2E, brasa #E2572B, óxido #7A3B22, hueso #D8CFC2. Sin personas, sin gore, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 6 — La Leyenda de Lumi

*Empieza con el corazón que aún late (nivel 26) y acaba en el amanecer final. Batalla y renacimiento: noche profunda partida por oro; escala colosal y legendaria.*

#### Nivel 26 — El corazón que aún late

- **Recuerdo (texto del juego):** «Este recuerdo brilla más que los otros.»
- **Escena:** Cámara de cristal negro donde las sombras guardan los recuerdos robados en esferas apagadas; una late. Apertura del capítulo final: el primer latido de la rebelión de la luz.
- **Chispa de Lumi:** Dentro de una esfera de cristal en lo alto de la escalinata (~40 % desde arriba), la única que vuelve a encenderse; ya es un orbe con halo amplio, no un punto.
- **Encuadre usado:** `src/n26a.jpg`, fuente 1280×720 → ventana 3:4 de 540×720, x=375.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y legendaria, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano suelo de obsidiana pulida con reflejos violetas, fragmentos de cristal, esferas de vidrio apagadas caídas y rotas, vetas carmesí; en el plano medio una escalinata monumental de cristal negro que sube por el centro hacia un altar, flanqueada por pilares de obsidiana; a ambos lados y hasta lo alto, paredes con nichos llenos de cientos de esferas de vidrio apagadas grises y violáceas, cada una un recuerdo robado; en lo alto de la escalinata, en el centro de la imagen y a media altura (hacia el 45 % desde arriba), una sola esfera vuelve a encenderse y dentro de ella brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, que ilumina los cristales cercanos con reflejos dorados; arriba una bóveda de cristal negro con grietas por las que entra una tenue luz púrpura. Brillos violetas y dorados que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: noche #0B0A1F, púrpura #3B1E6E, carmesí #9E1F2E en las vetas, oro #FFC94A, luz #FFE94A. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 27 — Lo que borraron

- **Recuerdo (texto del juego):** «Lo que las sombras borraron, tu luz lo devuelve.»
- **Escena:** Un coloso de sombra del tamaño de una montaña se alza sobre una ciudad apagada; donde pasa Lumi, las ventanas se encienden.
- **Chispa de Lumi:** Estrella radiante ante el pecho del coloso (~35 % desde arriba), al final de la estela que enciende las ventanas; su luz agrieta el humo del coloso.
- **Encuadre usado:** `src/n27a.jpg`, fuente 1280×720 → ventana 3:4 de 540×720, x=410.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y legendaria, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, escala colosal. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano tejados y chimeneas de una ciudad antigua de piedra, puentes y calles en cuesta; una estela de luz dorada sube serpenteando desde abajo a través de la ciudad y por donde pasa cientos de ventanas se encienden en oro cálido, mientras el resto de la ciudad sigue azul y violeta; en el plano medio torres y cúpulas; arriba un coloso de sombra del tamaño de una montaña, sin rostro, hecho de humo negro violáceo y noche, con brazos enormes que se abren sobre la ciudad; al final de la estela, ante el pecho del coloso, hacia el 35 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A, más grande y brillante, con núcleo blanco y un halo dorado amplio que hace retroceder el humo del coloso; estrellas y nubes violetas arriba. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: noche #0B0A1F, púrpura #3B1E6E, oro #FFC94A, luz #FFE94A, blanco alba #FFF8E7, cian estelar #7FD8F0. Sin personas, sin rostros, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 28 — El aliento del dragón de luz

- **Recuerdo (texto del juego):** «Un respiro, un trazo, un recuerdo.»
- **Escena:** Los recuerdos ya recuperados se unen y forman un dragón de luz que serpentea por el cielo nocturno.
- **Chispa de Lumi:** Sol pequeño en la frente del dragón (~40 % desde arriba), del que nace la luz de todo su cuerpo.
- **Encuadre usado:** `src/n28b (variante B: en la A la chispa quedaba a ~10 % del borde superior).jpg`, fuente 1280×720 → ventana 3:4 de 540×720, x=340.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y legendaria, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo, y con espacio de cielo estrellado por encima de la cabeza del dragón. De abajo arriba en la franja central: en primer plano un mar de nubes nocturnas con bordes dorados y picos de montaña nevados asomando; un dragón inmenso, majestuoso y benévolo, hecho de luz dorada y cian, formado por cientos de fragmentos luminosos (diminutos faros, farolillos, hojas, engranajes, estrellas) asciende en espiral serpenteando desde las nubes; su cabeza gira hacia el espectador en el centro de la imagen, a media altura (hacia el 40 % desde arriba), y en su frente brilla la chispa de luz amarillo limón dorado #FFE94A, grande y radiante, con núcleo blanco y halo amplio, como su corazón y guía; por encima de la cabeza, el tercio superior del cuadro es cielo nocturno profundo con estrellas, auroras cian y violetas y una luna pálida lejana. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: noche #0B0A1F, púrpura #3B1E6E, oro #FFC94A, luz #FFE94A, blanco alba #FFF8E7, cian estelar #7FD8F0. Sin personas, sin rostros humanos, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 29 — La torre en el ojo de la tormenta

- **Recuerdo (texto del juego):** «Cuanto más lejos vuelas, más espesas son las sombras.»
- **Escena:** Torre negra infinita en el centro de un huracán de sombra con relámpagos violetas.
- **Chispa de Lumi:** Estrella cegadora en la punta de la espiral dorada que sube por la torre (~40 % desde arriba); sobre ella se abre el ojo de la tormenta con el primer resplandor del alba.
- **Encuadre usado:** `src/n29a.jpg`, fuente 1280×720 → ventana 3:4 de 540×720, x=400.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y legendaria, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, escala colosal. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano escombros de piedra negra flotando y una escalera rota en espiral alrededor de la base de una torre; en el centro una torre negra altísima de piedra y obsidiana con contrafuertes y balcones rotos atraviesa todo el cuadro de abajo arriba, en el ojo de un huracán de sombra: nubes violetas oscuras en espiral, relámpagos violetas y blancos, rocas flotantes; una espiral de luz dorada asciende alrededor de la torre dejando un hilo de oro brillante, y en su punta, a media altura (hacia el 45 % desde arriba), brilla la chispa de luz amarillo limón dorado #FFE94A, grande y radiante, con núcleo blanco y un halo amplio que ilumina la piedra de la torre y aparta las nubes; en lo alto, sobre la punta de la torre, se abre un círculo de cielo claro con un primer resplandor de alba. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Paleta: noche #0B0A1F, púrpura #3B1E6E, oro #FFC94A, luz #FFE94A, blanco alba #FFF8E7, cian estelar #7FD8F0. Sin personas, sin rostros, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 30 — El amanecer de todos los recuerdos

- **Recuerdo (texto del juego):** «Alguien, en algún lugar, recordará esto contigo.»
- **Escena:** Final legendario: el mundo entero renace al alba; en el cielo, constelaciones con la forma de los recuerdos anteriores (árbol, molino, faro, carrusel, dragón).
- **Chispa de Lumi:** Es el sol naciente (~45 % desde arriba): Lumi convertida en el amanecer, con rayos sobre todo el mundo y el dragón de luz en arco por encima.
- **Encuadre usado:** `src/n30c (elegida entre 3: la A era más sobria y tenía menos constelaciones dentro del encuadre; la B convertía el sol en un corazón).jpg`, fuente 1280×720 → ventana 3:4 de 540×720, x=405.
- **Prompt exacto (usado, versión de franja central):**

```
Pintura digital original de fantasía épica y legendaria, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, amanecer total. Toma panorámica en la que todo lo esencial cae en una franja vertical central estrecha (el 40 % central del ancho), con detalle rico de arriba abajo. De abajo arriba en la franja central: en primer plano un prado florido sobre una colina con un árbol monumental de hojas doradas cuyas raíces abrazan piedras antiguas, y restos de sombra violeta que se deshacen en polvo de luz; en el plano medio un valle legendario con un río de oro, un puente de piedra, un molino, una torre de reloj reparada, un faro en una costa lejana, todo bañado por la primera luz; detrás, en el centro de la imagen y a media altura (hacia el 45 % desde arriba), un sol inmenso se alza sobre el horizonte y su centro es la chispa de luz amarillo limón dorado #FFE94A con núcleo blanco puro, tan brillante que irradia rayos de luz volumétrica sobre todo el paisaje; en el cielo, sobre el sol, un dragón de luz dorada y cian vuela en arco y lo rodean constelaciones luminosas con forma de árbol, faro y carrusel; arriba cielo de oro, rosa y lavanda con nubes con bordes de fuego dorado. Glorioso, triunfal, el final de una leyenda. Sin zonas negras. Paleta: púrpura #3B1E6E solo arriba, oro #FFC94A, luz #FFE94A, blanco alba #FFF8E7, cian estelar #7FD8F0, verde vivo. Sin personas, sin rostros, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

## 8. Entrega y control de calidad

- Archivos: `fondos/nivelNN.png` (1536×2048, máster sin pérdida) y `fondos/nivelNN.webp` (calidad 85, para el APK).
- Checklist por imagen: 3:4 vertical · sin texto/letras/firmas · sin personas · nada fotográfico · una sola chispa, cálida, dentro del 70 % central · detalle en toda la superficie · paleta del capítulo.
- Hoja de contacto por lote (`fondos/hoja_loteN.png`): el número de nivel solo va en la hoja, nunca en los fondos.

## 9. Notas de producción — Lote 1 (17-oct-2026)

- **Limitación del generador:** GenerateImage solo entrega 1280×720 apaisado (ignora 3:4/9:16). Método: prompt de toma panorámica con todo lo esencial en una franja vertical central (~42 % del ancho) → se elige la mejor ventana 3:4 de 540×720 (`ventana.sh`, offset horizontal x) → `procesar_lote.sh NN:x` (Real-ESRGAN realesrgan-x4plus a 2160×2880 → Lanczos 1536×2048 + unsharp suave → PNG + WebP q85).
- **Nivel 01 (v1, descartada tras la revisión de George por demasiado sencilla):** versión **apilando 3 paneles** (cielo arriba + escena original + prado abajo, generados con la escena como referencia y fundidos en 160 px de solape) → 1155×1540 nativos → realesr-animevideov3 ×2 → 1536×2048. Costuras invisibles, pero la escena era pobre frente a 02–05. Está en `descartes/nivel01_apilado_v1.*`.
- **Nivel 01 v2 (vigente):** se repintó con el método de 02–05. De 3 variantes se eligió la A (arroyo, puente, arco con hiedra, árbol monumental), ventana x=340. Las otras dos se descartaron porque la chispa competía con el sol detrás del tronco. Fuentes en `src/n1v2_1..3.jpg`.
- **Ventanas usadas:** 01 x=340 (v2) · 02 x=480 · 03 x=370 (regenerado con prompt de franja central) · 04 x=370 · 05 x=300 (regenerado con prompt de franja central).
- Fuentes 1280×720 en `src/` y `raw/`.
- Herramientas: Real-ESRGAN ncnn en `/workspace/tools/realesrgan` (CPU con lavapipe, `mesa-vulkan-drivers:amd64`); ~3,5 min por ventana con x4plus.

### Capítulo 2 (17-oct-2026)

- Mismo método: prompt de franja central → ventana de 540×720 → x4plus → 1536×2048. Ventanas: 06 x=370 · 07 x=360 · 08 x=380 (variante B) · 09 x=515 · 10 x=440 (recentrado para llevar el farol-chispa hacia el centro). Fuentes en `src/n06a..n10a.jpg` y `src/n08b.jpg`.

### Capítulo 3 (17-oct-2026)

- Mismo método. Ventanas: 11 x=390 (B) · 12 x=390 (B) · 13 x=410 (B) · 14 x=420 · 15 x=430. Regla nueva aplicada: la chispa a ≥15 % del borde superior (en 15 queda al ~25 %, que es la más alta del capítulo). Fuentes en `src/n11a..n15a.jpg` y `src/n11b..n13b.jpg`.

### Capítulo 4 (17-oct-2026)

- Mismo método. Ventanas: 16 x=340 (B) · 17 x=450 · 18 x=370 (B) · 19 x=380 · 20 x=375. Reglas nocturnas añadidas a cada prompt: la chispa es la única luz cálida (sin farolas ni ventanas encendidas; en el 18 todas las bombillas del carrusel van apagadas), y la luz lunar fría revela texturas en todo el cuadro, sin negros planos. Chispa a ≥15 % del borde superior. Fuentes en `src/n16a..n20a.jpg`, `src/n16b.jpg` y `src/n18b.jpg`. Al nivel 18 se le aplicó un levantamiento suave de sombras (`-fx "u+0.06*(1-u)^4"`) porque tenía ~10 % de zonas casi negras; el original está en `descartes/nivel18_sin_levantar_sombras.png`.

### Capítulo 5 (17-oct-2026)

- Mismo método. Ventanas: 21 x=440 · 22 x=410 · 23 x=378 · 24 x=380 · 25 x=378 (todas variante A). Reglas añadidas a cada prompt: tono épico y amenazante sin gore (criaturas de sombra sin rostro, ruinas colosales, brasas). La chispa se describe como «amarillo limón dorado con núcleo casi blanco, claramente distinta del rojo-naranja de las brasas». Medido en las fuentes: el halo de la chispa queda en 32–41° de tono y las brasas en 2–10°. Fuentes en `src/n21a..n25a.jpg`.
- Control de zonas negras en los finales (luma < 12 en una reducción a 96×128): 21 tenía 3,4 %, 22 2,9 %, 23 12,2 %, 24 2,8 % y 25 10,1 %. A 21, 23 y 25 se les levantaron las sombras con `-fx "u+0.06*(1-u)^4"` y quedaron en 0 %. Los originales están en `descartes/nivelNN_sin_levantar_sombras.png`.
- Contenido: criaturas de sombra sin rostro (21 al fondo; 24 con ojos rojos tenues entre los troncos; 25 con una figura con cuernos que vigila). Nada de gore, sangre ni horror explícito.

### Capítulo 6 (17-oct-2026)

- Mismo método. Ventanas: 26 x=375 (A) · 27 x=410 (A) · 28 x=340 (B: en la A la chispa quedaba a ~10 % del borde superior) · 29 x=400 (A) · 30 x=405 (C, elegida entre tres variantes).
- La chispa crece de capítulo en capítulo: orbe dentro de una esfera (26) → estrella ante el coloso (27) → corazón-sol del dragón (28) → estrella cegadora que abre la tormenta (29) → el sol naciente mismo (30). La paleta va de la noche de obsidiana (26) al amanecer total (30).
- Control de zonas negras: 26 tenía 9,6 % y se le levantaron las sombras con `-fx "u+0.06*(1-u)^4"` hasta 0 %; el original está en `descartes/nivel26_sin_levantar_sombras.png`. El resto: 27 0,2 % · 28 0,1 % · 29 1,7 % · 30 0 %.
- Variantes del 30: `src/n30a.jpg` (cumbre con árbol joven, sobria), `src/n30b.jpg` (descartada: el sol tenía forma de corazón), `src/n30c.jpg` (elegida: dragón de luz en arco sobre el sol, constelaciones de árbol, faro y carrusel, y río, puente y torre de reloj).


---

## 10. Segunda saga: «Más allá del alba» (capítulos 7–12, niveles 31–60) — añadido a mano 21-oct-2026

**Arco.** Tras el amanecer del nivel 30 el mundo recordado está a salvo, pero el haz del faro entre nubes (35) revela tierras que nadie recuerda. Lumi descubre que las sombras eran solo el síntoma: en el fondo del mundo duerme **el Olvido**, un mar sin forma que se traga lo que nadie nombra. La saga repite la progresión luz → oscuridad → clímax a mayor escala: cielo (7) → mar (8) → desierto de ecos (9) → invierno silente (10) → abismo del Olvido (11) → Lumi se convierte en constelación y guía (12). El juego sigue abierto: la saga no cierra el mundo, lo amplía.

**Doble formato (nuevo desde el 31).** Cada fuente 1280×720 se compone para funcionar entera en horizontal (TV, `fondos_tv/`, 2560×1440) **y** con una franja central de 540×720 fuerte para vertical (`fondos/`, 1536×2048). La chispa y el motivo van en el 40 % central; los laterales deben tener interés propio (islas, costas, arquitectura), nunca relleno vacío. Script: `procesar_dual.py NN:x`.

**Plantilla de prompt (cap. 7–12).** Cabecera fija:

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados.
```

Cola fija:

```
Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

El prompt exacto de cada nivel = cabecera + bloque de escena + cola.


### Capítulo 7 — Las Islas del Cielo

*Paleta y clima:* Mañana a atardecer rosado. Aire, altura, maravilla. Celeste #8FD3F4, turquesa #5EC8D8, lavanda #B9A7E8, verde prado #6FBF73, blanco nube #FFF8E7; cierra en rosa #F2A7C3 / añil #3B3F8F.


#### Nivel 31 — El horizonte que nadie dibujó

- **Recuerdo (texto propuesto para el juego):** «Más allá del alba, el mundo seguía.»
- **Escena:** Mirador de piedra con flores azules ante un mar de nubes con decenas de islas flotantes y cascadas.
- **Chispa de Lumi:** Delante de la isla mayor (~40 % desde arriba), con estela fina hacia las islas.
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Mañana luminosa después del gran amanecer. De abajo arriba en la franja central: en primer plano el borde de un acantilado cubierto de hierba y flores silvestres azules y blancas con una piedra antigua con forma de mirador; en el plano medio un mar de nubes blancas y doradas; sobre él flotan decenas de islas de roca con bosques, cascadas que caen al vacío, arcos naturales y raíces colgantes, cada vez más lejanas y azuladas hacia los lados; en el centro de la imagen, hacia el 40 % desde arriba, delante de la isla mayor, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, dejando una estela fina que señala el camino hacia las islas; arriba cielo celeste claro con nubes altas. Paleta: celeste #8FD3F4, blanco nube #FFF8E7, verde prado #6FBF73, lavanda #B9A7E8, oro #FFC94A, luz #FFE94A. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 32 — Los jardines colgantes

- **Recuerdo (texto propuesto para el juego):** «Hay recuerdos que caen como agua.»
- **Escena:** Isla-jardín escalonada con cascadas, glicinias y estanque en primer plano.
- **Chispa de Lumi:** Entre dos cascadas en el corazón de la isla (~40 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Jardines colgantes en el cielo, media mañana. De abajo arriba en la franja central: en primer plano una terraza de piedra blanca cubierta de glicinias lilas y helechos con un estanque redondo que refleja el cielo; en el plano medio una isla flotante enorme con jardines escalonados, arcos de piedra y cascadas que caen desde varios niveles convirtiéndose en bruma y arcoíris pálidos; puentes colgantes de madera unen islas más pequeñas a los lados; entre dos cascadas, en el centro de la imagen hacia el 40 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, iluminando la bruma; arriba cielo turquesa con nubes de algodón. Paleta: turquesa #5EC8D8, glicinia #B48FE0, verde jade #4FAF8A, blanco piedra #F2EEE4, oro #FFC94A, luz #FFE94A. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 33 — El puerto de las aeronaves

- **Recuerdo (texto propuesto para el juego):** «Alguien zarpó un día y no volvió a mirar atrás.»
- **Escena:** Muelles de madera, ciudad de tejas azules colgada de una isla, aeronaves con aletas; la nave grande zarpa.
- **Chispa de Lumi:** Sobre la vela mayor (~30 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Puerto de aeronaves de madera en una ciudad suspendida, mediodía. De abajo arriba en la franja central: en primer plano muelles de madera con cuerdas, barriles, faroles apagados y velas plegadas; en el plano medio una ciudad de casas de tejas azules y torres colgada del borde de una isla flotante, con grúas y pasarelas; varias aeronaves con cascos de madera, velas blancas y aletas como de pez flotan amarradas, y una gran nave con velas desplegadas zarpa en el centro; sobre la vela mayor, en el centro de la imagen hacia el 35 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado; arriba cielo azul intenso con gaviotas y nubes. Paleta: azul cielo #6BB8F0, azul teja #3E6FB0, madera #8A6A4F, blanco vela #FFF8E7, verde #6FBF73, luz #FFE94A. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 34 — La biblioteca del cielo

- **Recuerdo (texto propuesto para el juego):** «Cada página en blanco espera una historia.»
- **Escena:** Árbol colosal cuyo tronco es una biblioteca en espiral; bandadas de páginas en blanco.
- **Chispa de Lumi:** En la copa, con las páginas girando alrededor (~25 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. La biblioteca del cielo, primera tarde. De abajo arriba en la franja central: en primer plano raíces enormes que se convierten en estanterías de madera tallada con libros de lomos lisos sin letras; en el centro un árbol colosal cuyo tronco hueco es una biblioteca en espiral con escaleras, balcones y ventanas redondas, creciendo sobre una isla flotante; cientos de hojas de papel en blanco vuelan alrededor del árbol como bandadas de pájaros; en el centro de la imagen hacia el 40 % desde arriba, en la copa del árbol, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, y las hojas de papel giran a su alrededor; arriba cielo ámbar pálido y lavanda con nubes. Paleta: lavanda #B9A7E8, verde musgo #5E8C61, madera #7A5A44, pergamino #F3E9D2, oro #FFC94A, luz #FFE94A. Las páginas están totalmente en blanco. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 35 — El faro entre las nubes

- **Recuerdo (texto propuesto para el juego):** «Desde aquí se ve lo que aún falta por recordar.»
- **Escena:** Faro de cristal blanco en la isla más alta, escalera dorada; el haz revela una costa violeta lejana (gancho del cap. 8).
- **Chispa de Lumi:** En la linterna del faro (~20 %), haz hacia la derecha (v2).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. El faro entre las nubes, atardecer rosado y violeta. De abajo arriba en la franja central: en primer plano una escalera de piedra blanca en espiral con barandas de bronce y nubes que la cruzan; en el centro un faro altísimo de cristal y piedra clara sobre la isla más alta de todas, atravesando el cuadro; en su linterna, en el centro de la imagen hacia el 30 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo blanco y un haz de luz que barre el cielo hacia la derecha; a lo lejos, en el horizonte, bajo el haz, se adivina una costa oscura y misteriosa de niebla violeta y agua, la próxima tierra por recordar; islas flotantes en silueta rosada a los lados; arriba cielo rosa, malva y añil con las primeras estrellas. Paleta: rosa #F2A7C3, malva #9B6FB8, añil #3B3F8F, blanco #FFF8E7, cian #7FD8F0, luz #FFE94A. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 8 — El Archipiélago de las Mareas

*Paleta y clima:* Tarde marina a noche bioluminiscente. Aguamarina #3FB7B0, azul profundo #1E4E8C, coral rosado #E97A9A (nunca naranja), perla #F4F1EA, cian bioluminiscente #7FF0E0.


#### Nivel 36 — La costa de la niebla violeta

- **Recuerdo (texto propuesto para el juego):** «El mar guarda lo que la tierra olvida.»
- **Escena:** Playa de arena clara con arcos de roca y ruinas de un templo marino medio sumergido bajo niebla violeta.
- **Chispa de Lumi:** Sobre el arco central reflejada en el agua (~35 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Costa de la niebla violeta, tarde serena. De abajo arriba en la franja central: en primer plano arena clara húmeda con conchas, charcas que reflejan el cielo y espuma; en el plano medio un templo marino de piedra pálida medio sumergido con columnas y un gran arco de roca natural en el centro, envuelto en niebla violeta; a los lados acantilados con ruinas y arcos menores que se pierden en la niebla; en el centro de la imagen, bajo el arco y hacia el 35 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, reflejada en el agua; arriba cielo lila y perla con nubes suaves. Paleta: aguamarina #3FB7B0, azul profundo #1E4E8C, coral rosado #E97A9A, perla #F4F1EA, cian bioluminiscente #7FF0E0, luz #FFE94A, sin naranja. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 37 — La ciudad de las conchas

- **Recuerdo (texto propuesto para el juego):** «Cada concha repite una voz lejana.»
- **Escena:** Ciudad construida con conchas gigantes nacaradas sobre pilotes, escaleras de nácar, mareas entre casas.
- **Chispa de Lumi:** En lo alto de la espiral de la concha mayor (~30 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada, motivo principal en la franja vertical central. Ciudad de las conchas sobre el mar turquesa, tarde dorada. En primer plano escaleras de nácar y pasarelas de madera sobre pilotes, redes y farolillos marinos apagados. En el centro una gran concha nacarada en espiral, baja y ancha, como una cúpula; en su enorme ventana redonda central, exactamente en el centro de la imagen, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, haciendo irisar el nácar alrededor. La mitad superior de la imagen es cielo aguamarina abierto con nubes rosadas, sin torres ni agujas. A los lados casas-concha más pequeñas sobre el mar. Paleta: aguamarina #3FB7B0, azul profundo #1E4E8C, coral rosado #E97A9A, perla #F4F1EA, cian #7FF0E0, sin naranja. Sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 38 — El jardín de coral

- **Recuerdo (texto propuesto para el juego):** «Bajo el agua, los colores no se apagan.»
- **Escena:** Vista semisumergida: arriba olas al sol, abajo bosque de coral rosa y cian con peces-farolillo.
- **Chispa de Lumi:** Justo en la línea del agua, partiendo la superficie (~40 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Vista partida por la línea del agua, mitad sobre la superficie y mitad bajo el mar. Arriba, en la mitad superior, olas suaves bajo un cielo claro con nubes; justo en la línea del agua, en el centro de la imagen hacia el 40 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, rompiendo la superficie con anillos de luz y rayos que bajan al fondo; abajo un bosque de coral rosado y cian, abanicos de mar, anémonas y peces-farolillo luminosos que suben hacia la chispa, y ruinas de columnas cubiertas de coral en el fondo; rayos de luz volumétrica bajo el agua. Paleta: aguamarina #3FB7B0, azul profundo #1E4E8C, coral rosado #E97A9A, perla #F4F1EA, cian bioluminiscente #7FF0E0, luz #FFE94A, sin naranja. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 39 — La ballena de las estrellas

- **Recuerdo (texto propuesto para el juego):** «Algunas canciones duran mil años.»
- **Escena:** Ballena colosal benévola cubierta de constelaciones nada bajo un cielo nocturno sobre mar en calma.
- **Chispa de Lumi:** Sobre el lomo de la ballena, guiándola (~35 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Noche en calma sobre el océano. De abajo arriba en la franja central: en primer plano el mar oscuro y liso con reflejos de estrellas y estelas cian bioluminiscentes; en el plano medio una ballena colosal y benévola emerge suavemente, su piel azul profundo cubierta de constelaciones y puntos luminosos cian, con agua cayendo de su lomo en cascadas brillantes; sobre su lomo, en el centro de la imagen hacia el 35 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, guiándola; arriba un cielo estrellado inmenso con la Vía Láctea y una aurora cian tenue. Paleta: aguamarina #3FB7B0, azul profundo #1E4E8C, coral rosado #E97A9A, perla #F4F1EA, cian bioluminiscente #7FF0E0, luz #FFE94A, sin naranja. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

#### Nivel 40 — El remolino de la marea negra

- **Recuerdo (texto propuesto para el juego):** «Ahí abajo, algo respira.»
- **Escena:** Gran remolino de agua oscura con restos de barcos y ruinas girando; tentáculos de sombra sin rostro; primer aviso del Olvido.
- **Chispa de Lumi:** En el ojo del remolino, resistiendo (~40 %).
- **Prompt exacto (usado):**

```
Pintura digital original de fantasía épica, ilustración pictórica con pinceladas visibles de óleo y gouache, luz volumétrica, detalle muy rico. Composición panorámica 16:9 completa y equilibrada que funciona entera en horizontal, con el motivo principal y todo lo esencial en la franja vertical central (el 40 % central del ancho), detalle rico de arriba abajo en esa franja, y el paisaje extendiéndose con interés hacia ambos lados. Tormenta en alta mar, crepúsculo amenazante pero sin gore. De abajo arriba en la franja central: en primer plano olas enormes con espuma y restos de barcos de madera; en el plano medio un remolino gigantesco de agua oscura índigo que gira hacia abajo arrastrando mástiles, columnas y ruinas; de él surgen tentáculos de sombra sin rostro hechos de humo violeta; en el ojo del remolino, en el centro de la imagen hacia el 40 % desde arriba, brilla la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado, grande, resistiendo, y su halo abre un círculo de agua turquesa iluminada; arriba nubes de tormenta violeta y relámpagos cian. Paleta: aguamarina #3FB7B0, azul profundo #1E4E8C, coral rosado #E97A9A, perla #F4F1EA, cian bioluminiscente #7FF0E0, luz #FFE94A, sin naranja. Brillos que revelan texturas en todo el cuadro, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin runas, sin firmas, sin marcas de agua, nada fotográfico.
```

### Capítulo 9 — Los Desiertos del Eco

*Paleta y clima:* Crepúsculo largo. Arena rosa #E8B8C8, lila #A88BC9, marfil #F2E6D0, cristal turquesa #6ECFD0, ocre suave #CDB27A (sin naranja dominante).


#### Nivel 41 — Las dunas que cantan

- **Recuerdo (texto propuesto para el juego):** «El viento repite lo último que oyó.»
- **Escena:** Mar de dunas rosas y lilas con arcos de cristal que vibran; caravana de linternas abandonada.
- **Chispa de Lumi:** Sobre la cresta de la duna mayor (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Mar de dunas rosas y lilas con arcos de cristal que vibran; caravana de linternas abandonada. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: sobre la cresta de la duna mayor (~35 %). Paleta del capítulo 9.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 42 — La ciudad de los relojes de arena

- **Recuerdo (texto propuesto para el juego):** «Aquí el tiempo se olvidó de caer.»
- **Escena:** Ciudad de torres-reloj de arena gigantes con la arena detenida en el aire.
- **Chispa de Lumi:** Dentro del reloj central, haciendo caer el primer grano (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Ciudad de torres-reloj de arena gigantes con la arena detenida en el aire. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: dentro del reloj central, haciendo caer el primer grano (~35 %). Paleta del capítulo 9.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 43 — El oasis espejo

- **Recuerdo (texto propuesto para el juego):** «El agua recuerda el cielo que tuvo.»
- **Escena:** Oasis circular perfecto que refleja un cielo distinto (estrellado de día), palmeras de cristal.
- **Chispa de Lumi:** En el centro del reflejo y del cielo a la vez (~40 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Oasis circular perfecto que refleja un cielo distinto (estrellado de día), palmeras de cristal. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en el centro del reflejo y del cielo a la vez (~40 %). Paleta del capítulo 9.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 44 — Los colosos de piedra

- **Recuerdo (texto propuesto para el juego):** «Fueron guardianes antes de ser polvo.»
- **Escena:** Estatuas sin rostro, colosales, semienterradas, sosteniendo una puerta de piedra en ruinas.
- **Chispa de Lumi:** Entre las manos alzadas del coloso central (~30 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Estatuas sin rostro, colosales, semienterradas, sosteniendo una puerta de piedra en ruinas. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: entre las manos alzadas del coloso central (~30 %). Paleta del capítulo 9.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 45 — La tormenta de cristal

- **Recuerdo (texto propuesto para el juego):** «Cada grano de arena era un nombre.»
- **Escena:** Tormenta de arena con esquirlas de cristal girando alrededor de una pirámide escalonada lila; noche cae.
- **Chispa de Lumi:** En la cima de la pirámide, abriendo un ojo de calma (~30 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Tormenta de arena con esquirlas de cristal girando alrededor de una pirámide escalonada lila; noche cae. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en la cima de la pirámide, abriendo un ojo de calma (~30 %). Paleta del capítulo 9.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

### Capítulo 10 — El Invierno Silente

*Paleta y clima:* Noche polar. Hielo #CDE8F5, azul glaciar #4A7FB5, añil #23285E, aurora verde-cian #6FF0C0 y magenta #C86FE0, blanco nieve #FBFBFF.


#### Nivel 46 — El bosque de escarcha

- **Recuerdo (texto propuesto para el juego):** «El frío conserva lo que nadie toca.»
- **Escena:** Bosque de pinos nevados con escarcha de cristal y huellas de animales del bosque bajo aurora.
- **Chispa de Lumi:** Entre las copas, encendiendo la escarcha (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Bosque de pinos nevados con escarcha de cristal y huellas de animales del bosque bajo aurora. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: entre las copas, encendiendo la escarcha (~35 %). Paleta del capítulo 10.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 47 — El palacio de hielo dormido

- **Recuerdo (texto propuesto para el juego):** «Una música quedó congelada en el aire.»
- **Escena:** Palacio de hielo con cúpulas y órgano de carámbanos; notas de luz congeladas en el aire.
- **Chispa de Lumi:** Sobre la cúpula mayor (~30 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Palacio de hielo con cúpulas y órgano de carámbanos; notas de luz congeladas en el aire. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: sobre la cúpula mayor (~30 %). Paleta del capítulo 10.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 48 — El lago de las campanas

- **Recuerdo (texto propuesto para el juego):** «Bajo el hielo, las campanas aún esperan.»
- **Escena:** Lago helado transparente con campanas de bronce atrapadas bajo el hielo y un campanario hundido.
- **Chispa de Lumi:** En la grieta del hielo sobre la campana mayor (~45 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Lago helado transparente con campanas de bronce atrapadas bajo el hielo y un campanario hundido. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en la grieta del hielo sobre la campana mayor (~45 %). Paleta del capítulo 10.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 49 — El tren de los lobos de luz

- **Recuerdo (texto propuesto para el juego):** «No todos los que viajan de noche están solos.»
- **Escena:** Viaducto nevado entre montañas; manada de lobos de luz cian corre junto a un tren antiguo apagado.
- **Chispa de Lumi:** Delante de la manada, guiándola (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Viaducto nevado entre montañas; manada de lobos de luz cian corre junto a un tren antiguo apagado. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: delante de la manada, guiándola (~35 %). Paleta del capítulo 10.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 50 — La puerta del norte

- **Recuerdo (texto propuesto para el juego):** «Más allá, el mundo deja de tener nombre.»
- **Escena:** Puerta colosal de hielo negro en un glaciar; tras ella, una oscuridad sin forma que absorbe la aurora.
- **Chispa de Lumi:** Ante la puerta, como única luz cálida (~40 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Puerta colosal de hielo negro en un glaciar; tras ella, una oscuridad sin forma que absorbe la aurora. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: ante la puerta, como única luz cálida (~40 %). Paleta del capítulo 10.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

### Capítulo 11 — El Abismo del Olvido

*Paleta y clima:* Oscuridad máxima de la saga sin negros planos. Obsidiana #0B0A1F, índigo #1C1A4A, violeta #3B1E6E, gris niebla #6B6880, plata #C9CCE0; el oro solo en la chispa.


#### Nivel 51 — La escalera que baja al olvido

- **Recuerdo (texto propuesto para el juego):** «Nadie recuerda quién la construyó.»
- **Escena:** Escalera de piedra infinita que desciende entre fragmentos flotantes de lugares olvidados (casas, árboles, faroles).
- **Chispa de Lumi:** Bajando por el centro, iluminando los peldaños (~45 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Escalera de piedra infinita que desciende entre fragmentos flotantes de lugares olvidados (casas, árboles, faroles). De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: bajando por el centro, iluminando los peldaños (~45 %). Paleta del capítulo 11.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 52 — El mar sin reflejo

- **Recuerdo (texto propuesto para el juego):** «Aquí ni el agua recuerda.»
- **Escena:** Océano gris inmóvil que no refleja nada; islas de objetos sin color; cielo sin estrellas.
- **Chispa de Lumi:** Sobre el mar, su reflejo es lo único que vuelve (~40 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Océano gris inmóvil que no refleja nada; islas de objetos sin color; cielo sin estrellas. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: sobre el mar, su reflejo es lo único que vuelve (~40 %). Paleta del capítulo 11.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 53 — Las raíces del mundo

- **Recuerdo (texto propuesto para el juego):** «Todo lo que crece tiene un comienzo.»
- **Escena:** Raíces colosales de un árbol del mundo atravesando cavernas, algunas grises y secas, otras con savia de luz.
- **Chispa de Lumi:** En la raíz que vuelve a latir (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Raíces colosales de un árbol del mundo atravesando cavernas, algunas grises y secas, otras con savia de luz. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en la raíz que vuelve a latir (~35 %). Paleta del capítulo 11.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 54 — La ciudad que nunca fue

- **Recuerdo (texto propuesto para el juego):** «Hay sueños que nadie llegó a soñar.»
- **Escena:** Ciudad imposible en negativo, arquitectura a medio dibujar, escaleras al revés, sin color.
- **Chispa de Lumi:** En la torre central, coloreando lo que toca (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Ciudad imposible en negativo, arquitectura a medio dibujar, escaleras al revés, sin color. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en la torre central, coloreando lo que toca (~35 %). Paleta del capítulo 11.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 55 — El corazón del Olvido

- **Recuerdo (texto propuesto para el juego):** «Incluso el olvido teme a una luz pequeña.»
- **Escena:** Vórtice colosal de niebla sin forma con miles de recuerdos apagados girando; un gran ojo de vacío sin rostro.
- **Chispa de Lumi:** Frente al vórtice, estrella pequeña pero cegadora (~40 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Vórtice colosal de niebla sin forma con miles de recuerdos apagados girando; un gran ojo de vacío sin rostro. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: frente al vórtice, estrella pequeña pero cegadora (~40 %). Paleta del capítulo 11.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

### Capítulo 12 — La Constelación de Lumi

*Paleta y clima:* Clímax y renacimiento cósmico. Añil #23285E → violeta #3B1E6E → oro #FFC94A → blanco alba #FFF8E7, cian estelar #7FD8F0, verdes vivos al final.


#### Nivel 56 — Los recuerdos despiertan

- **Recuerdo (texto propuesto para el juego):** «Uno a uno, vuelven a tener nombre.»
- **Escena:** Los recuerdos apagados del Olvido se encienden como farolillos y ascienden en ríos de luz.
- **Chispa de Lumi:** En el centro del río de farolillos (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Los recuerdos apagados del Olvido se encienden como farolillos y ascienden en ríos de luz. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en el centro del río de farolillos (~35 %). Paleta del capítulo 12.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 57 — El puente de las constelaciones

- **Recuerdo (texto propuesto para el juego):** «Lo que une dos mundos es un camino de luz.»
- **Escena:** Puente de estrellas entre el abismo y el cielo; las islas, el mar, el desierto y el invierno visibles abajo.
- **Chispa de Lumi:** En el arco del puente (~30 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Puente de estrellas entre el abismo y el cielo; las islas, el mar, el desierto y el invierno visibles abajo. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en el arco del puente (~30 %). Paleta del capítulo 12.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 58 — El regreso del dragón de luz

- **Recuerdo (texto propuesto para el juego):** «Nunca volaste sola.»
- **Escena:** El dragón de luz del nivel 28 vuelve más grande, con las criaturas de luz de la saga (ballena, lobos) a su lado.
- **Chispa de Lumi:** En la frente del dragón (~35 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «El dragón de luz del nivel 28 vuelve más grande, con las criaturas de luz de la saga (ballena, lobos) a su lado. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: en la frente del dragón (~35 %). Paleta del capítulo 12.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 59 — La noche más larga

- **Recuerdo (texto propuesto para el juego):** «Una última sombra antes del alba.»
- **Escena:** Batalla cósmica: el Olvido se alza como marea negra contra una muralla de constelaciones.
- **Chispa de Lumi:** Donde chocan luz y sombra, estrella cegadora (~40 %).
- **Bloque de escena para el prompt (cabecera + esto + cola):** «Batalla cósmica: el Olvido se alza como marea negra contra una muralla de constelaciones. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: donde chocan luz y sombra, estrella cegadora (~40 %). Paleta del capítulo 12.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

#### Nivel 60 — Una estrella nueva

- **Recuerdo (texto propuesto para el juego):** «Ahora brillas para quien venga después.»
- **Escena:** El cielo se recompone; Lumi se convierte en una estrella nueva sobre todos los mundos reunidos al amanecer, con un camino que sigue hacia horizontes por descubrir.
- **Chispa de Lumi:** Estrella nueva en el cenit (~30 %) con rayos sobre el paisaje.
- **Bloque de escena para el prompt (cabecera + esto + cola):** «El cielo se recompone; Lumi se convierte en una estrella nueva sobre todos los mundos reunidos al amanecer, con un camino que sigue hacia horizontes por descubrir. De abajo arriba en la franja central, con primer plano detallado, plano medio con el motivo y cielo arriba; la chispa de luz amarillo limón dorado #FFE94A con núcleo casi blanco y halo dorado: estrella nueva en el cenit (~30 %) con rayos sobre el paisaje. Paleta del capítulo 12.» (Se redactará en detalle antes de pintar el lote, como en 31–35.)

### Notas de producción — Capítulo 7 (21-oct-2026)

- Doble formato con `procesar_dual.py`: vertical (ventana 540×720 → x4plus → 1536×2048) y TV (1280×720 completo → x4plus → 2560×1440), PNG + WebP q85. Ventanas: 31 x=360 · 32 x=375 · 33 x=360 · 34 x=380 · 35 x=375. Todas variante A. Fuentes en `src/n31a..n35a.jpg`.
- Incidencia: ImageMagick y `mesa-vulkan-drivers` ya no estaban en la caja. El primer pase cayó a Lanczos; se reinstalaron los paquetes y se rehízo todo con Real-ESRGAN.
- Aviso: en el 35 la linterna del faro queda a ~8 % del borde superior en vertical, por debajo de la regla del 15 %. Si el HUD la tapa, hay que regenerarlo con el faro más bajo.

- **Nivel 35 v2 (21-oct):** se regeneró con el faro más bajo para cumplir la regla del 15 %; la linterna queda a ~20 %. Ventana x=475. Fuente: `src/n35b.jpg`. La v1 está en `descartes/nivel35_v1_faro_alto*.png`. Prompt: el mismo de la v1, con «un faro … más bajo y robusto, cuya linterna queda … hacia el 30 % desde arriba, con un amplio cielo estrellado por encima».

### Notas de producción — Capítulo 8 (21-oct-2026)

- Método dual con Real-ESRGAN x4plus verificado. Ventanas: 36 x=400 · 37 x=375 (variante C) · 38 x=375 · 39 x=385 · 40 x=380.
- 37: en la A (`src/n37a.jpg`) y la B (`src/n37b.jpg`) la chispa quedaba en la punta de la aguja, a ~8 %. En la C se pasó a la ventana de una concha-cúpula. Chispa en vertical: 36 ~55 % · 37 ~43 % · 38 ~27 % · 39 ~42 % · 40 ~60 %.

### REGLA DE LUZ — capítulos 10–12 (feedback de George, 21-oct-2026: «se repite esa luz dorada demasiado»)
- Nada de resplandor ni halo dorado central, ni cielos dorados.
- La luz principal viene de otra fuente y color: aurora verde/turquesa, luna plateada, hielo azul, bioluminiscencia.
- La única luz amarilla es la chispa de Lumi (#FFE94A), pequeña y nítida.
- Todo prompt incluye «No golden glow, no warm sunset light, sin resplandor dorado, sin cielo dorado».

### Capítulo 9 — ventanas usadas
41 x=385 (variante B; A en src/n41a.jpg) · 42 x=360 · 43 x=385 · 44 x=380 · 45 x=380. Cabecera/cola estándar del cap. 7-8 con paleta arena rosa #E8B8C8, lila #A88BC9, marfil #F2E6D0, turquesa #6ECFD0.

### Capítulo 10 — El Invierno Silente (46–50)
Paleta: hielo #CDE8F5, azul glaciar #4A7FB5, añil #23285E, aurora #6FF0C0, magenta #C86FE0, cian #7FD8F0, plata #C9CCE0.
- 46 El bosque de escarcha — «El frío conserva lo que nadie toca.» Aurora verde y luna. x=380
- 47 El palacio de hielo dormido — «Una música quedó congelada en el aire.» Luna plateada, hielo azul, notas de luz congeladas. x=380
- 48 El lago de las campanas — «Bajo el hielo, las campanas aún esperan.» Aurora y bioluminiscencia. x=375
- 49 El tren de los lobos de luz — «No todos los que viajan de noche están solos.» Lobos cian y luna. x=640
- 50 La puerta del norte — «Más allá, el mundo deja de tener nombre.» Aurora absorbida por la puerta. x=400

### Prompts exactos usados — Capítulo 11 «El Abismo del Olvido» (22-oct-2026, REGLA DE LUZ aplicada)
Cabecera: «Pintura digital original de fantasía épica oscura, ilustración pictórica con pinceladas visibles de óleo y gouache, detalle muy rico. Composición panorámica 16:9 completa y equilibrada, motivo principal en la franja vertical central.» (En 53 y 55 se añade «, escala colosal» tras «detalle muy rico»; en 55 también «, amenazante sin gore».)
Cola común: «No golden glow, no warm sunset light, sin resplandor dorado, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.» (En 51 la cola añade «sin cielo dorado» y «sin gore».)
- 51: «La escalera que baja al olvido: una escalera de piedra gris infinita desciende en espiral por el centro hacia un abismo de niebla índigo; a su alrededor flotan fragmentos de lugares olvidados sin color: casas, árboles, farolas, un columpio, una barca, todos grises y desvaídos. La luz principal es un resplandor violeta y cian frío que sube desde el fondo y la bioluminiscencia azul de musgos en los peldaños. Sobre los peldaños centrales, en el centro de la imagen a media altura, una chispa amarilla limón #FFE94A pequeña y nítida que colorea levemente la piedra que toca. Oscuro pero legible. Paleta: obsidiana #0B0A1F, índigo #1C1A4A, violeta #3B1E6E, gris niebla #6B6880, plata #C9CCE0, cian #7FD8F0.»
- 52 (variante B; la A era pobre y está en descartes/n52_descarte_pobre.jpg): «El mar sin reflejo: en primer plano una orilla de guijarros plateados con objetos olvidados medio hundidos (un reloj de pared sin agujas, una muñeca de trapo sin cara, una bicicleta, farolillos de papel grises); el océano gris plata inmóvil como vidrio mate no refleja nada; en el plano medio una isla alta formada por un montón de muebles, barcas y casas desvaídas, sin color, con un viejo faro gris apagado en la cima; medusas gigantes translúcidas de bioluminiscencia violeta y cian flotan en el aire sobre el mar, iluminando la niebla. Sobre la cima de la isla, en el centro de la imagen a media altura, una chispa amarilla limón #FFE94A pequeña y nítida, y bajo ella, en el agua, su reflejo es el único reflejo de todo el mar. Cielo índigo con niebla violeta. Paleta: obsidiana, índigo, violeta, gris niebla, plata, cian.»
- 53: «Las raíces del mundo: caverna inmensa atravesada por raíces colosales de un árbol del mundo; la mayoría están grises, secas y agrietadas, pero la raíz central vuelve a latir con savia bioluminiscente cian y verde turquesa que corre por sus vetas; hongos luminosos azules y esporas flotantes. La luz principal es esa bioluminiscencia cian y verde. Sobre la raíz central, en el centro de la imagen a media altura, una chispa amarilla limón #FFE94A pequeña y nítida. Oscuro pero legible. Paleta: obsidiana, índigo, violeta, gris niebla, cian #7FD8F0, turquesa #6FF0C0.»
- 54: «La ciudad que nunca fue: ciudad imposible y surrealista a medio dibujar, arquitectura en tonos grises y violetas con líneas de boceto, escaleras al revés, puentes que acaban en el aire, torres que cuelgan del cielo; en la torre central, alrededor de una chispa amarilla limón #FFE94A pequeña y nítida situada a media altura en el centro de la imagen, la piedra empieza a tomar color en un círculo pequeño de tonos cian y lavanda. La luz principal es una luz lunar violeta y plata difusa. Paleta: índigo, violeta, gris niebla, plata, cian, lavanda #B9A7E8.»
- 55: «El corazón del Olvido: un vórtice colosal de niebla violeta e índigo gira en el centro; en él giran miles de esferas de recuerdos apagadas, grises; en su centro un gran vacío circular sin rostro, como un ojo sin pupila; criaturas de sombra sin rostro hechas de humo se enroscan a los lados. La luz principal son relámpagos cian fríos y brasas frías azul-violeta en los bordes del vórtice. Frente al vórtice, en el centro de la imagen a media altura, una chispa amarilla limón #FFE94A pequeña pero muy nítida y desafiante. Oscuro pero legible. Paleta: obsidiana, índigo, violeta, gris niebla, cian.»
- Ventanas: 51 x=370 · 52 x=455 · 53 x=385 · 54 x=380 · 55 x=380. Chispa en vertical: ~50 % · ~30 % · ~52 % · ~45 % · ~55 %.
- Zonas negras (luma < 12): 53 tenía 6,7 % y 55 3,5 %. A los dos se les levantaron las sombras en la fuente con u+0,06·(1−u)^4, antes del procesado dual. Los originales están en descartes/nivelNN_raw_sin_levantar.jpg.
- 52: en la versión TV, el reloj de la orilla izquierda tiene marcas horarias pintadas, que quedan fuera del recorte vertical.

### Prompts exactos usados — Capítulo 12 «La Constelación de Lumi» (22-oct-2026, REGLA DE LUZ aplicada; todas variante A)
Cabecera: «Pintura digital original de fantasía épica y legendaria, ilustración pictórica con pinceladas visibles de óleo y gouache, detalle muy rico, escala colosal. Composición panorámica 16:9 completa y equilibrada, motivo principal en la franja vertical central.» (En 59 se añade «, épico sin gore» y en 60 «, triunfal», ambos tras «escala colosal».)
Cola: «No golden glow, no warm sunset light, sin resplandor dorado, sin cielo dorado, sin zonas negras planas. Sin personas, sin rostros, sin texto, sin letras, sin firmas, sin marcas de agua, nada fotográfico.» (En 58 añade «sin cuerpo dorado». En 60 «sin amanecer dorado».)
- 56 Los recuerdos despiertan: «Desde un abismo de niebla índigo, miles de farolillos-recuerdo se encienden en colores fríos y variados (cian, blanco plateado, lavanda, verde aurora, rosa pálido) y ascienden en ríos de luz serpenteantes hacia un cielo estrellado; dentro de los farolillos se adivinan siluetas de árboles, faros, barcos y casas. En primer plano un saliente de roca con flores azules que vuelven a brotar. En el centro del río de farolillos, a media altura de la imagen, una chispa amarilla limón #FFE94A pequeña y nítida que los guía. Paleta: añil #23285E, violeta #3B1E6E, cian #7FD8F0, plata #C9CCE0, aurora #6FF0C0, lavanda #B9A7E8.»
- 57 El puente de las constelaciones: «Un inmenso puente en arco hecho de estrellas blancas y cian une el abismo oscuro abajo con el cielo; bajo el puente, en un panorama, se ven los mundos de la saga: islas flotantes con cascadas, un archipiélago con una ballena de estrellas, dunas lilas con arcos de cristal y montañas nevadas con aurora verde. En la cima del arco del puente, en el centro de la imagen hacia el 35 % desde arriba, una chispa amarilla limón #FFE94A pequeña y nítida. Cielo profundo con nebulosas violeta y cian y auroras multicolor. Paleta: añil, violeta, cian, plata, aurora, rosa #F2A7C3.»
- 58 El regreso del dragón de luz: «Un dragón inmenso y benévolo hecho de luz blanca plateada y cian, formado por fragmentos luminosos (faroles, hojas, engranajes, estrellas), serpentea en espiral por un cielo nocturno; a su lado vuelan una ballena de estrellas y una manada de lobos de luz cian. Abajo un mar de nubes plateadas y picos nevados. En la frente del dragón, en el centro de la imagen hacia el 35 % desde arriba, una chispa amarilla limón #FFE94A pequeña y nítida. Cielo con auroras multicolor verde, violeta y rosa y Vía Láctea. Paleta: añil, violeta, cian, plata, aurora, magenta #C86FE0.»
- 59 La noche más larga: «Batalla cósmica; desde abajo se alza una marea colosal de sombra negra violácea sin rostro, hecha de humo y niebla, contra una muralla de constelaciones luminosas blancas y cian que se extiende por todo el cielo; en la muralla brillan figuras de estrellas con forma de árbol, faro, ballena, lobo y dragón. Relámpagos cian y violeta. En el punto donde chocan luz y sombra, en el centro de la imagen a media altura, una chispa amarilla limón #FFE94A pequeña, muy nítida y desafiante, con un anillo de luz blanca plateada. Paleta: obsidiana #0B0A1F, añil, violeta, cian, plata.»
- 60 Una estrella nueva: «Antes del alba, todos los mundos reunidos bajo un cielo inmenso: en primer plano un prado de flores azules y blancas en una colina con un árbol joven; en el plano medio un valle con un río plateado, un faro, islas flotantes con cascadas a un lado y montañas nevadas al otro; un sendero de luz cian sale de la colina y se pierde hacia horizontes lejanos por descubrir. En el cielo, en el centro de la imagen hacia el 25 % desde arriba, una estrella nueva brillante blanca-amarilla nítida #FFE94A con rayos finos en cruz, la más brillante del cielo pero sin bañar el paisaje; a su alrededor constelaciones de dragón, ballena, faro y árbol; auroras multicolor verde, violeta y rosa; el cielo es añil y violeta, frío y claro. Paleta: añil, violeta, cian, plata, aurora, rosa, verde vivo.» El final queda abierto: el sendero sigue hacia horizontes nuevos.
- Ventanas: 56 x=380 · 57 x=376 · 58 x=400 · 59 x=380 · 60 x=376. Chispa en vertical: ~56 % · ~21 % · ~16 % (en la frente del dragón, justo por encima del mínimo) · ~51 % · ~22 %.
- Zonas negras: 59 tenía 7,4 % y se le levantaron las sombras en la fuente (original en descartes/nivel59_raw_sin_levantar.jpg). El resto: 56 1,4 % · 57 0,1 % · 58 0 % · 60 0 %.
