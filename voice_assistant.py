import datetime
import webbrowser
import wikipedia
import random
import os
import sys

try:
    import speech_recognition as sr
    import pyttsx3
except ImportError:
    print("Missing dependencies. Install them with: python -m pip install -r requirements.txt")
    sys.exit(1)


def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    voices = engine.getProperty("voices")
    if voices:
        engine.setProperty("voice", voices[0].id)
    engine.say(text)
    engine.runAndWait()


def greet_user():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 17:
        speak("Good afternoon!")
    elif 17 <= hour < 21:
        speak("Good evening!")
    else:
        speak("Hello!")
    speak("I am your personal assistant. How can I help you today?")


def take_command():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.pause_threshold = 0.8
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            audio = recognizer.listen(source, phrase_time_limit=6)

        try:
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language="en-US")
            print(f"You said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Can you please repeat?")
            return None
        except sr.RequestError:
            speak("I am unable to connect to the speech service. Please check your internet connection.")
            return None

    except (AttributeError, OSError) as e:
        print(f"Microphone error: {e}")
        speak("I cannot access the microphone right now. Please type your command.")
        query = input("Type your command: ").strip()
        return query.lower() if query else None
    except Exception as e:
        print(f"Audio capture error: {e}")
        speak("I could not use the microphone. Please type your command.")
        query = input("Type your command: ").strip()
        return query.lower() if query else None


def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")


def get_date():
    return datetime.datetime.now().strftime("%A, %B %d, %Y")


def tell_joke():
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything.",
        "Why did the computer show up at work late? It had a hard drive.",
        "What do you call a factory that makes good products? A satisfactory.",
        "Why was the math book sad? It had too many problems."
    ]
    return random.choice(jokes)


def search_wikipedia(query):
    speak("Searching Wikipedia...")
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Your search term is ambiguous. Here are some options: {', '.join(e.options[:5])}"
    except wikipedia.exceptions.PageError:
        return "I could not find any result for that topic."


def main():
    greet_user()
    while True:
        query = take_command()
        if query is None:
            continue

        if "time" in query:
            current_time = get_time()
            speak(f"The time is {current_time}")

        elif "date" in query:
            today = get_date()
            speak(f"Today is {today}")

        elif "wikipedia" in query:
            query = query.replace("wikipedia", "")
            result = search_wikipedia(query)
            speak(result)

        elif "open youtube" in query:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in query:
            speak("Opening Google.")
            webbrowser.open("https://www.google.com")

        elif "open github" in query:
            speak("Opening GitHub.")
            webbrowser.open("https://www.github.com")

        elif "search for" in query:
            search_term = query.split("search for", 1)[-1].strip()
            if search_term:
                speak(f"Searching for {search_term} on the web.")
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
            else:
                speak("Please tell me what you would like to search for.")

        elif "joke" in query:
            speak(tell_joke())

        elif "open notepad" in query or "notepad" in query:
            speak("Opening Notepad.")
            os.system("notepad")

        elif "exit" in query or "quit" in query or "stop" in query:
            speak("Goodbye. Have a great day!")
            break

        else:
            speak("I'm sorry, I cannot do that yet. Try asking for the time, date, a Wikipedia search, or a joke.")


if __name__ == "__main__":
    main()
