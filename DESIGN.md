# DESIGN.md: God Forge

Sistema de diseño: **Astryx** (Meta, MIT), temas `@astryxdesign/theme-gothic` y `@astryxdesign/theme-neutral`, versión 0.7.35.

La app es una sola página HTML sin React. Usa los tokens de Astryx tal cual y copia en CSS las medidas de sus componentes. No importa los componentes de `@astryxdesign/core`.

## Temas

| Tema | Cuándo | Modo |
|---|---|---|
| Gothic | Por defecto | Solo oscuro |
| Neutral | Se elige en Índice > Tema | Claro u oscuro según el dispositivo |

- El tema activo vive en `<html data-astryx-theme="gothic|neutral">` y se guarda en `localStorage["astryx-theme"]`.
- Los componentes consumen solo tokens semánticos (`--color-*`, `--radius-*`, `--spacing-*`). Para sumar otro tema de Astryx alcanza con otro bloque de tokens.

## Color base (Gothic)

| Token | Valor | Uso |
|---|---|---|
| `--color-background-body` | `#101314` | Fondo |
| `--color-background-card` | `#191d20` | Tarjetas |
| `--color-background-popover` | `#24292d` | Hojas y diálogos |
| `--color-background-gray` | `#3e454b` | Etiquetas y piezas grises |
| `--color-text-primary` | `#e8f1f6` | Texto |
| `--color-text-secondary` | `#96a0ab` | Texto de apoyo |
| `--color-accent` / `--color-on-accent` | `#e8f1f6` / `#101314` | Acción principal, selección, turno activo |
| `--color-border` | `#e8f1f61a` | Bordes de tarjeta y divisores |
| `--color-border-control` | `#687279` | Bordes de campos |

El acento es claro, no de color. El color queda reservado para las categorías y los estados.

## Un color por módulo

| Módulo | Color de Astryx | Fondo / texto en Gothic |
|---|---|---|
| Sesiones | yellow | `#d3c490` / `#573f0b` |
| Jugadores | gray | `#3e454b` / `#e8f1f6` |
| Personajes | blue | `#a3b5d6` / `#1f2c54` |
| NPCs | red | `#c6a6a2` / `#4a2520` |
| Facciones | purple | `#b29bc4` / `#481b58` |
| Lugares | green | `#b3c79a` / `#244023` |
| Plot hooks | orange | `#d3b89a` / `#6e3812` |
| Misiones | pink | `#c89aab` / `#5c182f` |
| Objetos | teal | `#a3c2b6` / `#174a40` |
| Lore | cyan | `#a3c2cf` / `#204858` |

Cada módulo tiene una clase `h-<tipo>` que define tres variables: `--hb` (fondo), `--ht` (texto sobre ese fondo) y `--hl` (color de enlace sobre el fondo de la página).

El color aparece en la tarjeta del módulo, el ícono de cada ficha, la etiqueta de tipo, los enlaces y los íconos del menú. Un enlace a un NPC siempre es rojo y uno a un lugar siempre es verde.

## Estados (Badge)

| Clase | Color | Ejemplos |
|---|---|---|
| `f` | blue | Planeada, Disponible, Pista |
| `o` | green | Activa, Jugada, Aliado |
| `w` | yellow | Rumor, Oculto, Tensa, Botín |
| `d` | red | Muerto, Hostil, Fallida |
| `s` | purple | En juego, Decisión |
| sin clase | gray | Reserva, Inactivo, Retirado y el resto |

El estado siempre lleva su texto. El color solo no alcanza.

## Tipografía

| Rol | Gothic | Neutral |
|---|---|---|
| Texto y títulos de sección | Fustat | Figtree |
| Display | Jacquard 24 (gótica pixelada, reemplaza a Manufacturing Consent) | Figtree 600 |
| Reloj, horas, ronda | JetBrains Mono | Monoespaciada del sistema |

Escala de Gothic: 13, 16, 20, 25, 31, 39, 49 y 61 px.

- La letra gótica va solo en el logo y en el título de cada pantalla o ficha. Nunca en botones, listas ni textos largos.
- En vivo y dentro de las hojas los títulos van en Fustat, porque ahí hay que leer rápido.
- Mayúscula solo al principio. Nada de títulos enteros en mayúsculas.

## Medidas

- Espaciado: base de 4 px (`--spacing-1` = 4, `--spacing-2` = 8, `--spacing-3` = 12, `--spacing-4` = 16).
- Sin radios: `pixel.css` los pone en 0 y dibuja las esquinas en escalones de 2 px, en los dos temas.
- Altura de controles: 28, 32 y 36 px con mouse. Con pantalla táctil suben a 36, 44 y 44 px.
- Movimiento: 150 ms para respuesta, 350 ms para hojas, curva `cubic-bezier(.24,1,.4,1)`. Se apaga con `prefers-reduced-motion`.

## Componentes

| Componente de Astryx | En la app | Clase |
|---|---|---|
| Button primary | Una acción principal por zona: Jugar, Guardar, Anotar | `.b.go` |
| Button secondary | Editar, Dados, Siguiente turno | `.b` |
| Button ghost | Duplicar, Cancelar, Terminar | `.b.q` |
| Button destructive | Confirmar un borrado, sacar del combate | `.b.del` |
| Badge | Estado y tipo de ficha | `.tag` |
| Token | Enlace directo a otra ficha | `.chip.tok` |
| ToggleButton | Filtros, condiciones, tipo de nota | `.chip` |
| Card | Fichas, escenas, combatientes | `.card`, `.sc`, `.co` |
| SegmentedControl | Escenas, Notas, Combate, Fichas; selector de tema | `.seg` |
| ProgressBar | Puntos de golpe | `.mt` |
| SideNav | Menú en compu | `#side` |
| BottomSheet y Dialog | Vistazo a una ficha, dados, PG | `dialog` |
| Toast | Guardado, deshacer | `#toast` |

Puntos de golpe: verde arriba del 50 %, amarillo hasta el 50 %, rojo hasta el 25 %. El número siempre está al lado.

## Composiciones propias

No existen en Astryx. Usan sus tokens:

- Barra inferior del celular, con Crear en el centro.
- Fila de combate: iniciativa, nombre, PG y barra. El turno activo se invierte al color de acento.

## Pixel art

Cuatro familias, todas PNG con `image-rendering: pixelated` y a escala entera.

| Familia | Tamaño del dibujo | Escala | Dónde |
|---|---|---|---|
| Banner ilustrado | 480 × 160 | 2x, 3x en pantallas anchas | Arriba de cada módulo |
| Carta de tarot | 236 × 208 | 1x | Módulos en Mesa |
| Objeto suelto | 22 × 22 | 2x | Listas, Índice, Crear ficha |
| Portada | 480 × 150 | 2x | Mesa |

### Banners

| Módulo | Escena | Luz |
|---|---|---|
| Sesiones | Mesa de escriba con pergamino, tinta y pluma | Dos velas y luna |
| Jugadores | Mesa redonda de taberna, jarras, dados, chimenea | Fuego |
| Personajes | Armería: armadura, espadas, hacha, laúd, bastón mágico | Antorchas |
| NPCs | Mercado de noche sobre el agua | Faroles y luna |
| Facciones | Salón del trono con cuatro estandartes | Braseros y vitrales |
| Lugares | Costa con faro, pueblo y barcos | Atardecer |
| Plot hooks | Muelle con niebla y botella con mensaje | Un farol |
| Misiones | Tablón de avisos con mapa e hilo rojo | Sol de la mañana |
| Objetos | Bóveda con cofre, cristal y corona | Antorchas y cristal |
| Lore | Biblioteca antigua con libro abierto y runas | Velas y magia |

Cómo se componen:

- El objeto principal va en el centro, dentro de 179 píxeles de ancho. Es lo único que se ve en el celular; los costados son para la compu.
- Cada escena tiene una hora y una fuente de luz propias.
- Perspectiva de un punto: las líneas horizontales y verticales de la pared quedan rectas.
- Ocho tonos por material, de sombra violeta a brillo cálido. Las zonas de luna viran al azul y las de magia al turquesa.
- Tramado de 4 × 4 solo en los pasos entre tonos. Hasta 96 colores por imagen.
- Se modelan en 3D con código y se exportan a PNG. No se dibuja píxel por píxel.
- El encuadre del celular se ajusta con `--by` (alto) y `--bx` (costado) en la clase `b-<tipo>`.
- Cada banner lleva un texto alternativo que describe la escena.

### Cartas de tarot

Los once módulos en Mesa son un mazo. El orden es fijo y el número romano sale de ese orden: I Sesiones, II Jugadores, III Personajes, IV NPCs, V Facciones, VI Lugares, VII Eventos, VIII Plot hooks, IX Misiones, X Objetos, XI Lore.

De arriba hacia abajo:

1. Marco crema `#f0e4c8` de 8 px, con esquinas en escalones de 2 px.
2. Franja de noche `#14111c`: número romano crema entre dos estrellas y el nombre del módulo en Jacquard 24, en el color del módulo.
3. Línea crema de 2 px.
4. La escena del módulo en vertical, 204 px de alto. Es la misma del banner, encuadrada de nuevo desde el modelo 3D, no recortada.
5. Pie crema con la cantidad de fichas entre dos lunas.

Una línea fina del color del módulo recorre el interior.

- La carta es igual en los dos temas; solo cambia la letra del nombre en Neutral.
- Los números romanos se dibujan en píxeles. En letra gótica el V se confunde con una P.
- El objeto principal entra en los 155 píxeles del centro. El resto aparece solo en cartas más anchas.
- Hasta 1199 px de ancho, el mazo es una sola fila que se desliza y frena carta por carta. La carta cortada en el borde avisa que hay más. Tiene flechas en el título y recuerda su lugar al volver a Mesa.
- Desde 1200 px se ven las once, en dos filas: seis y cinco.
- Índice y Crear ficha siguen con botones compactos, porque ahí se busca rápido.

### Objetos sueltos

Sesiones usa el número de la sesión (o pergamino y pluma), Jugadores una jarra, Personajes espada y escudo, NPCs un encapuchado, Facciones un trono, Lugares un faro, Plot hooks un anzuelo, Misiones un aviso, Objetos una poción, Lore un libro.

Vista isométrica 2:1, cuatro tonos por material y contorno de 1 píxel en `#14181d`. Las mini escenas completas con esa misma técnica están guardadas aparte y hoy no se usan en la app.

Los íconos de línea quedan para acciones (buscar, crear, cerrar), el menú y los enlaces.

Los banners y las cartas viven como archivos en `img/` (`banner-<tipo>.png`, `carta-<tipo>.png`). Los objetos sueltos y la portada van dentro del HTML.

## Reglas

1. No escribir colores sueltos en los componentes. El pixel art tiene su propia paleta de materiales. Si falta uno, se busca en Astryx primero.
2. No usar un color de módulo para otra cosa que ese módulo. Los estados usan Badge.
3. Un solo botón principal por zona.
4. En vivo manda la legibilidad: sin letra gótica, controles de 44 px o más y nada que se mueva solo.
5. Contraste mínimo de 4,5:1 en el texto, salvo controles desactivados y combatientes fuera de combate. Los once pares de color miden entre 4,96 y 8,5 en Gothic, y entre 5,76 y 13,3 en Neutral.

## Partidas, sistemas y hojas de personaje

**Dos páginas, un sistema visual.** La app del DM y «Hoja de personaje» comparten `mesa.css` (tokens y componentes), `hoja.css` (piezas nuevas), `js/sistemas.js` (definición de cada sistema) y `js/hoja.js` (creador, hoja, resumen y código). Un cambio en esos archivos va a las dos.

**Sumar un sistema.** Una entrada en `RPG.sis` (nombre, campos de PJ y NPC, contadores, reglas a mano, ilustración `art` y color `hue`), sus pasos en `PASOS`, y sus cuentas en `R.calc`. Si tiene one-shot, una entrada en `RPG.apr`.

- **Dato vital** (`.dat`, `.vida`): etiqueta chica arriba, número grande abajo. PG ocupa dos columnas y se toca para cambiar.
- **Casillero** (`.pip`): área de toque de 30 × 40 px, dibujo de 18 px. Cuadrado lleno = espacio disponible. Círculo lleno = marcado. Siempre con el conteo al lado, nunca solo color.
- **Colores de casillero:** violeta espacios de conjuro, rojo PG y Secuelas, amarillo Estrés, azul armadura, verde Esperanza y Aprendizaje.
- **Opción elegible** (`.ops`): borde de acento al elegir. En el ensayo, verde lo mejor, amarillo funciona, rojo no.
- **Carta de hechizo:** datos, texto, mejora por nivel de espacio y botones para lanzar. Los niveles que el personaje no tiene van atenuados.
- **Resumen de PJ** (`.mini`): lo que el DM mira en la mesa, sin entrar a la hoja. Hechizos y objetos van plegados y recuerdan si estaban abiertos.
- **Partidas** (`.pc`): ilustración de la carta a la izquierda, a su propia escala de píxel.

## God Forge: marca e inicio

- **Emblema** (`img/dios.png`, 80 × 96 px, fondo transparente): dios herrero de frente, corona de hierro con una brasa, halo dorado y barba que pasa de canas a metal fundido. Se dibuja con `src/logo/dios.py`. Contorno oscuro propio, sirve sobre claro y oscuro.
- **Tamaños:** 160 px o más con escala entera y `image-rendering: pixelated`. En la barra lateral va a 80 px, en la mesa del celular a 40 px. No bajar de 40.
- **Rampas del emblema:** canas `#2a2550 → #ffffff`, metal fundido `#4a1230 → #fff1a8`, piel `#3b1c33 → #ecb478`, oro `#4d2533 → #fde9a0`, hierro `#171a30 → #cdd8ec`.
- **Portada** (`img/portada.png`, 1280 × 170 px a escala 2): va centrada y se recorta a los costados. Siempre oscura, también en el tema claro.
- **Inicio** (`#inicio`): se abre sin barra ni pestañas. Primero se elige mundo, después aparece la navegación. Lo mismo en Crear mundo y Aprendé a dirigir.
- **Vocabulario:** en pantalla, *mundo* es la campaña con su sistema, y *sesión* o *partida en vivo* es lo que pasa en la mesa. En el código siguen siendo `games` y `partidas`.
- **Página de jugadores:** misma portada. Al entrar por una invitación, el título es el nombre del mundo. En el creador y la hoja va la marca chica (emblema de 40 px y nombre) arriba a la izquierda.

## Avatares e iconos de clase

- **Avatar** (`js/avatar.js`): 40 × 40 px, dibujado por capas en el momento. Fondo, alas o halo, pelo de atrás, ropa, orejas, cara, barba, pelo, cuernos, detalle. Se muestra a 40, 80 o 160 px, siempre en escala entera.
- **Datos de un avatar:** `r` raza, `s` sexo, `p` piel, `h` peinado, `c` color de pelo, `b` barba, `o` ropa, `t` color de ropa, `d` detalle, `g` fondo. Son pocos bytes y viajan con el código del personaje.
- **Sumar una raza:** una entrada en `RZ` con sus pieles y rasgos. Si no tiene cara humana, un dibujo en `BE`. Y su palabra en `BUSCA`, para que se reconozca en las fichas.
- **Automático:** sin avatar elegido, sale del texto de la ficha (raza, sexo, oficio, señas). No se guarda hasta que alguien lo cambia.
- **En listas** va con un marco de 4 px del color del módulo. En fichas y hojas lleva el icono de clase abajo a la derecha.
- **Iconos de clase** (`img/clases.png`): 18 de 32 × 32 px en una tira, dibujados con `src/clases/clases.py`. Se muestran a 32 o 64 px. Luz de arriba a la izquierda, contorno `#15101f`.
- **Losa** (`.clt`): icono o avatar con el nombre debajo, tres por fila en el celular. La explicación aparece abajo al elegir.
- **Barra del creador:** ocupa todo el ancho y no tapa tarjetas.

## Contenido de otros manuales

`data/extra5.json` sale de `src/expansion.py`: artífice, 128 subclases y 53 especies con nombre, manual, números básicos y un resumen propio. El texto de reglas de esos manuales no va en la app. Se pega en la hoja, en Rasgos.

## Escuelas de magia

- Cada escuela tiene color e icono propio (`img/escuelas.png`, 8 de 32 × 32 px en una tira, dibujados con `src/clases/escuelas.py`).

| Escuela | Clase | Color | Texto encima | Icono |
|---|---|---|---|---|
| Abjuración | `es-0` | `#6cc3d9` | `#04222c` | escudo |
| Encantamiento | `es-1` | `#bd3f87` | `#ffffff` | corazón con espiral |
| Conjuración | `es-2` | `#6f3f92` | `#ffffff` | portal |
| Ilusionismo | `es-3` | `#454cae` | `#ffffff` | máscara |
| Transmutación | `es-4` | `#86c65f` | `#0d2606` | gema que cambia |
| Adivinación | `es-5` | `#e0cc45` | `#2c2503` | bola de cristal |
| Nigromancia | `es-6` | `#8c4338` | `#ffffff` | calavera |
| Evocación | `es-7` | `#267a50` | `#ffffff` | llama |

- **Carta:** cabecera del color pleno con el icono a 64 px, fondo teñido al 16 % y borde del color.
- **Ficha en la hoja:** color pleno con el icono a 32 px. **En el buscador:** icono con marco de 4 px.
- El icono va siempre sobre `#101416`, para que se lea sobre cualquier color. El nombre de la escuela también va escrito.
- Un hechizo escrito a mano sin escuela queda neutro.

## Botones y avisos

- **Botones pixel art:** marco de 9 partes con contorno de esquina escalonada, filete dorado y adorno en las esquinas (`img/btn-*.png`, de `herramientas/botones.py`). 1 punto del dibujo mide 2 px. Los chicos (`.b.ch`, características, dados, En vivo) usan el marco sin adorno.
- **Tamaño de botones:** rojo y gris miden siempre lo mismo (44 px de alto). Si van juntos en una `.row`, también comparten el ancho: `.row.dos` los pone de a dos en el celular (textos cortos); si no, uno debajo del otro. En el celular el adorno dorado es 2 px más chico (`btn-*-m.png`).
- **Tarjetas, campos y filtros:** todo en `pixel.css`, que carga último. Borde de 2 px de bajo contraste, sin dorado: el dorado es solo de los botones. `--e4` recorta con dos escalones (tarjetas, campos, filtros) y `--e2` con uno (piezas chicas). El color del borde es `--bc` y el fondo `--bk`; para resaltar una tarjeta se cambia `--bc`, no `border-color`. Una tarjeta nueva se suma a la lista de selectores de ese archivo.
- **Recortes:** lo recortado no puede tener nada que sobresalga (contadores, icono de clase sobre el avatar) y lleva el foco por dentro. Las hojas (`dialog`) no se recortan: sus escalones son sombras.
- **Principal** (`.b.go`): rojo `#8a2a33` con texto blanco, en los dos temas. Uno por pantalla o por bloque. **Secundario** (`.b`): gris oscuro `#343a42`. **Terciario** (`.b.q`): solo texto. **Borrar** (`.b.del`): fondo negro con filete rojo, para que no se confunda con el principal.
- **Íconos:** pixelarticons (MIT), en `js/iconos.js`. Van a 24 px, o a 20 px en chips, para que los puntos caigan justos. Se agrega uno en `herramientas/iconos.mjs` y se corre `npm run iconos`. El dado es propio.
- **Texto naranja** (`--cta-l`): `#f59a2e` sobre oscuro, `#a34d00` sobre claro. Marca la característica que usan los hechizos.
- **Característica mejorada por el trasfondo** (`.sube`): contorno naranja de 2 px, y el +1 o +2 en naranja.
- **Cambios en bloque** (aplicar o reiniciar puntos, quitar una clase): aviso con «Deshacer».

## Reglas del creador de D&D

- **Hechizos:** una pestaña por origen: cada clase, la dote Iniciado en la magia y la subclase de otro manual. Cada una con su lista, su característica, su cupo y cuándo se cambian.
- **Multiclase:** `mc: [{cl, lv, su, sp}]`. Los espacios se combinan; los de pacto van aparte.
- **Equipo inicial:** según el manual. Paquete o monedas de clase, paquete o 50 po de trasfondo. Lo que no viene en un paquete se paga con el precio oficial (`PRECIO`). Desde nivel 5 se ofrece el oro extra que sugiere el manual. «Ya estoy jugando» apaga el control de monedas.
- **Armas y armaduras:** sin máximo inventado. Sin competencia no se suma el bono. Sin entrenamiento o sin la Fuerza que pide la armadura, la hoja avisa qué se pierde.
- **Maestría con armas:** cupo por clase y nivel (`mae`), con el efecto escrito en cada ataque.
- **Reglas de la casa:** cuando se sumen, van como opción aparte y apagada, nunca mezcladas con las del manual.
- **Especies:** se muestran las que tienen grupo en `src/expansion.py` (`GR`). Las demás siguen en los datos.
- **Trasfondos:** 137, en `src/trasfondos.py`, una línea por trasfondo.

## Link personal para el jugador

- **Nuevo personaje** abre cuatro caminos. El primero, con contorno naranja, es mandarle un link al jugador.
- **Link:** `#nuevo-<sistema>-<mundo>-<nombre>.<ficha>.<jugador>.<personaje>`. Abre directo el paso 1. Si se vuelve a abrir en el mismo navegador, retoma el mismo personaje.
- **Ficha reservada:** al copiar o mandar el link queda una ficha en Reserva con `esp`. Al recibir el personaje se completa sola y pasa a Activo.
- **Ficha que ya existía sin hoja:** el link lleva su id. La hoja vuelve a esa ficha y no se tocan el nombre, el estado ni las notas.


- **Ingresar personaje:** está donde falta una hoja: la ficha, el armado, invitar, la Mesa y Nuevo personaje. Lista lo que enviaron desde su cuenta y debajo acepta un código. Desde una ficha, la hoja va a esa ficha.
- **Jugadores:** cada tarjeta tiene el estado en un selector (Activo, Ocasional, Invitado, Inactivo) y sus personajes. Un jugador se crea solo al sumar un personaje; se lo reconoce por su cuenta (`cta`) y después por el nombre. Personajes agrupa por jugador: el nombre del jugador es el título, primero los activos, y al final «Sin jugador». El botón debajo de cada tarjeta lo asocia o lo cambia. El tacho elimina al jugador: sus personajes quedan sin jugador, y si tiene cuenta se ofrece sacarla de la partida. Se puede deshacer. «+ Personaje» abre con la invitación (link a nombre de ese jugador, para copiar o mandar por WhatsApp) y debajo los personajes que ya están en el mundo.
- **Ícono en el iPhone:** todo lo fijo arriba o abajo suma `env(safe-area-inset-*)`.

## Habilidades por origen

- Un grupo (`.hg`) por origen, con etiqueta de color, cupo a la derecha y su propia lista.
- **Etiquetas:** Clase celeste, Subclase rosa, Trasfondo verde, Especie violeta, Dote amarillo, Otra gris.
- **Fijas** (`.chip.fija`): contorno y tilde, no se tocan. **Elegidas:** relleno claro. **Ya tomadas por otro origen:** apagadas, con el nombre del origen.
- **Datos:** `sk` clase, `bsk` trasfondo, `hs` el resto. Las reglas están en `SKE` (especies) y `SKS` (subclases) de `js/hoja.js`.
- Al seguir con algo sin elegir, un aviso dice qué falta y ofrece «Seguir igual».
- **Pericia:** cupo por clase y nivel, solo entre las habilidades que ya se tienen.

## Elección de hechizos

- **Una pestaña por cupo**, con la cuenta (`3/4`): clase, libro del mago, arcanum, dote y rasgos optativos. Una subclase solo tiene pestaña si deja elegir.
- **Siempre preparados:** tarjeta aparte, con etiqueta de origen (Clase, Subclase, Especie). No ocupan cupo ni se tocan. Los marcados a mano van en «Otra» y se pueden devolver al cupo.
- **Tope real:** con el cupo lleno, el «+» se apaga y al tocarlo un aviso dice qué quitar.
- **Sin duplicados:** si otro origen ya lo da, en lugar del «+» aparece ese origen con un tilde.
- **Datos** en `js/hoja.js`: `SUH` (fijos por subclase), `SUEX` (listas ampliadas), `EH` (especies), `HOPT` (rasgos optativos), `AJ` (nombre, nivel y escuela de hechizos de otros manuales).
- **Guardado:** `sp` preparados, `lb` libro, `xh` los demás cupos, `ht` rasgos activados.

## Código para enviar

- Formato `MESA3`: entre 200 y 300 caracteres por personaje. Se siguen leyendo `MESA0`, `MESA1` y `MESA2`.
- Usa `data/corto2.json` como vocabulario (`corto1.json` es el de `MESA2`). **Esos archivos no se modifican nunca** (huellas en `src/corto1.sha256` y `src/corto2.sha256`): si cambian, los códigos ya enviados dejan de leerse. Para mejorarlo se crea `corto3` y `MESA4`.

## Idiomas, rasgos y compañeros

- **Idiomas** en el paso Origen, en grupos por origen con su cupo. Reglas en `idiomas()` y `SUID`.
- **Paso Rasgos:** elecciones de clase (`ELC`) y de subclase (`ELS`), mejoras por nivel, compañeros, origen y herramientas. Un grupo completo se pliega y deja «Cambiar».
- **Compañeros** en `compas()`: los números salen del nivel. En la hoja, una tarjeta con vida (−5, −1, +1, +5) y ataques para tirar. El descanso largo los cura.
- **Especie de un NPC o personaje sin hoja:** lista propia con miniatura, buscador y opción de escribir otra. El valor sigue siendo texto; la miniatura sale de `RPG.razaDe`. El botón (`.sela`) se ve como un campo.
- **Solo DM:** etiqueta en los campos que son guía para quien dirige. Es un recordatorio: el permiso real está en la base, donde solo quien dirige lee `fichas`.
- **Lugares:** se recorren como cartas. Reinos y países muestran su estandarte colgado en un muro (el reino suma antorchas), los continentes un mapa y el resto una de las diez ilustraciones. Al entrar, las cartas de adentro bajan con una animación corta. Arriba va el camino (`.miga`). `Árbol` muestra todo junto. Lo que no tiene lugar va en «Sin ubicar».
- **Zona de la hora en iPhone:** la pinta iOS con el color de `.franja`, un elemento fijo e invisible arriba de todo. No pasarlo a `::before` ni bajarlo de 11 px: deja de funcionar.
- **Aviso de versión nueva:** `#nuev`, arriba. Con botón si hay algo a medio hacer; si no, recarga sola y avisa 4 segundos.
- **Tipo de un lugar:** desplegable según el nivel (`TIPL`), con «Otro» para escribirlo. Al cambiar de nivel se borra solo si era un tipo de la lista de otro nivel. Define la ilustración si no se eligió una.
- **Eventos:** violeta (`.h-evento`) y fogata. Con día y mes, el ícono pasa a ser la fecha (`.fdi`). El módulo agrupa: en curso, por venir, ya pasó y evitado, cada grupo por fecha. En Mesa se ven los que están en curso y los tres que siguen.
- **Estandartes:** 64 × 96 puntos, a escala entera (1, 2 o 3). Tela, corte, bordado y emblema se cambian con flechas o tocando la muestra; hay cuatro colores (principal, secundario, bordado y emblema) de una paleta de 21. La vista previa queda siempre visible. Sin diseño propio sale uno fijo para esa ficha, y un país usa los colores de su reino. También los llevan las facciones, que en su módulo se ven como cartas; pueden copiar los colores del reino de su sede.
- **Editar un personaje terminado:** nunca vuelve al asistente. Una pantalla con las secciones (selector en el celular, filtros en la compu), una marca en las que tienen algo sin completar, y abajo Cancelar y Guardar siempre a la vista. «Cambiar hechizos» abre solo esa sección, con los elegidos arriba para quitarlos.
- **Subir de nivel:** dos o tres pasos. 1: a qué clase va el nivel, con las que no se pueden sumar atenuadas y qué les falta, y los PG (fijo o dado). 2: solo lo que ese nivel pide elegir; una tarjeta no desaparece al completarla. 3: hechizos, si esa clase lanza. Al terminar, aviso con Deshacer.
- **Equipo del paquete:** en la creación, sacar algo del paquete lo devuelve al 100 %, y la etiqueta dice cuánto. Cuando el personaje ya está en partida (cambió sus monedas o lo marcó), no hay cuenta automática: lo que se vende lo paga lo que decida el DM.
- **Origen:** ideas propias en `ORI`, un botón «Al azar» y texto libre.
- **Te falta completar:** tarjeta con borde naranja al inicio de la hoja, lleva al primer paso pendiente. Se puede ocultar.
- **Guardado:** `idm` e `idx` idiomas, `ecl` elecciones, `mej` mejoras, `com` compañeros, `ori` origen, `her` herramientas, `plan` planos.

## Wiki y Aprender (hoja de jugadores)

- Navegación de tres secciones: **Personajes**, **Wiki**, **Aprender** (`.navj`). No aparece mientras se crea un personaje.
- Todo vive en `js/wiki.js`. Rutas: `#wiki`, `#wiki-<sistema>-<página>`, `#aprender-<sistema>`.
- **Libro de hechizos:** escuelas como botones con su icono, que toman el color de la escuela al activarse. Después clase, subclase, nivel, concentración y ritual. Con una subclase elegida, primero van los que da ella, con el nivel en que llegan.
- **Aprender:** idea, qué hacés vos, ejemplo de mesa, dados y práctica de tres preguntas.
- Las reglas están escritas para la app a partir de los documentos libres. De otros manuales solo hay nombres, números y resúmenes propios.

## Inicio de la web

- **Inicio** separa dos caminos: **Juego** (personajes, partidas, código) y **Dirijo** (mis partidas, crear partida). Con sesión abierta no lleva portada, para que las opciones se vean al entrar.
- Navegación de cinco lugares: casa, Personajes, Partidas, Wiki, Aprender. El logo también vuelve al inicio.
- **Partida nueva:** nombre y sistema en la misma pantalla; al crearla se abre con su link para invitar.
- **Sin sesión** solo se ven la portada, Wiki, Hechizos y Aprender. Cualquier otra ruta muestra Iniciar sesión o Registrarse (`puerta()`) y, al entrar, sigue donde iba.
- Las acciones se llaman siempre **Iniciar sesión** y **Registrarse**.
- **Quién es un personaje:** nombre y, debajo, raza; después un renglón por clase con clase, subclase y nivel. En la hoja y las tarjetas sale de `RPG.quien(p)`; en listas de un renglón, de `RPG.linea(p)`.

## Avisos

- La campana va arriba a la derecha, al lado del nombre. El número naranja cuenta lo que falta leer y desaparece al abrir el panel.
- Cada aviso: título en negrita, detalle y hace cuánto. Punto naranja en los nuevos.
- Las fechas se guardan en UTC y se muestran en el horario de quien mira, con «hoy» y «mañana». En un mensaje para copiar va siempre la fecha completa.
- Un personaje que llegó y no se sumó es de solo lectura (`RPG.previa`): sus hechizos se abren encima (`RPG.verEncima`), sin botones que cambien nada, y «Para revisar» lista lo que falta.
- «Enviar a revisar por el jugador» abre los errores encontrados, ya marcados, y un campo libre. El jugador ve el detalle en un cartel de borde naranja con «Corregir» y «Volver a enviar».
- `#notificaciones` es pública: pasos numerados para iPhone y Android, abre en el teléfono de quien mira y tiene «Pasar las instrucciones». Los pasos cortos de la campana dicen lo mismo.
