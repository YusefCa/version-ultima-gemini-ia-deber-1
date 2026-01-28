# prueba_api_key.py
import google.generativeai as genai

API_KEY = "AIzaSyBoZqsQ0iBnLIDF5ke828YDOvd4JByZehc"

try:
    genai.configure(api_key=API_KEY)
    print("✓ API key configurada correctamente")

    # Modelos recomendados (prueba uno por uno si falla el primero)
    modelo = "gemini-1.5-flash"          # el más estable y barato
    # modelo = "gemini-1.5-flash-002"    # descomenta si quieres probar versión más nueva
    # modelo = "gemini-1.5-pro"          # descomenta si tienes acceso

    model = genai.GenerativeModel(modelo)
    print(f"✓ Modelo cargado: {modelo}")

    # La llamada más simple posible
    respuesta = model.generate_content("Dime hola y confirma que eres Gemini con fecha de hoy")

    print("\nRespuesta del modelo:")
    print("-" * 50)
    print(respuesta.text.strip())
    print("-" * 50)

except Exception as e:
    print("\n!!! ERROR !!!")
    print(type(e).__name__)
    print(str(e))
    if "400" in str(e) or "invalid" in str(e).lower():
        print("\nPosibles causas del 400 / invalid:")
        print("• Key inválida, revocada o sin permisos")
        print("• Modelo no disponible en tu región / cuenta")
        print("• SDK desactualizado → intenta: pip install --upgrade google-generativeai")

