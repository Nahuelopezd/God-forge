# God Forge: guía para trabajar en este repositorio

Sitio estático en JavaScript sin compilación. Se sirve tal cual desde GitHub Pages. La interfaz está en español rioplatense, con frases cortas.

## Dónde está cada cosa

- `index.html`: rutas, vistas, formularios de cuenta y partidas.
- `js/nube.js`: única puerta a Supabase (`window.NUBE`). Primero guarda en el navegador y después sube.
- `js/hoja.js`: reglas, creación y hoja de personaje. `RPG.calc(p)` deduce todo de la ficha.
- `js/sistemas.js`: datos de cada sistema. `js/wiki.js`: wiki y «Aprender». `js/avatar.js`: avatares.
- `data/`: reglas y hechizos. `supabase/migrations/`: tablas y permisos.
- `DESIGN.md`: sistema visual. Leerlo antes de tocar la interfaz.

## Reglas que no se rompen

- `data/corto1.json` y `data/corto2.json` no se modifican nunca: los códigos ya enviados dejarían de leerse. Para mejorarlos, crear `corto3` y `MESA4`.
- Todo personaje que llega de afuera pasa por `RPG.limpio`. Todo texto que se muestra pasa por `esc`.
- Las hojas viejas tienen que seguir abriendo. Un campo nuevo se suma también a `RPG.limpio`.
- D&D sigue las reglas del manual 2024. Las reglas de la casa van aparte y apagadas.
- De manuales que no son libres: solo nombres, números y resúmenes propios.
- Los permisos viven en la base. Cada tabla nueva lleva RLS y su prueba en `pruebas/cuenta.py`.
- No subir claves secretas ni datos de jugadores.

## Antes de dar algo por terminado

Correr `pruebas/cuenta.py` y mirar la pantalla a 390 px de ancho, en tema oscuro y claro.

## Pendiente

- El gestor del DM vive aparte, como artefacto de Claude. Comparte `hoja.js`, `sistemas.js`, `avatar.js`, `mesa.css`, `hoja.css` y `data/`: un cambio acá hay que llevarlo allá.
- Que los envíos entren solos al gestor.
- Entrar con Google, y emails propios para recuperar la contraseña.
