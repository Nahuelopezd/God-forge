// Arma js/iconos.js con los íconos que usa la web, sacados de pixelarticons (MIT). Uso: npm install && npm run iconos
import fs from'fs';
const DE='node_modules/pixelarticons/',I={
 mesa:'dashboard-o-grid',vivo:'play',buscar:'search',indice:'menu',mas:'plus',menos:'minus',atras:'chevron-left',cerrar:'close',ok:'check',sube:'chevron-up',baja:'chevron-down',pts:'more-horizontal',
 sesion:'calendar',jugador:'user',pj:'shield',npc:'avatar-circle',faccion:'flag',lugar:'map-pin',evento:'fire',hook:'anchor',mision:'bookmark',objeto:'diamond-gem',lore:'book-open',partidas:'map',grupo:'users',
 enviar:'send',copiar:'copy',libro:'book-open',inicio:'home',ojo:'eye',ojono:'eye-off',campana:'bell',compartir:'share',masi:'plus-box',borrar:'trash',nivel:'arrow-up'};
I.mesa='grid-2x2-2';
const o={};for(const[k,n]of Object.entries(I))o[k]=[...fs.readFileSync(`${DE}svg/${n}.svg`,'utf8').matchAll(/ d="([^"]+)"/g)].map(m=>m[1]).join('');
// el dado no está en la colección: dibujado acá, con la misma grilla
o.dado='M4 2h16v2H4zM2 4h2v16H2zM20 4h2v16h-2zM4 20h16v2H4zM7 7h2v2H7zM15 7h2v2h-2zM11 11h2v2h-2zM7 15h2v2H7zM15 15h2v2h-2z';
fs.writeFileSync('js/iconos.js',`/* Íconos pixel art de pixelarticons 2.4.2, licencia MIT, (c) 2019 Gerrit Halfmann: lib/pixelarticons-LICENSE.txt
   No se edita a mano: sale de herramientas/iconos.mjs. El dado es propio. */
self.ICONOS=${JSON.stringify(o,null,1)};
self.icono=k=>\`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="\${ICONOS[k]||ICONOS.pts}"/></svg>\`;
`);
fs.copyFileSync(DE+'LICENSE','lib/pixelarticons-LICENSE.txt');console.log(Object.keys(o).length,'íconos');
