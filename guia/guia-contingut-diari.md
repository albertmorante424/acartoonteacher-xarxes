# Contingut diari · @acartoonteacher (des del 29/11/2026)

Cada dia es preparen tres coses:
1. **Una publicació de 4 fotos** per a Instagram i TikTok (1080×1350, JPG) + text + hashtags. Es publica automàticament a Instagram.
2. **Un reel/vídeo**: tema, portada (1080×1920), fitxa tècnica, guió amb temps, text de publicació i hashtags. L'usuari grava i envia només l'àudio; després es munta el vídeo final sincronitzat amb la seva veu. No es publica automàticament.
3. **3 stories verticals** (1080×1920, JPG) a Instagram, publicades automàticament després del carrusel: (1) promo del carrusel, (2) idea ràpida, (3) pregunta a la comunitat.

## Rotació (calculada per data)
Índex del dia = (dies des del 29/11/2026) mod 4.

| Índex | Portada publicació | Idioma publicació | Portada vídeo | Idioma vídeo |
|---|---|---|---|---|
| 0 | Verd `#5C7C60` | Català | Crema `#F7F1E5` | Català |
| 1 | Blau `#3B5875` | Català | Vermell `#C94A38` | Català |
| 2 | Crema `#F7F1E5` | Català | Verd `#5C7C60` | Català |
| 3 | Vermell `#C94A38` | Castellà | Blau `#3B5875` | Castellà |

(Cada 3 peces en català, 1 en castellà.) Aquesta rotació mana per sobre de la regla antiga de color per pilar.

## Normes
- Anonimat: cap nom propi; només @acartoonteacher / "un mestre de primària".
- Sistema visual i kit d'avatars: veure `guia/guia-carrusels-instagram.md`. Fons interiors: crema com a base, mai dos fons foscos seguits.
- Estructura del carrusel de 4: portada · contingut · contingut · tancament amb crida a l'acció (sense "LLISCA →" a l'última). En castellà, "DESLIZA →".
- Portada de vídeo: avatar sencer (cos complet), títol dins de la zona central 4:5.
- Subtítols del vídeo: a baix, píndola blanca, Montserrat, paraula activa ressaltada.
- Temes: alternar pilars (idees d'aula, pedagogia i referents, tecnologia educativa, comunitat/reflexió). No repetir temes de l'historial. No inventar anècdotes personals, dades ni cites; si se cita un autor o estudi, comprovar-ho.
- Stories: idioma de la publicació del dia; contingut entre y=280 i y=1560 (a dalt hi ha la barra de progrés i a baix el quadre de resposta); no tots tres del mateix fons; sense enllaços ni enquestes (l'API no permet adhesius). Exemple: `guia/exemple-stories.json`.
- Música: la posa l'usuari en publicar, des de la biblioteca de la plataforma.

## Eines (al repositori)
- `kit/cutout.py`: retalla el fons blanc dels avatars (`kit/avatars/IMG_*.jpeg`) → PNG.
- `kit/render.py`: genera carrusel, portada de vídeo i stories a partir d'un JSON (exemples: `guia/exemple-post.json`, `guia/exemple-video.json`, `guia/exemple-stories.json`). Fonts a `kit/fonts/`.

## Historial
| Data | Publicació | Vídeo | Stories |
|---|---|---|---|
| 2026-11-29 | Verd · CA · 4 maneres de fer silenci sense cridar | Crema · CA · Pregunta a 3 abans que a mi | — |
| 2026-11-29 | Verd · CA · Freinet, el dilluns: 4 tècniques (text lliure, diari mural, correspondència, diari de classe) · publicat | Crema · CA · 3 usos dels codis QR a l'aula | 3/3 |
| 2026-11-30 | Blau · CA · La càmera de la tauleta: 4 usos d'aula (procés, llegir i escoltar-se, càmera lenta, lapse de temps) · publicat | Vermell · CA · Tanca el dia amb 3 preguntes | 3/3 |
| 2026-12-01 | Crema · CA · 4 maneres de fer equip amb les famílies (una bona notícia, el què i el perquè, famílies expertes, escolta primer) · publicat | Verd · CA · L'aula, el tercer mestre: 3 canvis a l'espai (Reggio Emilia) | 3/3 |
| 2026-12-02 | Vermell · ES · 4 formas de saber si lo han entendido (minipizarras, del 1 al 5, semáforo, tiquet de salida) · publicat | Blau · ES · Abre la puerta de tu aula: 15 minutos de observación entre compañeros | 3/3 |
| 2026-12-03 | Verd · CA · 4 rutines per fer visible el pensament, Project Zero (veig-penso-em pregunto, penso-em pregunto-exploro, connecto-amplio-desafio, abans pensava-ara penso) · publicat | Crema · CA · El dictat per veu a l'aula: 3 usos ràpids | 3/3 |
| 2026-12-04 | Blau · CA · 4 converses de ciutadania digital (contrasenya secreta, si et fa sentir malament explica-ho, permís abans d'una foto, no tot el que hi ha és cert) · publicat | Vermell · CA · Tanca el trimestre amb la classe: 3 idees (mur del que hem après, carta per al gener, cercle d'agraïments) | 3/3 |
| 2026-12-05 | Crema · CA · 4 maneres de fer grups sense drames (pals amb noms, busca la teva parella, grups amb rols, grups segons la tasca) · publicat | Verd · CA · La ciutat dels infants (Tonucci): 3 idees a l'aula (consell de classe, mapa del camí a l'escola, passejada pel barri) | 3/3 |
| 2026-12-06 | Vermell · ES · El temporizador en la pantalla: 4 usos de aula (transiciones, tiempo para pensar, bloques cortos, que lo pongan ellos) · publicat | Blau · ES · Cierra la semana sin llevarte trabajo a casa: 3 ideas (lunes preparado, corrige con ellos, avisos en silencio) | 3/3 |
| 2026-12-07 | Verd · CA · El poder de l'«encara»: 4 idees de mentalitat de creixement, Carol Dweck (afegeix «encara», elogia el procés, l'error com a pista, «encara no» a la correcció) · publicat | Crema · CA · «Ja he acabat!» I ara què? 3 idees (cartell «Ja he acabat», caixa de reptes, llibreta lliure) | 3/3 |
| 2026-12-08 | Blau · CA · El lector immersiu: 4 funcions (lectura en veu alta, enfocament de línia, síl·labes, diccionari d'imatges) · publicat | Vermell · CA · Bon dia a la porta: 3 maneres de rebre la classe (menú de salutacions, pel nom i mirant als ulls, la pregunta del dia) | 3/3 |
| 2026-12-09 | Crema · CA · Càlcul mental en 5 minuts: 4 jocs (el número del dia, fes 10 o 100, penso un número, cadena de càlculs) · publicat | Verd · CA · Recordar per aprendre: 3 idees de pràctica de recuperació, Roediger i Karpicke 2006 (buida el cap, la pregunta d'ahir, proves sense nota) | 3/3 |
| 2026-12-10 | Vermell · ES · Montessori en primaria: 4 ideas para tu aula (ambiente preparado, elegir dentro de límites, el error se ve solo, observa antes de intervenir) · publicat | Blau · ES · Revisa tu trimestre en 3 preguntas (qué ha funcionado, qué dejo de hacer, qué pruebo en enero) | 3/3 |
| 2026-12-11 | Verd · CA · Rodari a l'aula: 4 jocs per inventar històries, Gramàtica de la fantasia 1973 (binomi fantàstic, què passaria si…?, l'error creatiu, contes capgirats) · publicat | Crema · CA · El núvol de paraules: 3 usos a l'aula (coneixements previs, tancar la lliçó, prendre el pols al grup) | 3/3 |
| 2026-12-12 | Blau · CA · Programar sense pantalles: 4 activitats (el robot humà, dibuix amb codi, l'algorisme de cada dia, caça l'error) · publicat | Vermell · CA · La caixa de la calma: 3 coses per posar-hi (rellotge de sorra, targetes de respiració, full de com em sento) | 3/3 |
| 2026-12-13 | Crema · CA · Llegir en parella: 4 maneres (un paràgraf cadascú, lectura en eco, a dues veus, padrins de lectura) · publicat | Verd · CA · Feedback que fa avançar: 3 preguntes, Hattie i Timperley 2007 (on vaig?, com hi vaig?, i ara què?) | 3/3 |
| 2026-12-14 | Vermell · ES · Trabajo en equipo: 4 estructuras cooperativas, programa CA/AC de Pujolàs (1-2-4, folio giratorio, lápices al centro, parada de tres minutos) · publicat | Blau · ES · La grabadora de voz: 3 usos en clase (lectura de septiembre vs. junio, explicar cómo lo han resuelto, feedback en audio) | 3/3 |
| 2026-12-15 | Verd · CA · Problemes de mates: 4 idees per pensar-hi (problema sense pregunta, problema sense números, inventa'n un, explica com ho has fet) · NO publicat (connector d'Instagram sense sessió) | Crema · CA · Ajuda just la necessària: Vigotski en 3 idees, zona de desenvolupament proper (mira on s'encalla, una pista i no la resposta, aprendre en parella) | 0/3 |
| 2026-12-16 | Blau · CA · Mapes digitals: 4 usos d'aula (passeja pel carrer, estima i després mesura, el mapa de la classe, la ruta del llibre) · NO publicat (connector d'Instagram sense sessió) | Vermell · CA · Encarregats de classe: 3 claus perquè funcionin (feines de debò, rotació setmanal, cartell a la vista) | 0/3 |
| 2026-12-17 | Crema · CA · Vacances de debò: 4 idees per desconnectar (deixa el gener a punt, silencia l'escola, posa-hi un límit, fes coses que no siguin d'escola) · NO publicat (connector d'Instagram sense sessió) | Verd · CA · L'Escola del Bosc (1914): 3 idees de Rosa Sensat (observar, relacionar, expressar) | 0/3 |
| 2026-12-18 | Vermell · ES · Pausas activas: 4 descansos de 2 minutos (el espejo, baila y congela, saltos con tablas, estirar y respirar) · NO publicat (connector d'Instagram sense sessió) | Blau · ES · El traductor para acoger: 3 usos con alumnado recién llegado (modo conversación, traductor con cámara, su diccionario de clase) | 0/3 |
| 2026-12-19 | Verd · CA · Paraula + imatge: 4 idees de doble codificació, Paivio 1971 (explica damunt d'un esquema, que ho dibuixin, línia del temps amb icones, mapa amb dibuixos) · NO publicat (connector d'Instagram sense sessió) | Crema · CA · Normes de classe pactades: 3 passos (comença amb una pregunta, poques i en positiu, signar i revisar) | 0/3 |
| 2026-12-20 | Blau · CA · Formularis en línia: 4 usos d'aula (qüestionari que es corregeix sol, enquesta i gràfic, com estic avui?, bústia d'idees) · NO publicat (connector d'Instagram sense sessió) | Vermell · CA · Llegeix-los en veu alta: 3 claus (cada dia 10 minuts, només per gaudir, que triïn ells) | 0/3 |
| 2026-12-21 | Crema · CA · Tornem de vacances: 4 idees per al primer dia (cercle d'una paraula, les vacances en vinyetes, repassem les rutines, comença amb un joc) · NO publicat (connector d'Instagram sense sessió) | Verd · CA · La corba de l'oblit, Ebbinghaus 1885: 3 idees per repassar (repassa espaiat, poc i sovint, el vell amb el nou) | 0/3 |
| 2026-12-22 | Vermell · ES · Rosenshine: 4 claves para explicar mejor, Principles of Instruction 2012 (pasos pequeños, piensa en voz alta, pregunta mucho, practicad juntos) · NO publicat (connector d'Instagram sense sessió) | Blau · ES · Stop motion en clase: 3 pasos (guion en viñetas, foto a foto, voz y estreno) | 0/3 |
| 2026-12-23 | Verd · CA · El dictat, d'una altra manera: 4 idees (dictat corredor, dictat a dues veus, dictat amb dubtes, reconstruïm el text) · NO publicat (connector d'Instagram sense sessió) | Crema · CA · Pregunta i espera 3 segons: el temps d'espera, Mary Budd Rowe 1986 (compta fins a 3, torna a esperar) | 0/3 |
| 2026-12-24 | Blau · CA · IA per preparar classes: 4 usos (un text tres nivells, exercicis semblants, preguntes per conversar, on s'encallaran?) · NO publicat (connector d'Instagram sense sessió) | Vermell · CA · Un sol propòsit per al gener: 3 claus (petit i concret, enganxat a una rutina, explica'l a algú) | 0/3 |
| 2026-12-25 | Crema · CA · Mestre nou a l'escola: 4 maneres d'acollir-lo (full amb l'essencial, company de referència, explica-li la classe, pregunta-li com va) · NO publicat (connector d'Instagram sense sessió) | Verd · CA · L'aparcament de preguntes: 3 passos (cartolina i notes, escriu i aparca, divendres s'obre) | 0/3 |
| 2026-12-26 | Vermell · ES · Bruner en mates: tócalo, dibújalo, escríbelo, 1966 (objetos, dibujo, símbolos, vuelve atrás) · NO publicat (connector d'Instagram sense sessió) | Blau · ES · Cámara de documentos: 3 usos (hazlo en directo, comentad un trabajo, mirad de cerca) | 0/3 |
| 2026-12-27 | Verd · CA · Revisar no és passar a net: 4 idees per revisar textos (llegeix-lo en veu alta, una cosa cada cop, 2 estrelles i 1 desig, la frase del dia) · NO publicat (connector d'Instagram sense sessió) | Crema · CA · El que esperes d'ells es nota: efecte Pigmalió, Rosenthal i Jacobson 1968 (pregunta a tothom, una altra oportunitat, fora etiquetes) | 0/3 |
| 2026-12-28 | Blau · CA · El full de càlcul: 4 usos d'aula (el temps de cada dia, la votació de classe, el pressupost, la màquina de taules) · NO publicat (connector d'Instagram sense sessió) | Vermell · CA · Reunions que acaben a l'hora: 3 claus (minuts a cada punt, els avisos per escrit, qui fa què i quan) | 0/3 |
| 2026-12-29 | Crema · CA · Jocs de taula a classe: 4 idees (mates amb daus, regles per llegir, canvia una regla, inventa el teu joc) · NO publicat (connector d'Instagram sense sessió) | Verd · CA · Barreja els exercicis: pràctica intercalada, Taylor i Rohrer 2010 (primer per separat, després barreja, quina operació toca i per què) | 0/3 |
| 2026-12-30 | Vermell · ES · El puzle de Aronson en 4 pasos, jigsaw, anys 70 (un tema 4 partes, reunión de expertos, vuelta al grupo, todos de todo) · NO publicat (connector d'Instagram sense sessió) | Blau · ES · Ordena tus archivos en 3 pasos (pocas carpetas, nombres que se encuentran, carpeta «Por ordenar») | 0/3 |
| 2026-12-31 | Verd · CA · Calendari nou a l'aula: 4 idees (la suma en creu, quants dies falten?, una foto cada mes, el calendari de tots) · NO publicat (connector d'Instagram sense sessió) | Crema · CA · La pregunta que fa pensar: per què?, interrogació elaborativa, Dunlosky i altres 2013 (una idea coneguda, per què? en parella, comproveu-ho) | 0/3 |
| 2027-01-01 | Blau · CA · Buscar bé a internet: 4 passos (tria les paraules, mira'n tres, qui ho diu?, compara-ho) · NO publicat (connector d'Instagram sense sessió) | Vermell · CA · Un diari de mestre en 1 minut: 3 claus (dues frases, sempre al mateix moment, rellegeix-lo cada mes) | 0/3 |
| 2027-01-02 | Crema · CA · Paraules noves: 4 idees de vocabulari (amb paraules teves, mural de paraules, la paraula del dia, caça la paraula) · NO publicat (connector d'Instagram sense sessió) | Verd · CA · Explica-ho i ho aprens millor: aprendre ensenyant, Fiorella i Mayer 2013 (el minut del mestre, explica-ho a un de primer, posa al dia un company) | 0/3 |
