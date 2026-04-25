import tkinter as tk

root = tk.Tk()
root.title("Greeting")
root.geometry("500x300")
root.grid_columnconfigure(0, weight=1)

def say_hello():
    greeting_lable.config(text= "Helloo, world!")

def greet_user():
    name= name_input.get()
    greeting_lable.config(text=f"Helloo, {name}!")

greeting_lable = tk.Label(root, text = " Nothig to see yet")
greeting_lable.grid(row=0, column=0, pady=18)

helloo_button= tk.Button(root, text="Clik me", command= say_hello)
helloo_button.grid(row=1, column=0, pady=18)

name_input = tk.Entry(root, width=30)
name_input.grid(row=2, column=0, pady=18)

greet_button = tk.Button(root, text= "Greet me", command=greet_user)
greet_button.grid(row=3, column=0, pady=10)

greet_button= tk.Button(root, text="Sisesta nimi", command= say_hello)

root.mainloop()
