/* ==========================================================================
   Panel de redacción — datos y estructura compartida.
   El rol activo se guarda en localStorage para poder recorrer la maqueta
   como admin, corrector o escritor sin backend.
   ========================================================================== */

const USUARIOS = [
  { id: "u1", nombre: "Ana Admin",      email: "ana@decimelaverdad.com",    roles: ["admin"],                  estado: "activo",    alta: "2026-01-12" },
  { id: "u2", nombre: "Autor Uno",      email: "uno@decimelaverdad.com",    roles: ["escritor"],               estado: "activo",    alta: "2026-02-03", columna: "migaja" },
  { id: "u3", nombre: "Autora Dos",     email: "dos@decimelaverdad.com",    roles: ["escritor"],               estado: "activo",    alta: "2026-02-03", columna: "operacion-circo" },
  { id: "u4", nombre: "Autor Tres",     email: "tres@decimelaverdad.com",   roles: ["escritor"],               estado: "activo",    alta: "2026-03-15", columna: "epa" },
  { id: "u5", nombre: "Autora Cuatro",  email: "cuatro@decimelaverdad.com", roles: ["escritor", "corrector"],  estado: "activo",    alta: "2026-03-15", columna: "vegetalitos" },
  { id: "u6", nombre: "Carla Correc",   email: "carla@decimelaverdad.com",  roles: ["corrector"],              estado: "activo",    alta: "2026-04-01" },
  { id: "u7", nombre: "Nuevo Invitado", email: "invitado@correo.com",       roles: ["escritor"],               estado: "invitado",  alta: "2026-07-26" },
  { id: "u8", nombre: "Ex Colaborador", email: "ex@correo.com",             roles: ["escritor"],               estado: "suspendido", alta: "2026-01-20" }
];

/* Permisos por rol: lo que el panel deja hacer a cada uno. */
const PERMISOS = {
  escritor:  ["Crear y editar sus propias notas", "Enviar a corrección", "Ver devoluciones", "Subir audios propios"],
  corrector: ["Ver la cola de corrección", "Comentar y pedir cambios", "Aprobar notas", "Editar transcripciones y resúmenes"],
  admin:     ["Todo lo anterior", "Alta y baja de usuarios y roles", "Crear y editar columnas", "Cargar sponsors", "Publicar y armar la portada"]
};

const ROL_LABEL = { admin: "Administración", corrector: "Corrección", escritor: "Redacción" };

const rolActual = () => localStorage.getItem("dlv_rol") || "admin";
const setRol = (r) => { localStorage.setItem("dlv_rol", r); location.reload(); };

/* Menú por rol: cada persona sólo ve lo suyo. */
const MENU = {
  escritor: [
    ["escritor.html", "Mis notas", "escritor"],
    ["editor-nota.html", "Nueva nota", "editor"],
    ["audios-app.html", "Mis audios", "audios"]
  ],
  corrector: [
    ["corrector.html", "Cola de corrección", "corrector"],
    ["revisar.html", "Revisar nota", "revisar"],
    ["audios-app.html", "Audios y transcripciones", "audios"]
  ],
  admin: [
    ["admin.html", "Usuarios y roles", "admin"],
    ["corrector.html", "Cola de corrección", "corrector"],
    ["escritor.html", "Todas las notas", "escritor"],
    ["admin-contenido.html", "Columnas, sponsors y portada", "contenido"],
    ["audios-app.html", "Audios y transcripciones", "audios"]
  ]
};

function renderSide() {
  const slot = document.querySelector("#app-side");
  if (!slot) return;
  const rol = rolActual();
  const actual = document.body.dataset.page || "";
  const yo = USUARIOS.find(u => u.roles.includes(rol)) || USUARIOS[0];

  slot.innerHTML = `
    <a class="logo" href="../index.html">Decime la <span>Verdad</span></a>
    <p class="side__role">Panel · ${ROL_LABEL[rol]}</p>

    <h5>Trabajo</h5>
    <nav>
      ${MENU[rol].map(([h, t, k]) =>
        `<a href="${h}"${k === actual ? ' aria-current="page"' : ""}>${t}</a>`).join("")}
    </nav>

    <h5>Sitio</h5>
    <nav>
      <a href="../index.html">Ver el sitio público</a>
      <a href="../envivo.html">En vivo</a>
    </nav>

    <div class="side__foot">
      <b style="color:#fff">${yo.nombre}</b>
      <p style="margin:2px 0 12px;color:#8d8d8d;font-size:12px">${yo.email}</p>
      <label style="display:block;font-size:12px;color:#8d8d8d;margin-bottom:6px">
        Ver la maqueta como:
      </label>
      <select id="rolSwitch" style="width:100%;background:#232323;color:#fff;border:1px solid #3a3a3a;padding:7px">
        ${Object.keys(ROL_LABEL).map(r =>
          `<option value="${r}"${r === rol ? " selected" : ""}>${ROL_LABEL[r]}</option>`).join("")}
      </select>
      <a href="login.html" style="display:inline-block;margin-top:14px;font-size:13px">Cerrar sesión</a>
    </div>`;

  document.querySelector("#rolSwitch").addEventListener("change", (e) => setRol(e.target.value));
}

/** Barra de flujo editorial, resaltando el estado actual. */
function flowHTML(estado) {
  const pasos = ["borrador", "revision", "correcciones", "aprobada", "publicada"];
  return `<div class="flow">` + pasos.map((p, i) =>
    `<span class="${p === estado ? "on" : ""}">${ESTADOS[p].label}</span>` +
    (i < pasos.length - 1 ? `<i>›</i>` : "")
  ).join("") + `</div>`;
}

document.addEventListener("DOMContentLoaded", () => {
  renderSide();
  if (typeof window.appInit === "function") window.appInit();
});
