import tkinter as tk
from tkinter import ttk
import pygame
import webbrowser
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

pygame.mixer.init()

def play_sound():
    pygame.mixer.music.load("sigma_boy.mp3")
    pygame.mixer.music.play()

def open_website(x):
    webbrowser.open(x)

# ------------------- Calculator -------------------
def on_button_click(value):
    current = display_var.get()
    
    if value == "C":  
        display_var.set("") 
    elif value == "=":  
        try:
            result = eval(current) 
            display_var.set(int(result) if isinstance(result, float) and result.is_integer() else result)
        except Exception:
            display_var.set("Error")
    else:
        display_var.set(current + str(value))  
    
    if display_var.get() == "74462": 
        play_sound()
    if display_var.get() == "420":
        open_website("https://www.addictioncenter.com/")
    if display_var.get() == "666":
        open_website("https://www.christianity.com/")

# ------------------- Temperature Converter -------------------
def convert_temperature():
    try:
        temp = float(entry_temp.get())
        unit = unit_var.get()
        
        message_label.config(text="", fg="black")  
        message = ""
        color = "black" 

        if unit == "Celsius":
            fahrenheit = (temp * 9/5) + 32
            kelvin = temp + 273.15
            result_label.config(text=f"{fahrenheit:.2f} °F | {kelvin:.2f} K")
            if temp == 100:
                message = "Boiling point of water!"
                color = "red"
            elif temp == 0:
                message = "Freezing point of water!"
                color = "blue"
            elif temp == -273.15:
                message = "Absolute zero!"
                color="darkblue"
        elif unit == "Fahrenheit":
            celsius = (temp - 32) * 5/9
            kelvin = celsius + 273.15
            result_label.config(text=f"{celsius:.2f} °C | {kelvin:.2f} K")
            if temp == 212:
                message = "Boiling point of water!"
                color = "red"
            elif temp == 32:
                message = "Freezing point of water!"
                color = "blue"
        elif unit == "Kelvin":
            celsius = temp - 273.15
            fahrenheit = (celsius * 9/5) + 32
            result_label.config(text=f"{celsius:.2f} °C | {fahrenheit:.2f} °F")
            if temp == 273.15:
                message = "Freezing point of water!"
                color = "blue"
            elif temp == 373.15:
                message = "Boiling point of water!"
                color = "red"
        message_label.config(text=message, fg=color) 
        update_chart(temp, unit)
    except ValueError:
        result_label.config(text="Invalid Input! Please enter a number.", fg="red", font=("Arial", 12, "bold"))
        message_label.config(text="") 


# ------------------- Chart Function -------------------
def update_chart(temp, unit):
    if unit == "Celsius":
        values = [temp, (temp * 9/5) + 32, temp + 273.15]
    elif unit == "Fahrenheit":
        celsius = (temp - 32) * 5/9
        values = [celsius, temp, celsius + 273.15]
    else:  
        celsius = temp - 273.15
        values = [celsius, (celsius * 9/5) + 32, temp]
    ax.clear()
    fig.patch.set_facecolor('pink')
    ax.set_facecolor("pink")
    ax.bar(["Celsius", "Fahrenheit", "Kelvin"], values, color=['blue', 'red', 'green'])
    canvas.draw()

# ------------------- Main App Window -------------------
root = tk.Tk()
root.title("Calculator & Temp Converter")
root.geometry("325x450")
root.config(bg="lightpink")  
notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")

# Calculator Tab
calc_frame = tk.Frame(notebook, bg="pink", width=325, height=450)
calc_frame.pack_propagate(False)
notebook.add(calc_frame, text="Calculator")

display_var = tk.StringVar()
display_entry = tk.Entry(calc_frame, textvariable=display_var, font=("SimSun-ExtB", 18), justify="right", bd=10, relief="ridge")
display_entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=8, pady=10)

buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("C", "0", "=", "+")
]
for row_index, row_values in enumerate(buttons):
    for col_index, value in enumerate(row_values):
        button = tk.Button(calc_frame, text=value, font=("Arial", 16), width=5, height=2,
                           command=lambda v=value: on_button_click(v), bg="lightblue")
        button.grid(row=row_index + 1, column=col_index, padx=5, pady=5)

# Temperature Converter Tab
temp_frame = tk.Frame(notebook, bg="pink", width=325, height=415)
temp_frame.pack_propagate(False)
notebook.add(temp_frame, text="Temperature Converter")

tk.Label(temp_frame, text="Enter Temperature:", bg="pink").pack(pady=5)
entry_temp = tk.Entry(temp_frame)
entry_temp.pack(pady=5)

tk.Label(temp_frame, text="Select Unit:", bg="pink").pack(pady=5)
unit_var = tk.StringVar(value="Celsius")
unit_dropdown = ttk.Combobox(temp_frame, textvariable=unit_var, values=["Celsius", "Fahrenheit", "Kelvin"])
unit_dropdown.pack(pady=5)

tk.Button(temp_frame, text="Convert", command=convert_temperature, bg="lightblue").pack(pady=5)
result_label = tk.Label(temp_frame, text="", font=("Arial", 14), bg="pink")
result_label.pack(pady=5)
message_label = tk.Label(temp_frame, text="", font=("Arial", 12), fg="white", bg="pink")
message_label.pack(pady=5)

fig, ax = plt.subplots(figsize=(4, 2))
fig.patch.set_facecolor('pink') 
ax.set_facecolor('pink')  

canvas = FigureCanvasTkAgg(fig, master=temp_frame)
canvas.get_tk_widget().config(bg="pink")
canvas.get_tk_widget().pack(pady=5)

root.mainloop()
