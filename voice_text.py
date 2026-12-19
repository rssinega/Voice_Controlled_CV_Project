import speech_recognition as sr    
r=sr.Recognizer()

with sr.Microphone() as source:
    print("Speak Something..")
    audio= r.listen(source)

    text= r.recognize_google(audio)

    print("you said:",text)



# py -3.12 file_name.py(another option to run in terminal)
# libraries:py -3.12 -m pip install SpeechRecognition pyttsx3 pyAudio opencv-python ultralytics


