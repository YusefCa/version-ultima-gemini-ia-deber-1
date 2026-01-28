# main.py
# Programa principal del chat con Gemini

import os
from config import *
from persistence.conversation_store import *
from services.gemini_service import enviar_mensaje
from domain.validators import *


CONVERSACION_ACTIVA = None


def inicializar_conversacion():
    global CONVERSACION_ACTIVA
    ultima = cargar_ultimo_usado()
    if ultima and os.path.exists(obtener_ruta_conversacion(ultima)):
        CONVERSACION_ACTIVA = ultima
        print(f"→ Cargada automáticamente la conversación: {ultima}")
    else:
        # Crear nueva si no hay última válida
        CONVERSACION_ACTIVA = generar_id_conversacion()
        guardar_conversacion(CONVERSACION_ACTIVA, [])
        guardar_ultimo_usado(CONVERSACION_ACTIVA)
        print(f"→ Iniciada nueva conversación: {CONVERSACION_ACTIVA}")


def procesar_comando_especial(texto):
    global CONVERSACION_ACTIVA
    cmd = texto.strip().lower()

    if cmd == '/ayuda':
        print('MENSAJE_AYUDA')
        return True


    if cmd == '/nuevo':
        CONVERSACION_ACTIVA = generar_id_conversacion()
        guardar_conversacion(CONVERSACION_ACTIVA, [])
        guardar_ultimo_usado(CONVERSACION_ACTIVA)
        print(f"→ Nueva conversación creada: {CONVERSACION_ACTIVA}")
        return True

    if cmd.startswith('/cargar '):
        id_conv = cmd.split(' ', 1)[1].strip()
        if os.path.exists(obtener_ruta_conversacion(id_conv)):
            CONVERSACION_ACTIVA = id_conv
            guardar_ultimo_usado(id_conv)
            print(f"→ Cambiada a conversación: {id_conv}")
        else:
            print(f"→ No existe la conversación {id_conv}")
        return True


    return False


def procesar_pregunta(entrada):
    if not entrada.strip():
        print("Escribe algo...")
        return

    print("Pensando...")

    # Cargar historial actual de la conversación activa
    historial = cargar_conversacion(CONVERSACION_ACTIVA) or []

    # Enviar a Gemini
    exito, respuesta = enviar_mensaje(entrada, historial)

    if exito:
        print("Gemini:", respuesta)

        # Guardar en historial (user + model)
        historial.append({"role": "user", "parts": [{"text": entrada}]})
        historial.append({"role": "model", "parts": [{"text": respuesta}]})
        guardar_conversacion(CONVERSACION_ACTIVA, historial)
    else:
        print("Error:", respuesta)


def main():
    print("HOLA EN QUÉ PUEDO AYUDARTE")
    inicializar_conversacion()

    continuar = True
    while continuar:
        try:
            entrada = input("Tú: ").strip()
            if not entrada:
                continue

            resultado_comando = procesar_comando_especial(entrada)

            if resultado_comando is False:

                procesar_pregunta(entrada)



        except KeyboardInterrupt:
            print("\nSaliendo por Ctrl+C...")
            break
        except Exception as e:
            print(f"Error inesperado: {e}")

    print("¡Hasta luego!")


if __name__ == '__main__':
    main()
