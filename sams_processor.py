""" sams_processor.py
Módulo para procesar recibos de Sams.
"""

import re
import pandas as pd

def get_clean_lines(text) -> list[str]:
    """
    Split the input text into lines, remove leading and trailing whitespace,
    and filter out empty lines.
    """
    lines = text.splitlines()
    return [line.strip() for line in lines if line.strip()]

def filter_product_lines(lines) -> list[str]:
    """
    Filter out lines that contain any of the exclude keywords.
    """
    exclude_keywords = [
        "SUBTOTAL", "TOTAL", "CAMBIO", "TARJETA", "CUENTA", "IVA", "IEPS",
        "AUTORIZACION", "AFILIACIÓN", "AID", "AFILIACION", "RFC", "PESOS",
        "SOCIO", "IMPORTE", "BANCOMER", "REGIMEN", "EFECTOS", "FACTURA",
        "VALOR", "VISITA", "COMPROBANTE", "TICKET"
    ]

    return [
        line for line in lines
        if not any(keyword in line.upper() for keyword in exclude_keywords)
    ]

def nomalize_line(line: str) -> str:
    """
    Normalize text by:
    1. Deleting non-ASCII characters (misrecognized accents, weird OCR symbols)
    2. Replacing commas with dots
    3. Deleting spaces between digits
    """
    ascii = re.sub(r"[^\x00-\x7F]+", "", line)
    dots = ascii.replace(",", ".")
    return re.sub(r"(\d)\s+(\d)", r"\1\2", dots)

def is_quantity_price_total_pattern(line: str) -> str | None:
    """
    Identify if the line matches the quantity + unit price + total price pattern.
    Example: 2 X $172.89 $345.78
    """
    return re.search(
        r"(?P<cantidad>\d+)\s*[xX]\s*\$?(?P<unitario>\d+[\.,]\d{2})\s*\$\s*(?P<total>\d+[\.,]\d{2})",
        line)

def is_code_description_price_pattern(line: str) -> str | None:
    """
    Identify if the line matches the product code + description + price pattern.
    Example: 981035987 FEBREZE 3PK $203.58
    """
    return re.search(
        r"^(?P<codigo>\d{6,})\s+(?P<descripcion>.+?)\s+\$\s*(?P<precio>\d+[\.,]\d{2})[A-Z]*$",
        line)

def is_code_description_pattern(line: str) -> str | None:
    """
    Identify if the line matches the product code + description pattern.
    Example: 981035987 FEBREZE 3PK
    """
    return re.search(
        r"^(?P<codigo>\d{6,})\s+(?P<descripcion>.+?)$",
        line)

def is_discount_pattern(line: str) -> str | None:
    """
    Identify if the line matches a discount pattern.
    Example: Cuponera $ -20.00
    """
    return re.search(
        r"^(?P<tipo_descuento>Cuponera|Promocion Especial|romocion).*?\$\s*-?(?P<descuento>\d+[\.,]\d{2})",
        line, re.IGNORECASE)

def get_product_lines(text):
    product_lines = []
    
    patterns = [
        is_code_description_pattern,
        is_quantity_price_total_pattern,
        is_code_description_price_pattern,
        is_discount_pattern,
    ]
    
    clean_lines = get_clean_lines(text)
    filtered = filter_product_lines(clean_lines)
    
    for line in filtered:
        normalized = nomalize_line(line)
        for checker in patterns:
            if checker(normalized):
                product_lines.append(normalized)
                break

    return product_lines

def process_sams_text(path_txt: str):
    with open(path_txt, "r", encoding="utf-8") as f:
        text = f.read()

    products = get_product_lines(text)
    print(products)

    