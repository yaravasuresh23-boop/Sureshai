import tkinter as tk
from tkinter import messagebox

from utils import get_weather


def search_weather():

    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning("Warning", "Please enter a city name.")
        return

    result = get_weather(city)

    result_label.config(text=result)


root = tk.Tk()

root.title("Weather App")
root.geometry("450x450")

title = tk.Label(
    root,
    text="Weather App",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

city_label = tk.Label(
    root,
    text="Enter City Name"
)
city_label.pack()

city_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 12)
)
city_entry.pack(pady=5)

search_button = tk.Button(
    root,
    text="Get Weather",
    command=search_weather
)
search_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="Weather information will appear here.",
    justify="left",
    font=("Arial", 11),
    wraplength=400
)
result_label.pack(pady=20)

root.mainloop()