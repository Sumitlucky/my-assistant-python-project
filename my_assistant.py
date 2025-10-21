import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()

engine = pyttsx3.init()

def speak(text):
  engine.say(text)
  engine.runAndWait()

def processCommand(c):
  if "open google" in c.lower():
    webbrowser.open("https://google.com")
  elif "open facebook" in c.lower():
    webbrowser.open("https://facebook.com")
  elif "open youtube" in c.lower():
    webbrowser.open("http://youtube.com")  
  elif "open linkedin" in c.lower():
    webbrowser.open("https://linkedin.com")  
  pass
if __name__ == "__main__":
  speak("Initializing with komal....")
  while True:
    # Listen for the wake word "Jarvis"
    # obtain audio form the microphone
    r = sr.Recognizer()
    
    print("recognizing...")
    # recognize speech using sphinx
    try:
      with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source,timeout=2,phrase_time_limit=1)
      word= r.recognize_google(audio)
      if(word.lower() == "komal"):
        speak("ha")
        with sr.Microphone() as source:
          print("komal Active...")
          audio = r.listen(source)
          command = r.recognize_google(audio)

          processCommand(command)
    except Exception  as e:
      print("Error; {0}".format(e))