"""
intercalar_pdf.py
-----------------
Combina dos PDFs: uno con páginas impares (1,3,5...) y otro con páginas pares (2,4,6...)
generando un único PDF con las páginas en orden correcto.

Uso:
    python intercalar_pdf.py impares.pdf pares.pdf -o resultado.pdf

Requisitos:
    pip install pypdf
"""

import argparse
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def intercalar_pdfs(pdf_impares: str, pdf_pares: str, salida: str, invertir_pares: bool = False) -> None:
    """
    Intercala las páginas de dos PDFs.

    Args:
        pdf_impares:   Ruta al PDF con páginas impares (1, 3, 5...)
        pdf_pares:     Ruta al PDF con páginas pares (2, 4, 6...)
        salida:        Ruta del PDF de salida
        invertir_pares: Si el PDF de pares está en orden inverso (escaneado al revés),
                        lo invierte antes de intercalar.
    """
    lector_impares = PdfReader(pdf_impares)
    lector_pares   = PdfReader(pdf_pares)

    paginas_impares = list(lector_impares.pages)
    paginas_pares   = list(lector_pares.pages)

    total_impares = len(paginas_impares)
    total_pares   = len(paginas_pares)
    total_paginas = total_impares + total_pares

    print(f"  PDF impares : {total_impares} páginas  →  {pdf_impares}")
    print(f"  PDF pares   : {total_pares} páginas  →  {pdf_pares}")
    print(f"  Total final : {total_paginas} páginas")

    if abs(total_impares - total_pares) > 1:
        print(f"\n⚠️  Advertencia: la diferencia entre archivos es de "
              f"{abs(total_impares - total_pares)} páginas. "
              f"Verifica que los PDFs sean correctos.")

    writer = PdfWriter()

    # Intercalar: impar[i] hacia adelante, par[i] hacia atrás (si --invertir-pares)
    for i in range(max(total_impares, total_pares)):
        if i < total_impares:
            writer.add_page(paginas_impares[i])
        if i < total_pares:
            idx_par = (total_pares - 1 - i) if invertir_pares else i
            writer.add_page(paginas_pares[idx_par])

    with open(salida, "wb") as f:
        writer.write(f)

    print(f"\n✅ Archivo generado: {salida}")


def main():
    parser = argparse.ArgumentParser(
        description="Intercala un PDF de páginas impares con uno de páginas pares."
    )
    parser.add_argument("impares", help="PDF con páginas impares (1, 3, 5...)")
    parser.add_argument("pares",   help="PDF con páginas pares (2, 4, 6...)")
    parser.add_argument(
        "-o", "--output",
        default="resultado.pdf",
        help="Nombre del PDF de salida (default: resultado.pdf)"
    )
    parser.add_argument(
        "--invertir-pares",
        action="store_true",
        help="Invierte el orden del PDF de pares (útil si fue escaneado al revés)"
    )

    args = parser.parse_args()

    # Validaciones
    for ruta in [args.impares, args.pares]:
        if not Path(ruta).exists():
            print(f"❌ Error: no se encuentra el archivo '{ruta}'")
            sys.exit(1)
        if not ruta.lower().endswith(".pdf"):
            print(f"❌ Error: '{ruta}' no parece ser un PDF")
            sys.exit(1)

    print("\n📄 Intercalando PDFs...\n")
    intercalar_pdfs(args.impares, args.pares, args.output, args.invertir_pares)


if __name__ == "__main__":
    main()
