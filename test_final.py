import os
import time
try:
    from groq import Groq
except ImportError:
    print(">>> [SISTEMA] Instalando motor Groq...")
    os.system('pip install groq')
    from groq import Groq

# 1. PEGA AQUÍ TU LLAVE DE GROQ (Consíguela en console.groq.com)
LLAVE_GROQ = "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" 

client = Groq(api_key=LLAVE_GROQ)

def cerebro_test(pregunta):
    try:
        # Actualizamos al modelo más moderno y rápido de 2026
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile", # <--- CAMBIA ESTO AQUÍ
            messages=[
                {"role": "system", "content": "Eres Jarvis. Responde muy breve y en español."},
                {"role": "user", "content": pregunta}
            ],
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error de conexión: {e}"

# --- LA PRUEBA DE FUEGO ---
print(">>> [SISTEMA] Iniciando secuencia de arranque de Jarvis...")
time.sleep(1)
resultado = cerebro_test("Jarvis, ¿estás en línea?")

print("\n" + "="*30)
print(f"JARVIS DICE: {resultado}")
print("="*30 + "\n")

if "Error" not in resultado:
    print("✅ ¡VICTORIA! El motor de IA funciona.")
    print("Próximo paso: Llevar este código a main_holo.py")