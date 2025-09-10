
"""inventory.py
Punto de entrada del programa. Descarga un recibo desde Google Drive y procesa su texto.
Uso:
    python inventory.py --carpeta "Inventario" --recibo "recibo"
"""
from __future__ import annotations

import os
import argparse

from file_manager import get_file
from text_extractor import extract_text
from text_processor import process_text

def main() -> None:
    parser = argparse.ArgumentParser(description="Descargar un recibo de Google Drive y extraer su texto via OCR.")
    parser.add_argument("--folder", required=True, help="Nombre de la carpeta en Google Drive (exacto).")
    parser.add_argument("--receipt", required=True, help="Parte del nombre del archivo de recibo a buscar.")
    parser.add_argument("--store", required=True, help="Nombre de la tenda a la que pertenece el recibo.")
    args = parser.parse_args()

    # print("1️⃣  Obteniendo recibo de Google Drive...")
    # file_path = get_file(args.folder, args.receipt)

    # print("2️⃣  Extrayendo texto ...")
    # text_path = extract_text(file_path)
    # print(f"✅ Texto extraído y guardado en: {text_path}")

    print("3️⃣  Procesando texto ...")
    text_path = "textos/sams_10_8_25.txt"
    processed_text = process_text(text_path, args.store)

if __name__ == "__main__":
    main()
