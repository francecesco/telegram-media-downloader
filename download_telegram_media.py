#!/usr/bin/env python3
"""
Script generico per scaricare allegati da canali/gruppi Telegram.
Supporta video, foto, documenti e altri tipi di media.
"""

import asyncio
import os
import sys
from telethon import TelegramClient
from telethon.errors import TimeoutError, RPCError

# Carica variabili d'ambiente da file .env se presente
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # python-dotenv non installato, usa solo variabili d'ambiente di sistema
    pass

# === CONFIGURAZIONE ===
# Ottieni le credenziali dalle variabili d'ambiente
API_ID = os.getenv("TELEGRAM_API_ID")
API_HASH = os.getenv("TELEGRAM_API_HASH")
SESSION_NAME = os.getenv("TELEGRAM_SESSION_NAME", "telegram_download")

# Configurazione canale e download
CHANNEL = os.getenv("TELEGRAM_CHANNEL", "")  # URL o username del canale
DOWNLOAD_DIR = os.getenv("DOWNLOAD_DIR", "downloads")  # Cartella di destinazione

# Tipo di media da scaricare: 'video', 'photo', 'document', 'all'
MEDIA_TYPE = os.getenv("MEDIA_TYPE", "all").lower()

# Filtro opzionale: se specificato, scarica solo messaggi che contengono questa stringa
# (cerca nel testo del messaggio e nel nome del file)
FILTER_TEXT = os.getenv("FILTER_TEXT", "").lower()

# Limite messaggi da processare (0 = tutti)
MESSAGE_LIMIT = int(os.getenv("MESSAGE_LIMIT", "0"))

# Delay tra download (secondi)
DOWNLOAD_DELAY = float(os.getenv("DOWNLOAD_DELAY", "0.5"))

# Delay in caso di errore (secondi)
ERROR_DELAY = float(os.getenv("ERROR_DELAY", "5"))
# ======================


def check_config():
    """Verifica che la configurazione sia valida."""
    if not API_ID or not API_HASH:
        print("❌ Errore: TELEGRAM_API_ID e TELEGRAM_API_HASH devono essere impostati.")
        print("\nPuoi impostarli come variabili d'ambiente:")
        print("  export TELEGRAM_API_ID='your_api_id'")
        print("  export TELEGRAM_API_HASH='your_api_hash'")
        print("\nOppure crea un file .env (vedi .env.example)")
        sys.exit(1)
    
    if not CHANNEL:
        print("❌ Errore: TELEGRAM_CHANNEL deve essere impostato.")
        print("Esempio: export TELEGRAM_CHANNEL='https://t.me/your_channel'")
        sys.exit(1)
    
    if MEDIA_TYPE not in ['video', 'photo', 'document', 'all']:
        print(f"⚠️  Avviso: MEDIA_TYPE '{MEDIA_TYPE}' non valido. Usando 'all'.")
        return 'all'
    
    return True


def has_media(message, media_type):
    """Verifica se il messaggio contiene il tipo di media richiesto."""
    if media_type == 'all':
        return bool(message.media)
    elif media_type == 'video':
        return bool(message.video)
    elif media_type == 'photo':
        return bool(message.photo)
    elif media_type == 'document':
        return bool(message.document)
    return False


def matches_filter(message, filter_text):
    """Verifica se il messaggio corrisponde al filtro specificato."""
    if not filter_text:
        return True
    
    text = (message.text or "").lower()
    if message.file and message.file.name:
        text += " " + message.file.name.lower()
    
    return filter_text in text


async def main():
    """Funzione principale per scaricare i media."""
    check_config()
    
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    
    print(f"📥 Download da: {CHANNEL}")
    print(f"📁 Cartella: {DOWNLOAD_DIR}")
    print(f"🎬 Tipo media: {MEDIA_TYPE}")
    if FILTER_TEXT:
        print(f"🔍 Filtro: '{FILTER_TEXT}'")
    print("-" * 50)
    
    async with TelegramClient(
        SESSION_NAME,
        API_ID,
        API_HASH,
        timeout=90,
        request_retries=15
    ) as client:
        scaricati = 0
        saltati = 0
        processati = 0
        
        async for message in client.iter_messages(CHANNEL, limit=MESSAGE_LIMIT if MESSAGE_LIMIT > 0 else None):
            processati += 1
            
            # Verifica tipo media
            if not has_media(message, MEDIA_TYPE):
                continue
            
            # Applica filtro se specificato
            if not matches_filter(message, FILTER_TEXT):
                continue
            
            try:
                file_name = None
                if message.file and message.file.name:
                    file_name = message.file.name
                
                await message.download_media(file=DOWNLOAD_DIR)
                scaricati += 1
                status = f"✅ Scaricati: {scaricati}"
                if file_name:
                    status += f" | {file_name[:50]}"
                print(status, end="\r")
                await asyncio.sleep(DOWNLOAD_DELAY)
                
            except (TimeoutError, RPCError, ValueError) as e:
                saltati += 1
                print(f"\n⚠️  Media saltato: {e}")
                await asyncio.sleep(ERROR_DELAY)
                continue
        
        print("\n" + "=" * 50)
        print("📊 RISULTATI")
        print("=" * 50)
        print(f"Messaggi processati: {processati}")
        print(f"Media scaricati: {scaricati}")
        print(f"Media saltati: {saltati}")
        print(f"Cartella: {os.path.abspath(DOWNLOAD_DIR)}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrotto dall'utente")
        sys.exit(0)