import requests
import json
from config import GEMINI_API_KEY, GEMINI_API_URL, GEMINI_MODEL
from domain.tutor_rules import obtener_prompt_sistema


import requests
import json
from config import GEMINI_API_KEY, GEMINI_API_URL, GEMINI_MODEL
from domain.tutor_rules import obtener_prompt_sistema


def construir_url():
    return f"{GEMINI_API_URL}/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"


def limpiar_historial(historial):
    """Elimina mensajes vacíos y evita roles duplicados consecutivos"""
    if not historial:
        return []

    cleaned = []
    prev_role = None

    for msg in historial:
        role = msg.get("role")
        parts = msg.get("parts", [])
        if not parts:
            continue
        text = parts[0].get("text", "").strip()
        if not text:
            continue
        if role not in ("user", "model"):
            continue
        if role == prev_role:
            continue

        cleaned.append({
            "role": role,
            "parts": [{"text": text}]
        })
        prev_role = role

    return cleaned


def construir_payload(mensaje_usuario, historial=None):
    mensaje_usuario = (mensaje_usuario or "").strip()
    if not mensaje_usuario:
        raise ValueError("No se puede enviar un mensaje vacío")

    prompt_sistema = obtener_prompt_sistema().strip()
    if not prompt_sistema:
        raise ValueError("El prompt de sistema está vacío")

    contents = []


    if not historial or len(historial) == 0:
        contents.append({"role": "user", "parts": [{"text": prompt_sistema}]})
        contents.append({"role": "model", "parts": [{"text": "Entendido, soy tu asistente."}]})


    historial_limpio = limpiar_historial(historial)
    if historial_limpio:
        contents.extend(historial_limpio[-8:])


    if contents and contents[-1]["role"] == "user":

        contents[-1] = {"role": "user", "parts": [{"text": mensaje_usuario}]}
    else:
        contents.append({"role": "user", "parts": [{"text": mensaje_usuario}]})

    payload = {
        "contents": contents,
        "generationConfig": {
            "temperature": 0.7,
            "topP": 0.95,
            "maxOutputTokens": 2048,
            "candidateCount": 1,
        }
    }


    return payload


def extraer_respuesta(datos):
    try:
        candidates = datos.get("candidates", [])
        if not candidates:
            return None

        content = candidates[0].get("content", {})
        parts = content.get("parts", [])
        if not parts:
            return None

        texto = parts[0].get("text", "").strip()
        return texto if texto else None

    except Exception as e:
        print(f"Error al extraer respuesta: {e}")
        return None


def enviar_mensaje(mensaje_usuario, historial=None):
    """
    Envía mensaje a Gemini y devuelve (éxito: bool, respuesta_o_error: str)
    """
    try:
        url = construir_url()
        payload = construir_payload(mensaje_usuario, historial)
        headers = {"Content-Type": "application/json"}

        print("Pensando...")

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=60
        )

        if response.status_code == 200:
            datos = response.json()
            texto = extraer_respuesta(datos)
            if texto:
                return True, texto
            return False, "Respuesta vacía del modelo"


        if response.status_code == 400:
            return False, f"Error 400 - Petición mal formada\n{response.text[:300]}"
        if response.status_code == 401:
            return False, "Error 401 - API Key inválida o sin permisos"
        if response.status_code == 404:
            return False, f"Error 404 - Modelo o endpoint no encontrado\nRevisa GEMINI_MODEL en config.py\n{response.text[:200]}"
        if response.status_code == 429:
            return False, "Error 429 - Límite de cuota alcanzado"
        if response.status_code == 500:
            return False, "Error 500 - Problema en los servidores de Google"

        return False, f"Error HTTP {response.status_code}: {response.text[:300]}"

    except ValueError as ve:
        return False, f"Error de validación: {ve}"
    except requests.exceptions.Timeout:
        return False, "Tiempo de espera agotado (timeout)"
    except requests.exceptions.ConnectionError:
        return False, "Problema de conexión a internet"
    except Exception as e:
        return False, f"Excepción inesperada: {type(e).__name__}: {str(e)}"
























