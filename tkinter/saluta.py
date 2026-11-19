import tkinter as tk

def saluta():
    valore = nome.get()
    labelRisultato.config(text=f"Ciao {valore}")

root = tk.Tk()
root.geometry("400x200")
root.title("Saluta")

nome = tk.StringVar()
nome.set("Mario")


label = tk.Label(root, text="Inserisci il tuo nome", font=("Arial", 14))
label.grid(row=0, column=0, padx=10, pady=10)

testo = tk.Entry(root, textvariable=nome)
testo.grid(row=1, column=0, padx=10, pady=10)

bottone = tk.Button(root, text="SALUTA", command=saluta)
bottone.grid(row=2, column=0, padx=10, pady=10, ipadx=10, ipady=10)

labelRisultato = tk.Label(root, text="Ciao")
labelRisultato.grid(row=1, column=1, sticky="nsew", rowspan=3)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

root.mainloop()