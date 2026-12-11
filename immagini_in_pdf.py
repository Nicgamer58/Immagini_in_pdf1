import argparse
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps

ESTENSIONI = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tif", ".tiff"}


def chiave_naturale(p: Path):
    # ordina "img2" prima di "img10"
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def trova_immagini(cartella: Path):
    return sorted(
        (p for p in cartella.iterdir() if p.suffix.lower() in ESTENSIONI),
        key=chiave_naturale,
    )


def immagini_in_pdf(cartella, output="output.pdf") -> int:
    cartella = Path(cartella)
    if not cartella.is_dir():
        raise FileNotFoundError(f"Cartella non trovata: {cartella}")

    percorsi = trova_immagini(cartella)
    if not percorsi:
        raise ValueError("Nessuna immagine trovata.")

    pagine = []
    for p in percorsi:
        img = ImageOps.exif_transpose(Image.open(p))  # rispetta la rotazione dei JPG
        pagine.append(img.convert("RGB"))  # il PDF non supporta alpha/palette

    pagine[0].save(output, save_all=True, append_images=pagine[1:])
    return len(pagine)


def main():
    ap = argparse.ArgumentParser(description="Unisce le immagini di una cartella in un PDF.")
    ap.add_argument("cartella", help="cartella con le immagini")
    ap.add_argument("-o", "--output", default="output.pdf", help="file PDF di output")
    args = ap.parse_args()
    try:
        n = immagini_in_pdf(args.cartella, args.output)
    except (FileNotFoundError, ValueError) as e:
        sys.exit(str(e))
    print(f"Creato {args.output} con {n} pagine.")


if __name__ == "__main__":
    main()
