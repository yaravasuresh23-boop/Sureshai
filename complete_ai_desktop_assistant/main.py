import tkinter as tk
from tkinter import ttk
import speech_recognition as sr
import pyttsx3
import datetime
import os
import random

class AIAssistant:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Desktop Assistant")
        self.root.geometry("500x500")
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.label = tk.Label(root, text="Welcome to AI Desktop Assistant")
        self.label.pack()
        self.entry = tk.Entry(root, width=50)
        self.entry.pack()
        self.button = tk.Button(root, text="Speak", command=self.speak)
        self.button.pack()
        self.button2 = tk.Button(root, text="Text", command=self.text)
        self.button2.pack()

    def speak(self):
        with sr.Microphone() as source:
            self.label.config(text="Listening...")
            audio = self.recognizer.listen(source)
            try:
                text = self.recognizer.recognize_google(audio)
                self.engine.say(text)
                self.engine.runAndWait()
                if "hello" in text:
                    self.engine.say("Hello, how are you today?")
                    self.engine.runAndWait()
                elif "what is your name" in text:
                    self.engine.say("My name is AI Desktop Assistant")
                    self.engine.runAndWait()
                elif "what time is it" in text:
                    time = datetime.datetime.now().strftime("%I:%M %p")
                    self.engine.say("The current time is " + time)
                    self.engine.runAndWait()
                elif "exit" in text:
                    self.root.destroy()
            except sr.UnknownValueError:
                self.label.config(text="Could not understand audio")
            except sr.RequestError:
                self.label.config(text="Could not request results")

    def text(self):
        text = self.entry.get()
        if "hello" in text:
            self.engine.say("Hello, how are you today?")
            self.engine.runAndWait()
        elif "what is your name" in text:
            self.engine.say("My name is AI Desktop Assistant")
            self.engine.runAndWait()
        elif "what time is it" in text:
            time = datetime.datetime.now().strftime("%I:%M %p")
            self.engine.say("The current time is " + time)
            self.engine.runAndWait()
        elif "exit" in text:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AIAssistant(root)
    root.mainloop()