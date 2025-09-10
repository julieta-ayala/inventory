""" text_ processor.py
Procesamiento de texto extraído de recibos
"""
from sams_processor import process_sams_text

def process_text(path: str, store: str) -> str:
    switch.get(store, default)(path)

def default() -> str:
    print("   Unsupported store")

switch = {
    "sams": process_sams_text,
}