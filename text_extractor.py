
"""text_extractor.py
Extracción de texto de recibos (imagen o PDF)
"""
from __future__ import annotations

import os
from typing import Optional
from PIL import Image
from pdf2image import convert_from_path
import pytesseract

OUTPUR_DIR = "textos"
LANG = "spa"    # Idioma por defecto para OCR

def _resolve_poppler_path() -> Optional[str]:
    if os.name == "nt":
        return os.environ.get("POPPLER_PATH")
    return None

def extract_text_from_image(image_path: str, lang: str = LANG) -> str:
    image = Image.open(image_path)
    return pytesseract.image_to_string(image, lang=lang)

def extract_text_from_pdf(pdf_path: str, lang: str = LANG, dpi: int = 300) -> str:
    images = convert_from_path(pdf_path, dpi=dpi, poppler_path=_resolve_poppler_path())
    chunks = []
    for i, image in enumerate(images, start=1):
        text = pytesseract.image_to_string(image, lang=lang)
        chunks.append(f"--- Página {i} ---\n{text}")
    return "\n".join(chunks)

def save_text(text: str, output_dir: str, original_filename: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    base = os.path.splitext(os.path.basename(original_filename))[0]
    out_path = os.path.join(output_dir, f"{base}.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return out_path

def extract_text(input_path: str) -> str:
    if input_path.lower().endswith(".pdf"):
        print("    Extrayendo texto de archivo PDF...")
        text = extract_text_from_pdf(input_path)
    else:
        print("    Extrayendo texto de imagen...")
        text = extract_text_from_image(input_path)
    print("    Guardando texto extraído...")
    return save_text(text, OUTPUR_DIR, input_path)
