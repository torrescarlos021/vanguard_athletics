#!/usr/bin/env python3
"""
Optimiza las fotos de producto para el catálogo de Vanguard Athletics.

Recorta a 4:5, convierte a WebP y las deja en img/.
NUNCA agranda una foto: si el original es chico, se respeta su tamaño.
Agrandar solo infla el archivo e inventa píxeles que no existen.

Uso:
    python3 tools/optimizar.py fotos-originales/
    python3 tools/optimizar.py fotos-originales/ --prefijo drop02
    python3 tools/optimizar.py fotos-originales/ --calidad 85 --ancho-max 1200

Requiere:
    pip install pillow
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Falta Pillow. Instálalo con:  pip install pillow")

# --- Ajustes que definen cómo se ve el catálogo. Si los cambias, ---
# --- vuelve a correr TODAS las fotos o el drop va a quedar disparejo. ---
PROPORCION = (4, 5)     # las tarjetas del sitio son 4:5
ANCHO_MAX = 900         # tope; nunca se agranda más allá del original
CALIDAD = 80            # WebP: 80 es el punto donde deja de notarse
CENTRADO = (0.5, 0.42)  # un pelo arriba del centro: la prenda no queda de panzazo

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic"}


def optimizar(origen: Path, destino: Path, ancho_max: int, calidad: int) -> tuple[int, int]:
    """Devuelve (bytes antes, bytes después)."""
    im = Image.open(origen)
    im = ImageOps.exif_transpose(im)   # respeta la rotación del celular
    im = im.convert("RGB")

    w, h = im.size
    tw = min(w, ancho_max)
    th = int(tw * PROPORCION[1] / PROPORCION[0])
    if th > h:                          # la foto es más ancha que alta: ajusta por altura
        th = h
        tw = int(th * PROPORCION[0] / PROPORCION[1])

    im = ImageOps.fit(im, (tw, th), Image.LANCZOS, centering=CENTRADO)
    im.save(destino, "WEBP", quality=calidad, method=6)

    return origen.stat().st_size, destino.stat().st_size


def main() -> None:
    ap = argparse.ArgumentParser(description="Optimiza fotos de producto para el catálogo.")
    ap.add_argument("carpeta", type=Path, help="carpeta con las fotos originales")
    ap.add_argument("--salida", type=Path, default=Path("img"), help="dónde dejarlas (default: img/)")
    ap.add_argument("--prefijo", default="", help="prefijo del nombre, ej. drop02 -> drop02-00.webp")
    ap.add_argument("--ancho-max", type=int, default=ANCHO_MAX)
    ap.add_argument("--calidad", type=int, default=CALIDAD)
    args = ap.parse_args()

    if not args.carpeta.is_dir():
        sys.exit(f"No encuentro la carpeta: {args.carpeta}")

    fotos = sorted(f for f in args.carpeta.iterdir() if f.suffix.lower() in EXTS)
    if not fotos:
        sys.exit(f"No hay fotos en {args.carpeta}")

    args.salida.mkdir(parents=True, exist_ok=True)

    total_antes = total_despues = 0
    for i, f in enumerate(fotos):
        nombre = f"{args.prefijo}-{i:02d}.webp" if args.prefijo else f"{i:02d}.webp"
        destino = args.salida / nombre
        try:
            antes, despues = optimizar(f, destino, args.ancho_max, args.calidad)
        except Exception as e:
            print(f"  !! {f.name}: {e}")
            continue
        total_antes += antes
        total_despues += despues
        print(f"  {f.name}  ->  {nombre}   {despues // 1024} KB")

    if not total_antes:
        sys.exit("No se pudo procesar ninguna foto.")

    ahorro = round(100 - 100 * total_despues / total_antes)
    print(f"\n{len(fotos)} fotos  |  {total_antes // 1024} KB -> {total_despues // 1024} KB  |  {ahorro}% menos")
    print(f"Listas en {args.salida}/. Ahora abre tools/seleccion.html para asignarlas.")


if __name__ == "__main__":
    main()
