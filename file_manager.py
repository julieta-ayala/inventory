
"""file_manager.py
Autenticación con Google Drive, búsqueda y descarga de archivos
"""
from __future__ import annotations

import os
import io
from typing import Dict, Any
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build, Resource
from googleapiclient.http import MediaIoBaseDownload

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

def get_file(folder_name: str, filename: str) -> str:
    print("    Autenticando con Google Drive...")
    service = auth_google_drive()

    print(f"    Buscando archivo en la carpeta '{folder_name}' que contenga '{filename}'...")
    archivo = find_file(service, folder_name, filename)
    
    print(f"    Descargando archivo...")
    nombre_original = archivo["name"]
    ruta_descarga = os.path.join("descargas/", nombre_original)
    ruta_final = download_file(service, archivo['id'], ruta_descarga)
    
    print(f"    Archivo descargado en: {ruta_final}")
    return ruta_final


def auth_google_drive() -> Resource:
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    else:
        flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return build('drive', 'v3', credentials=creds)


def find_file(service: Resource, folder_name: str, filename: str) -> Dict[str, Any]:
    results = service.files().list(
        q=f"name='{folder_name}' and mimeType='application/vnd.google-apps.folder'",
        fields="files(id, name)"
    ).execute()
    folders = results.get('files', [])
    if not folders:
        raise FileNotFoundError(f"Carpeta no encontrada: {folder_name}")
    folder_id = folders[0]['id']

    results = service.files().list(
        q=f"'{folder_id}' in parents and name contains '{filename}'",
        fields="files(id, name, mimeType)"
    ).execute()
    files = results.get('files', [])
    if not files:
        raise FileNotFoundError(f"'{filename}' no encontrado en '{folder_name}'")
    return files[0]


def download_file(service: Resource, file_id: str, dest_path: str) -> str:
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    request = service.files().get_media(fileId=file_id)
    with open(dest_path, 'wb') as f:
        downloader = MediaIoBaseDownload(f, request)
        done = False
        while not done:
            status, done = downloader.next_chunk()
    return dest_path
