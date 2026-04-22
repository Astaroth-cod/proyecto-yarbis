import speech_recognition as sr
r = sr.Recognizer()
with sr.Microphone() as source:
    print("DI ALGO AHORA...")
    audio = r.listen(source)
    print("TE ESCUCHÉ!")