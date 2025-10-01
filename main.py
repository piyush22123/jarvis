import speech_recognition as sr
import webbrowser
import pyttsx3
import pywhatkit
import requests
import datetime
import wikipedia
import json
# from openai import OpenAI
# import os


engine = pyttsx3.init() #text to speech initialization
voices = engine.getProperty('voices') # to change voice
engine.setProperty('rate', 135) #change voice rate
engine.setProperty('voice', voices[0].id) #change voice 0 male 1 female

# Load contacts from file
with open("contact.json", "r") as f:
    contacts = json.load(f)

def speak(text):
    engine.say(text)
    engine.runAndWait()



# chatgpt
# def aiProcess(command):
#     completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[
#     {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
#     {"role": "user", "content": "what is coding"}
#     ]
#     )

#     return completion.choices[0].message.content


def processCommand(command):
    comm = command.lower()
    if "open google" in comm:
        webbrowser.open("https://google.com")
    
    elif "open facebook" in comm:
        webbrowser.open("https://facebook.com")

    elif "open youtube" in comm:
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in comm:
        webbrowser.open("https://linkedin.com")

    elif "open instagram" in comm:
        webbrowser.open("https://instagram.com")

    elif "open twitter" in comm:
        webbrowser.open("https://twitter.com")

    elif comm.startswith("play"):
        comm = comm.replace("play", "")
        pywhatkit.playonyt(comm)

    elif comm.startswith("search youtube for"):
        query = comm.replace("search youtube for", "").strip().replace(" ", "+")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

    elif comm.startswith("what is"):
        query = comm.replace("what is", "")
        result = wikipedia.summary(query, sentences = 2)
        speak(result)

    elif comm.startswith("who is"):
        query = comm.replace("who is", "")
        result = wikipedia.summary(query, sentences = 2)
        speak(result)

    elif "send whatsapp message to" in comm:
        try:
            # this will replace send whatsapp message to with "" and split "rahul hello how are you" → ["rahul", "hello how are you"]

            parts = comm.split("send whatsapp message to")[1].strip().split(" ", 1)
            if len(parts) < 2:
                speak("Please provide the contact name and the message.")
                return

            name = parts[0].lower() #name
            message = parts[1] #mob no. 

            if name not in contacts:
                speak(f"I don't have a contact saved as {name}.")
                return

            phone_number = contacts[name] #get mob no of name from contact list
            speak(f"Sending WhatsApp message to {name}")
            pywhatkit.sendwhatmsg_instantly(phone_number, message, wait_time=15, tab_close=True)
            speak("Message sent!")

        except Exception as e:
            speak("Sorry, I could not send the WhatsApp message.")
            print(f"WhatsApp error: {e}")


    elif "current time" in comm:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    elif "stop" in comm or "exit" in comm:
        exit()

    else:
        # # let openai handles the request
        # output = aiProcess(comm)
        speak("not understand")


if __name__ == "__main__":
    speak("Initializing jarvis...")

    while True:
        #listen for the wake word 'Jarvis'
        r = sr.Recognizer()

        try:
            with sr.Microphone(device_index=0) as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                word = r.recognize_google(audio)
                
                processCommand(word)
                
            if (word.lower() == "jarvis"):
                speak('Bolo Piyush')
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                    command = r.recognize_google(audio)
                
                    processCommand(command)
        
        except Exception as e:
            speak("Not understand, please speak again")
            print(f"Error: {e}")


       