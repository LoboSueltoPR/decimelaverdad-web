/* ==========================================================================
   Decime la Verdad — datos de maqueta + header/footer compartidos.
   Todo es contenido de relleno: se reemplaza cuando llegue el material real.
   No usa fetch, así que el sitio funciona abierto con doble clic (file://).
   ========================================================================== */

const SITE = {
  nombre: "Decime la Verdad",
  canalTwitch: "decimelaverdad",       // <- reemplazar por el canal real
  redes: [
    { nombre: "Twitch",    url: "#" },
    { nombre: "YouTube",   url: "#" },
    { nombre: "Instagram", url: "#" },
    { nombre: "X",         url: "#" },
    { nombre: "TikTok",    url: "#" },
    { nombre: "Spotify",   url: "#" }
  ]
};

/* Las cuatro columnas del programa. El slug es la clave de todo el sitio. */
const COLUMNAS = [
  {
    slug: "migaja",
    nombre: "Migaja",
    bajada: "Lo que sobra del discurso oficial. Economía cotidiana contada desde el mostrador.",
    conduce: "Autor Uno"
  },
  {
    slug: "operacion-circo",
    nombre: "Operación Circo",
    bajada: "La rosca política como espectáculo: quién arma la carpa y quién paga la entrada.",
    conduce: "Autora Dos"
  },
  {
    slug: "epa",
    nombre: "¡Epa!",
    bajada: "El bloque rápido: hallazgos, papelones y lo que pasó mientras mirabas para otro lado.",
    conduce: "Autor Tres"
  },
  {
    slug: "vegetalitos",
    nombre: "Vegetalitos is the new black",
    bajada: "Cultura, consumo y modas que se comen crudas. Con humor y sin dieta.",
    conduce: "Autora Cuatro"
  }
];

/* Notas de ejemplo. estado: publicada | aprobada | revision | correcciones | borrador */
const NOTAS = [
  { id: "n1", titulo: "El precio del pan como termómetro", volanta: "Migaja / Inflación", columna: "migaja", autor: "Autor Uno", fecha: "2026-07-28", estado: "publicada", destacada: true,
    bajada: "Un recorrido por cinco panaderías del conurbano para entender qué mide realmente el índice." },
  { id: "n2", titulo: "La carpa se arma de noche", volanta: "Operación Circo / Rosca", columna: "operacion-circo", autor: "Autora Dos", fecha: "2026-07-27", estado: "publicada",
    bajada: "Reunión a puertas cerradas, tres nombres y una foto que nadie quiso sacarse." },
  { id: "n3", titulo: "Diez cosas que pasaron mientras dormías", volanta: "¡Epa! / Resumen", columna: "epa", autor: "Autor Tres", fecha: "2026-07-27", estado: "publicada",
    bajada: "El bloque rápido de la semana, sin anestesia y en orden de aparición." },
  { id: "n4", titulo: "La ensalada como signo de estatus", volanta: "Vegetalitos / Consumo", columna: "vegetalitos", autor: "Autora Cuatro", fecha: "2026-07-26", estado: "publicada",
    bajada: "Cómo un plato de hojas verdes pasó de castigo a símbolo de clase." },
  { id: "n5", titulo: "Changuito lleno, bolsillo vacío", volanta: "Migaja / Supermercados", columna: "migaja", autor: "Autor Uno", fecha: "2026-07-25", estado: "publicada",
    bajada: "Comparamos el mismo changuito en cuatro cadenas durante seis semanas." },
  { id: "n6", titulo: "El acto que nadie pidió", volanta: "Operación Circo / Campaña", columna: "operacion-circo", autor: "Autora Dos", fecha: "2026-07-24", estado: "publicada",
    bajada: "Escenario, banderas y 400 personas: la aritmética real de una convocatoria." },
  { id: "n7", titulo: "El ranking de los papelones", volanta: "¡Epa! / Semana", columna: "epa", autor: "Autor Tres", fecha: "2026-07-23", estado: "revision",
    bajada: "Borrador enviado a corrección: falta chequear dos datos del punto 4." },
  { id: "n8", titulo: "Nadie sabe hervir una remolacha", volanta: "Vegetalitos / Cocina", columna: "vegetalitos", autor: "Autora Cuatro", fecha: "2026-07-23", estado: "correcciones",
    bajada: "Devuelta por corrección: revisar título y citar la fuente del estudio." },
  { id: "n9", titulo: "Lo que dejó el mostrador", volanta: "Migaja / Crónica", columna: "migaja", autor: "Autor Uno", fecha: "2026-07-22", estado: "aprobada",
    bajada: "Aprobada por corrección, esperando programación de publicación." },
  { id: "n10", titulo: "Apuntes sueltos de una tarde larga", volanta: "Sin definir", columna: "epa", autor: "Autor Tres", fecha: "2026-07-21", estado: "borrador",
    bajada: "Borrador propio, todavía sin enviar." }
];

/* Audios del programa: cada uno con transcripción y resumen editable. */
const AUDIOS = [
  { id: "a1", titulo: "Programa completo — jueves 24/7", fecha: "2026-07-24", duracion: "1:12:40", columna: "programa",
    resumen: "Editorial de apertura sobre paritarias, entrevista con una fuente del sector y el bloque de ¡Epa!" },
  { id: "a2", titulo: "Migaja — el bloque del pan", fecha: "2026-07-24", duracion: "18:05", columna: "migaja",
    resumen: "Recorrido por precios de panificados y la diferencia entre índice oficial y mostrador." },
  { id: "a3", titulo: "Operación Circo — la previa del acto", fecha: "2026-07-22", duracion: "22:31", columna: "operacion-circo",
    resumen: "Quiénes financian el acto, qué se negoció antes y qué quedó fuera de cámara." },
  { id: "a4", titulo: "Vegetalitos — especial verdulería", fecha: "2026-07-19", duracion: "26:14", columna: "vegetalitos",
    resumen: "De la huerta al feed: cómo se construye el precio de lo que llamamos saludable." }
];

const SPONSORS = [
  { nombre: "Sponsor Uno", plan: "Principal" },
  { nombre: "Sponsor Dos", plan: "Principal" },
  { nombre: "Sponsor Tres", plan: "Bloque" },
  { nombre: "Sponsor Cuatro", plan: "Bloque" },
  { nombre: "Sponsor Cinco", plan: "Apoyo" },
  { nombre: "Sponsor Seis", plan: "Apoyo" }
];

/* Estados editoriales: una sola definición para todo el sitio y el panel. */
const ESTADOS = {
  borrador:     { label: "Borrador",      color: "#767674" },
  revision:     { label: "En revisión",   color: "#b26a00" },
  correcciones: { label: "Correcciones",  color: "#c0392b" },
  aprobada:     { label: "Aprobada",      color: "#1d7a4c" },
  publicada:    { label: "Publicada",     color: "#2b1fd0" }
};

/* -------------------------------------------------------------------------
   Helpers
   ---------------------------------------------------------------------- */

const $ = (sel, ctx = document) => ctx.querySelector(sel);
const $$ = (sel, ctx = document) => [...ctx.querySelectorAll(sel)];

/** Prefijo de rutas: las páginas del panel viven en /app y necesitan "../". */
const BASE = document.body.dataset.base || "";

const colBySlug = (slug) => COLUMNAS.find((c) => c.slug === slug) || { nombre: "Sin columna", slug: "" };

const fechaLarga = (iso) => {
  const [y, m, d] = iso.split("-").map(Number);
  const meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
                 "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
  return `${d} de ${meses[m - 1]} de ${y}`;
};

const qs = (key) => new URLSearchParams(location.search).get(key);

/** Chip de estado editorial — el mismo componente en escritor, corrector y admin. */
function chipEstado(estado) {
  const e = ESTADOS[estado] || ESTADOS.borrador;
  return `<span class="chip" style="--chip:${e.color}">${e.label}</span>`;
}

/** Tarjeta de nota reutilizable. */
function cardNota(n, variante = "") {
  const col = colBySlug(n.columna);
  return `
    <a class="card ${variante}" href="${BASE}nota.html?id=${n.id}">
      <div class="card__media"><div class="ph">Foto ${col.nombre}</div></div>
      <p class="kicker">${n.volanta}</p>
      <h3 class="card__title">${n.titulo}</h3>
      <p class="card__sub">${n.bajada}</p>
      <p class="byline">Por: <b>${n.autor}</b> · ${fechaLarga(n.fecha)}</p>
    </a>`;
}

/* -------------------------------------------------------------------------
   Header y footer compartidos
   ---------------------------------------------------------------------- */

function renderHeader() {
  const slot = $("#site-header");
  if (!slot) return;
  const actual = document.body.dataset.page || "";
  const nav = [
    ["index.html", "Portada", "home"],
    ["programa.html", "El programa", "programa"],
    ["columna.html?c=migaja", "Columnas", "columnas"],
    ["audios.html", "Audios", "audios"],
    ["sponsors.html", "Sponsors", "sponsors"],
    ["contacto.html", "Contacto", "contacto"]
  ];

  slot.innerHTML = `
  <div class="topbar">
    <div class="wrap topbar__inner">
      <span class="topbar__tagline">Periodismo y streaming · Buenos Aires</span>
      <ul class="social">
        ${SITE.redes.map((r) => `<li><a href="${r.url}">${r.nombre}</a></li>`).join("")}
      </ul>
    </div>
  </div>
  <header class="header">
    <div class="wrap header__inner">
      <a class="logo" href="${BASE}index.html">Decime la <span>Verdad</span></a>
      <nav class="nav">
        ${nav.map(([href, txt, key]) =>
          `<a href="${BASE}${href}"${key === actual ? ' aria-current="page"' : ""}>${txt}</a>`).join("")}
      </nav>
      <div style="display:flex;gap:10px;align-items:center">
        <a class="btn btn--live btn--sm" href="${BASE}envivo.html"><span class="dot dot--on"></span> En vivo</a>
        <a class="btn btn--sm btn-ingresar" href="${BASE}app/login.html">Ingresar</a>
      </div>
    </div>
  </header>`;
}

function renderFooter() {
  const slot = $("#site-footer");
  if (!slot) return;
  slot.innerHTML = `
  <footer class="footer">
    <div class="wrap">
      <div class="footer__grid">
        <div>
          <a class="logo" href="${BASE}index.html">Decime la <span>Verdad</span></a>
          <p style="margin-top:14px;max-width:34ch">
            Streaming y periodismo escrito. Transmitimos en vivo y publicamos las notas
            del equipo, con corrección editorial antes de cada publicación.
          </p>
          <ul class="social" style="margin-top:16px">
            ${SITE.redes.map((r) => `<li><a href="${r.url}">${r.nombre}</a></li>`).join("")}
          </ul>
        </div>
        <div>
          <h4>Columnas</h4>
          <ul>${COLUMNAS.map((c) =>
            `<li><a href="${BASE}columna.html?c=${c.slug}">${c.nombre}</a></li>`).join("")}</ul>
        </div>
        <div>
          <h4>Secciones</h4>
          <ul>
            <li><a href="${BASE}programa.html">El programa</a></li>
            <li><a href="${BASE}envivo.html">En vivo</a></li>
            <li><a href="${BASE}audios.html">Audios y transcripciones</a></li>
            <li><a href="${BASE}sponsors.html">Sponsors</a></li>
          </ul>
        </div>
        <div>
          <h4>Equipo</h4>
          <ul>
            <li><a href="${BASE}contacto.html">Contacto</a></li>
            <li><a href="${BASE}app/login.html">Acceso redacción</a></li>
            <li><a href="${BASE}sponsors.html#pauta">Pauta y auspicios</a></li>
          </ul>
        </div>
      </div>
      <div class="footer__note">
        <span>© 2026 Decime la Verdad. Todos los derechos reservados.</span>
        <span>Maqueta de prototipo — contenido de relleno.</span>
      </div>
    </div>
  </footer>`;
}

/* -------------------------------------------------------------------------
   Bloques que se repiten en varias páginas
   ---------------------------------------------------------------------- */

function renderSponsorStrip() {
  $$("[data-sponsors]").forEach((el) => {
    el.innerHTML = `
      <div class="wrap">
        <p class="kicker kicker--muted center" style="margin-bottom:18px">Con el apoyo de</p>
        <div class="sponsor-row">
          ${SPONSORS.map((s) => `<a class="sponsor-logo" href="${BASE}sponsors.html">${s.nombre}</a>`).join("")}
        </div>
      </div>`;
  });
}

/**
 * Embed de Twitch. El parámetro parent= tiene que coincidir con el dominio que sirve
 * la página: desde file://, localhost o un host no registrado, Twitch devuelve una
 * pantalla negra de error. Por eso el iframe se inserta sólo cuando la página corre
 * en un dominio real; mientras se trabaja local queda el cartel de referencia.
 */
function renderTwitch() {
  $$("[data-twitch]").forEach((el) => {
    const canal = el.dataset.twitch || SITE.canalTwitch;
    const host = location.hostname;
    const esLocal = !host || host === "localhost" || host === "127.0.0.1" || host.endsWith(".local");
    const ok = location.protocol.startsWith("http") && !esLocal;

    el.innerHTML = `
      <div class="embed__fallback">
        <span class="tag tag--filled">Embed de Twitch</span>
        <p style="margin:0;max-width:44ch">
          Canal <b>twitch.tv/${canal}</b>. El reproductor carga cuando el sitio está
          publicado en su dominio, porque Twitch exige que <code>parent=</code> coincida.
        </p>
        <a class="btn btn--sm" style="border-color:#666;color:#fff" href="https://twitch.tv/${canal}">Ver en Twitch</a>
      </div>`;

    if (!ok) return;
    const iframe = document.createElement("iframe");
    // Al publicar: registrar el dominio final en Twitch, con y sin www.
    iframe.src = `https://player.twitch.tv/?channel=${canal}&parent=${host}&muted=true`;
    iframe.allowFullscreen = true;
    iframe.title = `Streaming en vivo de ${canal}`;
    el.appendChild(iframe);
  });
}

document.addEventListener("DOMContentLoaded", () => {
  renderHeader();
  renderFooter();
  renderSponsorStrip();
  renderTwitch();
  // Cada página puede definir su propio init.
  if (typeof window.pageInit === "function") window.pageInit();
});
