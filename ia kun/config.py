
import os

# API Gemini
GEMINI_API_KEY = "AIzaSyBoZqsQ0iBnLIDF5ke828YDOvd4JByZehc"


GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models"


GEMINI_MODEL = 'gemini-2.5-flash-lite'


CARPETA_CONVERSACIONES = "conversaciones"
ULTIMO_USADO_ARCHIVO   = "last_used.json"


if not os.path.exists(CARPETA_CONVERSACIONES):
    os.makedirs(CARPETA_CONVERSACIONES)


DEFAULT_TEMPERATURE    = 0.7
MAX_OUTPUT_TOKENS      = 2048
REQUEST_TIMEOUT        = 60