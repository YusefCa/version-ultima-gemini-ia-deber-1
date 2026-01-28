import json
import os
from datetime import datetime

from config import CARPETA_CONVERSACIONES, ULTIMO_USADO_ARCHIVO


def generar_id_conversacion():
    """Ej: 20250123_143022 ó uuid corto"""
    ahora = datetime.now().strftime('%Y%m%d_%H%M%S')
    return ahora

def obtener_ruta_conversacion(conversacion_id):
    return os.path.join(CARPETA_CONVERSACIONES, f"chat_{conversacion_id}.json")

def cargar_conversacion(conversacion_id):
    ruta = obtener_ruta_conversacion(conversacion_id)
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        print(f"Error cargando {ruta}")
        return []

def guardar_conversacion(conversacion_id, mensajes):
    ruta = obtener_ruta_conversacion(conversacion_id)
    try:
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(mensajes, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error guardando conversación: {e}")
        return False

def guardar_ultimo_usado(conversacion_id):
    data = {"last_conversacion_id": conversacion_id}
    try:
        with open(ULTIMO_USADO_ARCHIVO, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    except:
        pass

def cargar_ultimo_usado():
    if not os.path.exists(ULTIMO_USADO_ARCHIVO):
        return None
    try:
        with open(ULTIMO_USADO_ARCHIVO, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get("last_conversacion_id")
    except:
        return None

def listar_conversaciones():
    if not os.path.exists(CARPETA_CONVERSACIONES):
        return []
    chats = []
    for archivo in os.listdir(CARPETA_CONVERSACIONES):
        if archivo.startswith("chat_") and archivo.endswith(".json"):
            id_chat = archivo[5:-5]  # quita chat_ y .json
            ruta = os.path.join(CARPETA_CONVERSACIONES, archivo)
            try:
                with open(ruta, 'r', encoding='utf-8') as f:
                    mensajes = json.load(f)
                    fecha = datetime.fromtimestamp(os.path.getmtime(ruta))
                    primera_pregunta = "—"
                    if mensajes and len(mensajes) > 0:
                        primera_pregunta = mensajes[0]['parts'][0]['text'][:60] + "..."
                    chats.append({
                        "id": id_chat,
                        "fecha": fecha.strftime("%Y-%m-%d %H:%M"),
                        "mensajes": len(mensajes),
                        "preview": primera_pregunta
                    })
            except:
                pass
    chats.sort(key=lambda x: x["fecha"], reverse=True)
    return chats


def agregar_mensaje(conversacion_id, rol, contenido):
    historial = cargar_conversacion(conversacion_id)
    nuevo = {
        'role': rol,
        'parts': [{'text': contenido}],
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    historial.append(nuevo)
    guardar_conversacion(conversacion_id, historial)
    guardar_ultimo_usado(conversacion_id)
    return historial

def preparar_historial_gemini_api(conversacion_id):
    mensajes = cargar_conversacion(conversacion_id)
    return [
        {'role': m['role'], 'parts': m['parts']}
        for m in mensajes
    ]

def limpiar_conversacion_actual(conversacion_id):
    ruta = obtener_ruta_conversacion(conversacion_id)
    if os.path.exists(ruta):
        os.remove(ruta)
        return True
    return False