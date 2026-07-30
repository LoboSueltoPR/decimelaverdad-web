# -*- coding: utf-8 -*-
"""
Capturas del sitio con Chrome headless, para incrustar en el PDF de la propuesta.

Requiere el server local levantado sobre la carpeta del sitio:
    python -m http.server 4325 --directory C:\\Users\\RegionSistemas\\Desktop\\decimelaverdad-web
Después: python generar-pdf.py
"""

import os
import subprocess
import sys

from PIL import Image

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE = "http://localhost:4325"
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "capturas")

# nombre, ruta, ancho y alto de ventana
TOMAS = [
    ("portada",         "/index.html",                 1280, 800),
    ("envivo",          "/envivo.html",                1280, 720),
    ("columna",         "/columna.html?c=migaja",      1280, 850),
    ("nota",            "/nota.html?id=n1",            1280, 760),
    ("audio",           "/audio.html?id=a2",           1280, 840),
    ("panel-escritor",  "/app/escritor.html",          1440, 820),
    ("panel-corrector", "/app/corrector.html",         1440, 860),
    ("panel-editor",    "/app/editor-nota.html?id=n8", 1440, 860),
    ("panel-admin",     "/app/admin.html",             1440, 985),
    ("panel-audios",    "/app/audios-app.html",        1440, 860),
]


def recortar_blanco_abajo(ruta, margen=28):
    """Saca el blanco muerto del pie de la captura, dejando un margen chico."""
    img = Image.open(ruta).convert("RGB")
    w, h = img.size
    primera_blanca = h
    for y in range(h - 1, -1, -1):
        colores = img.crop((0, y, w, y + 1)).getcolors(maxcolors=w)
        if colores and len(colores) == 1 and colores[0][1] == (255, 255, 255):
            primera_blanca = y
        else:
            break
    if primera_blanca < h - margen:
        img.crop((0, 0, w, min(h, primera_blanca + margen))).save(ruta)
        return True
    return False


def main():
    os.makedirs(DEST, exist_ok=True)
    for nombre, ruta, w, h in TOMAS:
        salida = os.path.join(DEST, nombre + ".png")
        cmd = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
               "--force-device-scale-factor=2",
               "--window-size=%d,%d" % (w, h),
               "--virtual-time-budget=6000",
               "--screenshot=" + salida,
               BASE + ruta]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if not os.path.exists(salida):
            print("%-16s FALLO" % nombre)
            print(r.stdout[-400:], r.stderr[-400:], file=sys.stderr)
            continue
        recortada = recortar_blanco_abajo(salida)
        print("%-16s OK%s %s" % (nombre, " (recortada)" if recortada else "",
                                 Image.open(salida).size))


if __name__ == "__main__":
    main()
