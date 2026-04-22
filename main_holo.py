import speech_recognition as sr
import pyttsx3
import threading
from groq import Groq  # <-- Cambiamos Google por Groq
import os
# ... tus otros imports (flask, pyttsx3, etc.)
import webbrowser # <-- Nueva librería para abrir el navegador solo
from flask import Flask, render_template, jsonify
import time

LLAVE_NUEVA = "AIzaSyA_qqm871JqGxCRi1zleGcKy-WlOWRkjCI" 

client = Groq(api_key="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")
app = Flask(__name__)
estado_actual = 'esperando'

# --- LÓGICA DE VOZ ---
engine = pyttsx3.init()
def hablar(texto):
    global estado_actual
    print(f"Jarvis dice: {texto}")
    
    def funcion_interna_voz():
        try:
            # Inicializamos el motor DENTRO del hilo para que sea independiente
            engine_voz = pyttsx3.init()
            engine_voz.say(texto)
            engine_voz.runAndWait()
            # No usamos .stop() aquí, simplemente dejamos que el hilo muera
        except Exception as e:
            print(f">>> [ERROR INTERNO VOZ]: {e}")

    # Lanzamos el hilo
    threading.Thread(target=funcion_interna_voz, daemon=True).start()
def escuchar():
    global estado_actual
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # Calibración rápida para no perder tiempo
        r.adjust_for_ambient_noise(source, duration=0.5)
        estado_actual = 'escuchando'
        print(">>> [SISTEMA] ESCUCHANDO AHORA...")
        try:
            audio = r.listen(source, timeout=10, phrase_time_limit=5)
            query = r.recognize_google(audio, language='es-ES')
            print(f"Tú dijiste: {query}")
            return query.lower()
        except Exception as e:
            print(">>> [SISTEMA] Silencio o error de red.")
            estado_actual = 'esperando'
            return "none"

def cerebro_jarvis():
    # Saludo inicial al cargar el holograma
    time.sleep(4)
    hablar("Sistemas en línea. Núcleo Groq Llama-3 configurado. ¿En qué puedo ayudarle, señor?")
    
    while True:
        comando = escuchar()
        
        if comando and "none" not in comando:
            print(f">>> [IA] Procesando: {comando}")
            try:
                # El motor que ya probamos en test_final
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": "Eres Jarvis de Iron Man. Responde breve, técnico y en español."},
                        {"role": "user", "content": comando}
                    ],
                )
                
                texto_ia = completion.choices[0].message.content
                # Limpiamos asteriscos o símbolos raros
                texto_ia = texto_ia.replace('*', '')
                
                print(f">>> [JARVIS]: {texto_ia}")
                hablar(texto_ia)
                
            except Exception as e:
                print(f">>> [ERROR]: {e}")
                hablar("Señor, hay una interferencia en el núcleo lógico.")

            time.sleep(0.5)
              
# --- RUTAS WEB ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/estado')
def enviar_estado():
    return jsonify({'estado': estado_actual})

# --- ARRANQUE MAESTRO ---
if __name__ == "__main__":
    # 1. Silenciamos los mensajes de GET /api/estado para ver los errores de voz
    import logging
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.ERROR) 

    print(">>> INICIANDO NÚCLEO DE JARVIS...")
    
    def abrir_navegador():
        time.sleep(1.5)
        webbrowser.open("http://127.0.0.1:5000")

    threading.Thread(target=cerebro_jarvis, daemon=True).start()
    threading.Thread(target=abrir_navegador, daemon=True).start()
    
    # IMPORTANTE: Cambiamos threaded=True para que Flask no bloquee el micro
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False, threaded=True)