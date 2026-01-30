import tkinter as tk
import threading
import pyttsx3
import speech_recognition as sr
import os
import webbrowser
import datetime
import pyautogui
import time

# ---------------- TTS ----------------
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    output_box.insert(tk.END, f"Assistant: {text}\n")
    output_box.see(tk.END)
    engine.say(text)
    engine.runAndWait()

# ---------------- STT ----------------
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=6)
        except:
            return ""
    try:
        return r.recognize_google(audio, language='en-in').lower()
    except:
        return ""

# ---------------- ASSISTANT LOGIC ----------------
def assistant_loop():
    speak("Laptop AI assistant activated")
    status_label.config(text="🟢 Listening...")

    while running:
        command = take_command()
        if command == "":
            continue

        output_box.insert(tk.END, f"User: {command}\n")
        output_box.see(tk.END)

        # OPEN APPS
        if "open notepad" in command:
            speak("Opening notepad")
            os.system("notepad")

        elif "open calculator" in command:
            speak("Opening calculator")
            os.system("calc")

        elif "open explorer" in command:
            speak("Opening file explorer")
            os.system("explorer")

        # OPEN WEBSITES
        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open linkedin" in command:
            speak("Opening LinkedIn")
            webbrowser.open("https://www.linkedin.com")

        elif "open whatsapp" in command:
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

        elif "open chatgpt" in command:
            speak("Opening Chatgpt")
            webbrowser.open("https://chatgpt.com/?model=auto")

        # AUTO TYPE
        elif command.startswith("type"):
            text = command.replace("type", "").strip()
            speak("Typing now")
            time.sleep(1)
            pyautogui.write(text, interval=0.05)
            pyautogui.press("enter")

        # SCREENSHOT
        elif "take screenshot" in command:
            img = pyautogui.screenshot()
            img.save("screenshot.png")
            speak("Screenshot saved")

        # TIME & DATE
        elif "time" in command:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {now}")

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")

        # SMALL TALK
        elif "hello" in command:
            speak("Hello Om, how can I help you")

        elif "who are you" in command:
            speak("I am your Python based AI voice assistant")

        # SYSTEM
        elif "shutdown" in command:
            speak("Shutting down in five seconds")
            os.system("shutdown /s /t 5")

        elif "restart" in command:
            speak("Restarting system")
            os.system("shutdown /r /t 5")

        # WINDOW CONTROL
        elif "minimize window" in command:
            pyautogui.hotkey("win", "down")

        elif "maximize window" in command:
            pyautogui.hotkey("win", "up")

        elif "close window" in command:
            pyautogui.hotkey("alt", "f4")

        # EXIT
        elif "exit" in command or "stop assistant" in command:
            speak("Assistant stopped")
            stop_assistant()
            break

        else:
            speak("Sorry, I did not understand")

# ---------------- GUI ----------------
running = False

def start_assistant():
    global running
    if not running:
        running = True
        threading.Thread(target=assistant_loop, daemon=True).start()

def stop_assistant():
    global running
    running = False
    status_label.config(text="🔴 Stopped")

root = tk.Tk()
root.title("AI Voice Assistant")
root.geometry("650x520")
root.resizable(False, False)

tk.Label(root, text="GUI AI Voice Assistant", font=("Arial", 20, "bold")).pack(pady=10)

status_label = tk.Label(root, text="Click Start", font=("Arial", 12))
status_label.pack()

output_box = tk.Text(root, height=18, width=75)
output_box.pack(pady=10)

tk.Button(root, text="Start Assistant", width=20, command=start_assistant).pack(pady=5)
tk.Button(root, text="Stop Assistant", width=20, command=stop_assistant).pack(pady=5)

root.mainloop()
