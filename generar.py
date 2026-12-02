"""Arma catalogo.js a partir de las carpetas dentro de img/.

Cada carpeta de img/ es un estilo y cada foto dentro de ella es una taza.
El nombre de la taza sale del nombre del archivo:
    "PikachuImpact.jpg" -> "Pikachu Impact",  "taza_roja.jpg" -> "Taza Roja"

Opcional: un archivo info.txt dentro de la carpeta con datos para todo el estilo:
    descripcion: Diseños de acción a todo color
    precio: 180
    capacidad: 325 ml

Uso:  python generar.py
(GitHub lo corre solo cada vez que subes cambios.)
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).parent
IMG = RAIZ / "img"
EXTENSIONES = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".jfif"}


def nombre_bonito(stem: str) -> str:
    texto = re.sub(r"[_\-]+", " ", stem)
    texto = re.sub(r"(?<=[a-záéíóúñ])(?=[A-ZÁÉÍÓÚÑ0-9])", " ", texto)
    texto = re.sub(r"(?<=[A-ZÁÉÍÓÚÑ])(?=[A-ZÁÉÍÓÚÑ][a-záéíóúñ])", " ", texto)  # "YAmigos" -> "Y Amigos"
    return " ".join(p[:1].upper() + p[1:] for p in texto.split())


def leer_info(carpeta: Path) -> dict:
    info = {}
    archivo = carpeta / "info.txt"
    if archivo.exists():
        for linea in archivo.read_text(encoding="utf-8-sig").splitlines():
            if ":" in linea and not linea.strip().startswith("#"):
                clave, valor = linea.split(":", 1)
                info[clave.strip().lower()] = valor.strip()
    return info


def main() -> None:
    # .jfif es JPEG con otra extensión; se renombra a .jpg para que todos los navegadores la muestren.
    for f in IMG.rglob("*"):
        if f.suffix.lower() == ".jfif" and not f.with_suffix(".jpg").exists():
            f.rename(f.with_suffix(".jpg"))

    estilos = []
    for carpeta in sorted(p for p in IMG.iterdir() if p.is_dir()):
        info = leer_info(carpeta)
        fotos = sorted(
            (f for f in carpeta.iterdir() if f.suffix.lower() in EXTENSIONES),
            key=lambda f: f.name.lower(),
        )
        if not fotos:
            continue
        precio = info.get("precio", "").replace("$", "").replace(",", "")
        estilos.append({
            "estilo": nombre_bonito(carpeta.name),
            "descripcion": info.get("descripcion", ""),
            "precio": float(precio) if precio else None,
            "capacidad": info.get("capacidad", ""),
            "tazas": [
                {"nombre": nombre_bonito(f.stem), "imagen": f.relative_to(RAIZ).as_posix()}
                for f in fotos
            ],
        })

    contenido = (
        "// Archivo generado por generar.py a partir de las carpetas de img/. No lo edites a mano.\n"
        f"const CATALOGO = {json.dumps(estilos, ensure_ascii=False, indent=2)};\n"
    )
    (RAIZ / "catalogo.js").write_text(contenido, encoding="utf-8")
    total = sum(len(e["tazas"]) for e in estilos)
    print(f"catalogo.js: {len(estilos)} estilos, {total} tazas")


if __name__ == "__main__":
    main()
