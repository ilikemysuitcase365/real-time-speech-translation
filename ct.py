import speech_recognition as sr
import pyttsx3
from googletrans import Translator
def speak(text, language="en"):
   print("\n Welcome to SPEAK function!!!!!!!!!!!")
   engine = pyttsx3.init()
   engine.setProperty('rate', 150)
   voices = engine.getProperty('voices')
   if language == "en":
     engine.setProperty('voices', voices[0].id)
   else:
     engine.setProperty('voices', voices[1].id)
   engine.say(text)
   engine.runAndWait()
def speech_to_text():
  recogniser = sr.Recognizer()
  with sr.Microphone() as source:
     print("Speak something...")
     audio = recogniser.listen(source)
  try:
    print("Recognizing...")
    text = recogniser.recognize_google(audio, language="en-US")
    print("You said:", {text})
    return text
  except sr.UnknownValueError:
     print("Sorry, could not understand audio.")
  except sr.RequestError as e:
     print(f"Could not request results; {e}")
  return ""
def translate_text(text, target_language):
   translator = Translator()
   translation = translator.translate(text, dest=target_language)
   print(f"Translated text: {translation}")
   return translation
def display_language_options():
  print(f"Select target language:")
  print("1.Hindi (hi")
  print("2. tamil (ta)")
  print("3. Telugu (te)")
  print("4. Kannada (kn)")
  print("5. Malayalam (ml)")
  choice = input("Enter your choice (1-5):")
  language_dict = {"1": "hi", "2": "ta", "3": "te", "4": "kn", "5": "ml"}
  return language_dict.get(choice, "es")
def main():
  target_language = display_language_options()
  original_text = speech_to_text()
  if original_text:
     translated_text = translate_text(original_text, target_language)
     speak(translated_text, target_language)
     print("translastion complete")
if __name__ == "__main__":
   main()