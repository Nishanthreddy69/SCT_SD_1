import tkinter as tk
from tkinter import ttk

def convert():
    temp = float(temp_entry.get())
    choice = conversion.get()

    if choice == "Celsius to Fahrenheit":
        result = (temp * 9/5) + 32
        output_label.config(text=f"{result:.2f} °F")

    elif choice == "Celsius to Kelvin":
        result = temp + 273.15
        output_label.config(text=f"{result:.2f} K")

    elif choice == "Fahrenheit to Celsius":
        result = (temp - 32) * 5/9
        output_label.config(text=f"{result:.2f} °C")

    elif choice == "Kelvin to Celsius":
        result = temp - 273.15
        output_label.config(text=f"{result:.2f} °C")

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("400x300")

title = tk.Label(root, text="Temperature Converter",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

temp_entry = tk.Entry(root, font=("Arial", 12))
temp_entry.pack(pady=10)

conversion = ttk.Combobox(
    root,
    values=[
        "Celsius to Fahrenheit",
        "Celsius to Kelvin",
        "Fahrenheit to Celsius",
        "Kelvin to Celsius"
    ]
)
conversion.pack(pady=10)
conversion.current(0)

convert_btn = tk.Button(
    root,
    text="Convert",
    command=convert,
    font=("Arial", 12)
)
convert_btn.pack(pady=10)

output_label = tk.Label(
    root,
    text="Result",
    font=("Arial", 14, "bold")
)
output_label.pack(pady=20)

root.mainloop()