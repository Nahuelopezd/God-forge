# God Forge

Hojas de personaje para juegos de rol, con cuenta, partidas, wiki y guías para aprender. Funciona como sitio estático en GitHub Pages y guarda los datos en Supabase.

## Ponerlo en línea

1. **Base de datos.** Aplicar `supabase/migrations/20261226_inicio.sql` en el proyecto de Supabase.
2. **Emails.** En Supabase, Authentication, Sign In / Providers, Email: apagar «Confirm email», o configurar un servicio de email propio (SMTP). Sin una de las dos cosas, nadie de afuera puede crear su cuenta.
3. **Dirección del sitio.** En Authentication, URL Configuration, poner la dirección de GitHub Pages en «Site URL» y en «Redirect URLs».
4. **GitHub Pages.** Settings, Pages, Deploy from a branch, `main`, carpeta `/ (root)`.

La dirección distingue mayúsculas: tiene que coincidir con el nombre del repositorio (`God-forge`).

`js/config.js` tiene la dirección del proyecto y la clave **publicable**, que puede estar a la vista. La clave secreta nunca va en este repositorio.

## Probar en la compu

```
python3 -m http.server 8123
```

## Pruebas

```
cd pruebas && npm install && node base-local.mjs &   # base local con los mismos permisos
python3 -m http.server 8123 --directory .. &
python3 cuenta.py                                     # necesita playwright
```

## Licencias del contenido

- D&D: SRD 5.2.1 de Wizards of the Coast, CC BY 4.0.
- Dungeon World: Sage LaTorra y Adam Koebel, CC BY 3.0.
- Daggerheart: SRD 2.0, Darrington Press Community Gaming License.
- Leyenda: explicado con palabras propias a partir del material gratuito de Mito Editorial.
- De otros manuales solo hay nombres, números y resúmenes propios.
