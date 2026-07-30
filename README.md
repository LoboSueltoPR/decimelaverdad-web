# Decime la Verdad — maqueta del sitio

Prototipo navegable (HTML + CSS + JS, sin backend) para el canal de streaming.
La referencia visual es **revistaanfibia.com**: fondo blanco, tinta casi negra, display
condensado en mayúsculas, un solo color de acento, sin sombras ni adornos.

## Cómo verlo

Abrí `index.html` con doble clic: se recorre todo el sitio y todo el panel.

El único que no se ve es el reproductor de Twitch, que sólo carga cuando el sitio está
publicado en su dominio (ver más abajo). En su lugar aparece un cartel con el canal y un
enlace a Twitch, así que nunca se ve un cuadro negro.

Si preferís levantarlo con un servidor local:

```bash
python -m http.server 4325 --directory C:\Users\RegionSistemas\Desktop\decimelaverdad-web
```

Y entrás a http://localhost:4325

## Páginas

### Público
| Archivo | Qué es |
| --- | --- |
| `index.html` | Portada: nota principal, secundarias, bloque de vivo, franja de sponsors, columnas, últimas notas, audios |
| `programa.html` | Qué es Decime la Verdad, cómo se publica cada nota, ficha técnica, las cuatro columnas |
| `columna.html?c=<slug>` | Archivo de una columna. Una sola plantilla para las cuatro: `migaja`, `operacion-circo`, `epa`, `vegetalitos` |
| `nota.html?id=<id>` | Nota individual: volanta, título, bajada, cuerpo, firma del autor, relacionadas |
| `audios.html` | Índice de audios, filtrable por columna |
| `audio.html?id=<id>` | Audio con reproductor, transcripción con marcas de tiempo y resumen en puntos |
| `envivo.html` | Embed de Twitch, grilla semanal y plataformas |
| `sponsors.html` | Sponsors por plan (principal / bloque / apoyo) y sección de pauta |
| `contacto.html` | Formulario y datos directos |

### Panel de redacción (`/app`)
| Archivo | Rol | Qué es |
| --- | --- | --- |
| `login.html` | — | Ingreso. El selector "entrar como" es sólo de la maqueta |
| `escritor.html` | Escritor / Admin | Sus notas por estado. El admin ve todas |
| `editor-nota.html` | Escritor | Editor: volanta, título, bajada, cuerpo, foto, columna y devoluciones de corrección |
| `corrector.html` | Corrector / Admin | Cola de corrección, aprobadas sin publicar, transcripciones pendientes |
| `revisar.html` | Corrector | Lectura del texto enviado, comentarios, checklist, aprobar o pedir cambios |
| `admin.html` | Admin | Usuarios, roles, invitaciones, suspensiones, permisos por rol y actividad |
| `admin-contenido.html` | Admin | Portada, publicación de aprobadas, columnas, sponsors, canal de Twitch y redes |
| `audios-app.html` | Todos | Subida de audio, transcripción automática y edición del resumen |

En la barra lateral hay un selector **"Ver la maqueta como"** para recorrer el panel
como administración, corrección o redacción. El rol queda guardado en `localStorage`.

## Flujo editorial

Es la columna vertebral del panel y se muestra igual en las tres vistas:

```
Borrador → En revisión → Correcciones pedidas → Aprobada → Publicada
```

- El **escritor** crea, edita y envía a corrección. No puede publicar.
- El **corrector** comenta, pide cambios o aprueba. No publica.
- El **admin** publica, arma la portada y maneja accesos, columnas y sponsors.

## Estructura

```
decimelaverdad-web/
├─ index.html, programa.html, columna.html, nota.html,
│  audios.html, audio.html, envivo.html, sponsors.html, contacto.html
├─ app/  → login, escritor, editor-nota, corrector, revisar,
│          admin, admin-contenido, audios-app
├─ assets/css/site.css   (público: tokens, tipografía, componentes)
├─ assets/css/app.css    (panel: layout de aplicación, tablas, chips)
├─ assets/js/site.js     (datos de maqueta + header y footer compartidos)
└─ assets/js/app.js      (usuarios, roles, menú lateral, barra de flujo)
```

El header y el footer se generan desde `site.js`, así que se editan en un solo lugar
y se actualizan en todas las páginas.

## Qué hay que cambiar cuando llegue la info real

Todo el contenido de relleno está en `assets/js/site.js` y `assets/js/app.js`:

- `SITE.nombre` y `SITE.canalTwitch` — nombre del canal y usuario de Twitch.
- `SITE.redes` — enlaces reales (aparecen en header, footer y contacto).
- `COLUMNAS` — nombre, bajada y quién conduce cada columna.
- `NOTAS`, `AUDIOS`, `SPONSORS` — contenido de ejemplo.
- `USUARIOS` — equipo real con sus roles.
- El logotipo vive sólo en `renderHeader()` / `renderFooter()` de `site.js`.

### Embed de Twitch

Twitch exige que el parámetro `parent=` coincida con el dominio que sirve la página, y
desde `file://` o `localhost` devuelve una pantalla negra de error. Está resuelto en
`renderTwitch()` (`site.js`): el iframe se inserta sólo cuando el sitio corre en un
dominio real —y ahí `parent=` sale del host automáticamente—; en local queda el cartel
con el enlace a Twitch. Al publicar hay que registrar el dominio final en Twitch, con y
sin `www.`.

## Lo que falta definir

- Nombre y marca definitivos del canal (la maqueta usa "Decime la Verdad").
- Textos, fotos y logos reales de sponsors.
- Si la transcripción se hace con un servicio automático y cuál.
- Si el sitio se hace sobre un CMS o a medida (esto es sólo la maqueta visual).
