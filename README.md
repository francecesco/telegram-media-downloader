# Telegram Media Downloader

Script Python generico per scaricare allegati (video, foto, documenti) da canali e gruppi Telegram.

## 🚀 Caratteristiche

- ✅ Supporta video, foto, documenti o tutti i tipi di media
- ✅ Filtri opzionali per testo/nome file
- ✅ Gestione errori robusta con retry automatici
- ✅ Configurazione tramite variabili d'ambiente
- ✅ Progress tracking in tempo reale
- ✅ Rate limiting configurabile

## 📋 Prerequisiti

- Python 3.7+
- Account Telegram
- API credentials da [my.telegram.org/apps](https://my.telegram.org/apps)

## 🔧 Installazione

1. Clona o scarica questo repository

2. Crea un ambiente virtuale (consigliato):
```bash
python3 -m venv venv
source venv/bin/activate  # Su Windows: venv\Scripts\activate
```

3. Installa le dipendenze:
```bash
pip install -r requirements.txt
```

Oppure manualmente:
```bash
pip install telethon python-dotenv
```

4. Configura le credenziali:
```bash
cp .env.example .env
# Modifica .env con le tue credenziali
```

Oppure imposta le variabili d'ambiente:
```bash
export TELEGRAM_API_ID='your_api_id'
export TELEGRAM_API_HASH='your_api_hash'
export TELEGRAM_CHANNEL='https://t.me/your_channel'
```

## 📖 Utilizzo

### Configurazione base

```bash
export TELEGRAM_API_ID='your_api_id'
export TELEGRAM_API_HASH='your_api_hash'
export TELEGRAM_CHANNEL='https://t.me/your_channel'
python download_telegram_media.py
```

### Esempi avanzati

**Scaricare solo video:**
```bash
export MEDIA_TYPE='video'
python download_telegram_media.py
```

**Scaricare con filtro (es. solo episodi stagione 5):**
```bash
export FILTER_TEXT='5x'
export DOWNLOAD_DIR='stagione_5'
python download_telegram_media.py
```

**Scaricare solo foto:**
```bash
export MEDIA_TYPE='photo'
export DOWNLOAD_DIR='foto'
python download_telegram_media.py
```

**Limitare il numero di messaggi:**
```bash
export MESSAGE_LIMIT='100'  # Processa solo gli ultimi 100 messaggi
python download_telegram_media.py
```

### Usando file .env

Crea un file `.env` basato su `.env.example` e modifica i valori:

```bash
python download_telegram_media.py
```

## ⚙️ Variabili d'ambiente

| Variabile | Descrizione | Default | Obbligatoria |
|-----------|-------------|---------|--------------|
| `TELEGRAM_API_ID` | API ID da my.telegram.org | - | ✅ |
| `TELEGRAM_API_HASH` | API Hash da my.telegram.org | - | ✅ |
| `TELEGRAM_CHANNEL` | URL o username del canale | - | ✅ |
| `TELEGRAM_SESSION_NAME` | Nome file sessione | `telegram_download` | ❌ |
| `DOWNLOAD_DIR` | Cartella download | `downloads` | ❌ |
| `MEDIA_TYPE` | Tipo media: `video`, `photo`, `document`, `all` | `all` | ❌ |
| `FILTER_TEXT` | Filtro testo/nome file | - | ❌ |
| `MESSAGE_LIMIT` | Limite messaggi (0 = tutti) | `0` | ❌ |
| `DOWNLOAD_DELAY` | Delay tra download (sec) | `0.5` | ❌ |
| `ERROR_DELAY` | Delay in caso di errore (sec) | `5` | ❌ |

## 📝 Note

- Alla prima esecuzione, ti verrà chiesto di inserire il numero di telefono e il codice di verifica Telegram
- La sessione viene salvata in un file `.session` per evitare di dover re-autenticarsi
- Il file `.session` contiene informazioni sensibili: **non condividerlo** e aggiungilo al `.gitignore`
- I download vengono salvati nella cartella specificata in `DOWNLOAD_DIR`

## 🔒 Sicurezza

- ⚠️ **NON committare** il file `.env` o i file `.session`
- ⚠️ **NON condividere** le tue credenziali API
- ✅ Il file `.gitignore` è già configurato per escludere file sensibili

## 🐛 Troubleshooting

**Errore: "TELEGRAM_API_ID e TELEGRAM_API_HASH devono essere impostati"**
- Verifica di aver impostato le variabili d'ambiente o creato il file `.env`

**Errore: "TimeoutError"**
- Aumenta il delay tra download: `export DOWNLOAD_DELAY=1`
- Verifica la connessione internet

**Errore: "FloodWaitError"**
- Telegram ha limitato le richieste. Attendi qualche minuto e riprova
- Aumenta `DOWNLOAD_DELAY` e `ERROR_DELAY`

## 📄 Licenza

Questo script è fornito "così com'è" per uso personale.

