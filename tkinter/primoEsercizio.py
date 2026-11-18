import tkinter as tk

def cliccato():
    testo.config(text="Hai cliccato!")

root = tk.Tk()

root.title("Marco Omezzolli")
root.geometry("300x200")

testo = tk.Label(root, text="Ciao a tutti!", font=("Arial", 16), background="lightblue")
testo.pack(pady=20, padx=20)

pulsante = tk.Button(root, text="Cliccami!", command=cliccato)
pulsante.pack()

root.mainloop()