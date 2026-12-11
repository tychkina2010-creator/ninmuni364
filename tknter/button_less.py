import tkinter as tk
import random

def press():
    label.config(text="Кнопка нажата!")
    print("Кнопка нажата!")

def reset():
    label.config(text="Текст")
    print("Сброс")

def generate():
    number = random.randint(1, 200)
    color = random.choice(["black", "white", "blue", "red", "yellow", "green", "purple"])
    window.config(bg=color)
    text_color = "black" if color in ("white", "yelloy") else "white"
    label.config(text=str(number), bg=color, fg=text_color)
    print("Число:", number, "Цвет:", color) 

window = tk.Tk()
window.title("Random project")
window.geometry("800x600")
window.resizable(False, False)
window.config(bg="black", padx=26, pady=26)

label = tk.Label(window, text="Текст", font=("Arial", 26),
    bg="black", fg="white")
label.pack()


window.mainloop() 
