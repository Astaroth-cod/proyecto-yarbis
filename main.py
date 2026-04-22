import speech_recognition as sr
import pyttsx3

# Configuración de la voz de Jarvis
engine = pyttsx3.init()
voices = engine.getProperty('voices')
# Elige la voz: [0] suele ser hombre, [1] mujer (depende de tu Windows)
engine.setProperty('voice', voices[0].id) 
engine.setProperty('rate', 180) # Velocidad del habla

def hablar(texto):
    print(f"Jarvis: {texto}")
    engine.say(texto)
    engine.runAndWait()

def escuchar():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Escuchando...")
        r.pause_threshold = 0.8
        audio = r.listen(source)
    try:
        # Usamos el motor de Google en español
        query = r.recognize_google(audio, language='es-ES')
        print(f"Tú dijiste: {query}")
        return query.lower()
    except Exception:
        return "none"

def ejecutar_jarvis():
    hablar("Sistemas inicializados. ¿Qué planes tenemos para hoy en la universidad?")
    
    while True:
        comando = escuchar()

        if "estudiar" in comando or "it" in comando:
            hablar("Accediendo a tus apuntes. ¿Quieres que repasemos redes, base de datos o SQA?")
        
        elif "soul link" in comando or "pokémon" in comando:
            hablar("Vínculo detectado. El Centiskorch sigue activo. No te confíes contra el próximo líder.")
            
        elif "descansa" in comando or "adiós" in comando:
            hablar("Entendido. Pasando a modo de ahorro de energía. Suerte en tus clases.")
            break
            
        elif comando == "none":
            continue

if __name__ == "__main__":
    ejecutar_jarvis()