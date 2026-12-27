# God Forge: guía para trabajar en este repositorio

Sitio estático en JavaScript sin compilación. Se sirve tal cual desde GitHub Pages. La interfaz está en español rioplatense, con frases cortas.

## Dónde está cada cosa

- `index.html`: rutas, vistas, formularios de cuenta y partidas.
- `dirigir.html`: el gestor de quien dirige (mesa, en vivo, fichas, aprender a dirigir). Pide sesión.
- `js/nube.js`: puerta a Supabase de `index.html` (`window.NUBE`). Primero guarda en el navegador y después sube.
- `js/mundos.js`: puerta a Supabase de `dirigir.html` (`window.GF_DB`). Cada partida tiene su mundo en la tabla `fichas`. También guarda primero en el navegador.
- `js/importar.js`: lee una hoja de D&D en PDF, JPG o PNG y la pasa a personaje (`RPG.importar`). Corre entero en el navegador: el archivo no se sube. Pantalla en `index.html`, ruta `importar`.
- `js/lugares.js`: los lugares del mundo (continente, reino, país, ciudad, locación), sus cartas, el árbol, la ficha y el diseñador de estandartes. Usa los nombres globales de `dirigir.html` (`S`, `T`, `ent`, `all`, `reg`…), por eso el código de esa página no va envuelto. `nivL(e)` deduce el nivel de las fichas viejas por su tipo. Los tipos que ofrece cada nivel están en `TIPL`. `conEst(e)` dice qué fichas llevan estandarte: reinos, países y facciones.
- `js/eventos.js`: los eventos del mundo. La fecha es la del mundo y va en `f.cuando = {d, m, a}` (número de mes, todo opcional); los nombres de los meses son de cada mundo (`games.meses`). `ordE` ordena por fecha. Desde un lugar se crean con `CAMPOL` de `js/lugares.js`.
- `js/estandarte.js`: dibuja estandartes, muros y mapas en pixel art (`EST`). Se guardan claves en `e.est`; todo pasa por `EST.limpio`. `js/emblemas.js`: 87 emblemas de game-icons.net (CC BY 3.0, hay que mantener el crédito), hechos con `herramientas/emblemas.py`.
- `js/version.js`: la web se actualiza sola. Compara el `?v=` de la página publicada con el propio (tiene que ser mayor en orden alfabético: `20261227j` < `20261228a`) y recarga si no hay nada a medias; si no, avisa. Va en las dos páginas.
- Caldero de ideas: artefacto de Claude de quien dirige, fuera de este repositorio. Lee sus mundos y agrega fichas con la etiqueta `caldero` usando su conector de Supabase. Su link va en `games.caldero` (nunca en el código) y el botón de la ficha está en `btnCal`. Si cambian los campos de `T`, hay que cambiarlos también allá.
- `js/avisos.js`: la campana, su panel, las fechas y los mensajes a la mesa (`window.AVISOS`). Lo usan las dos páginas. Los avisos los escribe la base con triggers; los recordatorios se crean al consultar `mis_avisos()`. También el pedido de corrección: vive en `envios.pedido` y se cierra cuando el jugador manda el personaje de nuevo. Los errores los encuentra `RPG.repaso(p)`.
- `sw.js` y `manifest.webmanifest`: notificaciones al teléfono y web en la pantalla de inicio. `sw.js` no guarda páginas y usa los textos de `js/avisos.js` (`GF_TX`).
- `supabase/functions/empujar/`: cifra y manda las notificaciones. La llama la base al crear un aviso (`privado.empujar`) y cada 5 minutos (`privado.ronda`). Las claves viven en `privado.empuje`: no se copian a ningún lado.
- `js/iconos.js`: íconos de pixelarticons. Se genera con `npm install && npm run iconos` (`herramientas/iconos.mjs`); `npm` no hace falta para nada más. `img/btn-*.png`: marcos de los botones, de `herramientas/botones.py`.
- `lib/`: lectores de PDF (pdf.js) y de imágenes (Tesseract), sin tocar. Se bajan recién al usarlos.
- `data/importar.json`: nombres en inglés y posición de los casilleros de las planillas 2014 y 2024. Se genera con `herramientas/importar.py`.
- `js/aprende.js`: textos para aprender a dirigir y one-shots.
- `js/hoja.js`: reglas, creación y hoja de personaje. `RPG.calc(p)` deduce todo de la ficha.
  Un personaje terminado (`listo`) ya no usa el asistente: `R.crear` muestra la edición (`editaV`) o la subida de nivel (`nivelV`). `R.ed` guarda cómo estaba, para Cancelar. `subeN` aplica el nivel; `pgt` son los PG de más o de menos por tirar dados.
- `js/sistemas.js`: datos de cada sistema. `js/wiki.js`: wiki y «Aprender». `js/avatar.js`: avatares.
- `data/`: reglas y hechizos. `supabase/migrations/`: tablas y permisos.
- `pixel.css`: la forma pixel art de botones, tarjetas, campos y filtros. Carga después de los demás estilos.
- `DESIGN.md`: sistema visual. Leerlo antes de tocar la interfaz.

## Reglas que no se rompen

- `data/corto1.json` y `data/corto2.json` no se modifican nunca: los códigos ya enviados dejarían de leerse. Para mejorarlos, crear `corto3` y `MESA4`.
- Todo personaje que llega de afuera pasa por `RPG.limpio`. Todo texto que se muestra pasa por `esc`.
- Las hojas viejas tienen que seguir abriendo. Un campo nuevo se suma también a `RPG.limpio`.
- D&D sigue las reglas del manual 2024. Las reglas de la casa van aparte y apagadas.
- De manuales que no son libres: solo nombres, números y resúmenes propios.
- Los permisos viven en la base. Cada tabla nueva lleva RLS y su prueba en `pruebas/`.
- No subir claves secretas ni datos de jugadores. Tampoco las planillas oficiales: solo sus coordenadas.

## Antes de dar algo por terminado

Si cambió un archivo de `js/` o un `.css`, subir el número de `?v=` en `index.html` y `dirigir.html`: así nadie queda con archivos viejos, y las apps ya abiertas se enteran de que hay una versión nueva.

Correr `pruebas/cuenta.py`, `pruebas/mundo.py`, `pruebas/importar.py`, `pruebas/avisos.py`, `pruebas/jugadores.py`, `pruebas/niveles.py`, `pruebas/lugares.py`, `pruebas/eventos.py`, `pruebas/version.py`, `pruebas/caldero.py` y `pruebas/notificaciones.py` (más `cifrado.mjs` y `sw.mjs` con node), y mirar la pantalla a 390 px de ancho, en tema oscuro y claro.

## Pendiente

- El gestor viejo sigue como artefacto de Claude, solo como respaldo: ya no se actualiza.
- Subir de nivel: solo D&D. En Dungeon World y Daggerheart todavía no hay cómo cambiar el nivel.
- Importar: solo D&D. La letra manuscrita se lee en parte.
- Entrar con Google, y emails propios para recuperar la contraseña.

## Puntos de recuperación

- Rama `respaldo-antes-pixel`: la web completa antes de los botones e íconos pixel art (27/12/2026).
- Rama `respaldo-antes-tarjetas`: con botones e íconos pixel art, antes de tarjetas, campos y filtros (27/12/2026).
- Rama `respaldo-antes-niveles`: antes de la edición con Guardar, la venta de equipo y Subir de nivel (27/12/2026).
- Rama `respaldo-antes-estandartes`: antes de la jerarquía de lugares y los estandartes (27/12/2026).
- Rama `respaldo-antes-eventos`: antes del módulo Eventos (27/12/2026).
- Rama `respaldo-antes-tipos`: antes del desplegable de tipos de lugar (27/12/2026).
