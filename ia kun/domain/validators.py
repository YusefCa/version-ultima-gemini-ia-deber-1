# Comandos de ejecución en el aplicativo
COMANDOS_ESPECIALES = ['/ayuda', '/historial', '/limpiar', '/salir']

# Función para validar si la entrada está vacía
def validar_entrada_vacia(texto):
    if texto.strip() == '':
        return True
    else:
        return False

# Función para validar sí la entrada es un comando
def es_comando_especial(texto):
    if texto.strip().lower() in COMANDOS_ESPECIALES:
        return True
    else:
        return False

# Función para obtener el comando
def obtener_tipo_comando(texto):
    if es_comando_especial(texto):
        texto_formateado = texto.strip().lower()
        if texto_formateado == '/ayuda':
            return 'ayuda'
        elif texto_formateado == '/historial':
            return 'historial'
        elif texto_formateado == '/limpiar':
            return 'limpiar'
        elif texto_formateado == '/salir':
            return 'salir'
        else:
            return None
    else:
        return None

# Función para limpiar texto
def limpiar_texto(texto):
    return texto.strip()


