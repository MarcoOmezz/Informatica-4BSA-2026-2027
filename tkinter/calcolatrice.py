import tkinter as tk

numero1 = 0
numero2 = 0
operazione = ""

def scriviNumero(n):

    testoAttuale = display.cget("text") #prendo il valore di text della label

    if n == ",":
        n = "."

    if testoAttuale == "0":
        testoAttuale = str(n)
    else:
        testoAttuale = testoAttuale + str(n)

    display.config(text=testoAttuale)

def cancellaUltimoValore():
    testoAttuale = display.cget("text")
    testoNuovo = ""
    if len(testoAttuale) > 1:
        testoNuovo = testoAttuale[0:len(testoAttuale)-1]
    else:
        testoNuovo = "0"
    display.config(text=testoNuovo)

def operazioneFunzione(op: str):
    global numero1, numero2, operazione
    testoAttuale = display.cget("text")
    numero1 = float(testoAttuale)
    operazione = op

    #aggiorno l'interfaccia
    display.config(text="0")

def calcolaRisultato():
    global numero1, numero2, operazione
    numero2 = float(display.cget("text"))
    risultato = ""
    if operazione == "+":
        risultato = str(numero1 + numero2)
    elif operazione == "-":
        risultato = str(numero1 - numero2)
    elif operazione == "*":
        risultato = str(numero1*numero2)
    elif operazione == "/":
        risultato = str(numero1 / numero2)

    display.config(text=risultato)

def cancellaTuttoFunzione():
    global numero1, numero2, operazione
    numero1 = 0
    numero2 = 0
    operazione = ""

    display.config(text="0")

root = tk.Tk()
root.geometry("500x600")
root.title("Calcolatrice")

frame_display = tk.Frame(root, bg="lightblue")
frame_display.pack()

frame_pulsanti = tk.Frame(root, bg="lightgrey")
frame_pulsanti.pack()

display = tk.Label(frame_display, text="0", font=("Arial", 16))
display.grid(row=0, column=0, padx=10, pady=10, ipadx=10, ipady=10)

cancella = tk.Button(frame_display, text="<", font=("Arial", 12), command=cancellaUltimoValore)
cancella.grid(row=0, column=1, padx=10, pady=10, ipadx=10, ipady=10)

cancellaTutto = tk.Button(frame_display, text="C", font=("Arial", 12), command=cancellaTuttoFunzione)
cancellaTutto.grid(row=0, column=2, padx=10, pady=10, ipadx=10, ipady=10)


#creo la griglia di numeri e simboli

numero = 1
for i in range(0, 3):
    for j in range(0, 3):
        btn = tk.Button(frame_pulsanti, text=f"{numero}", command=lambda n=numero: scriviNumero(n))
        btn.grid(row=i, column=j, padx=5, pady=5, ipadx=10, ipady=10)
        numero += 1

virgola = tk.Button(frame_pulsanti, text=",", command=lambda: scriviNumero(","))
virgola.grid(row=3, column=0, padx=5, pady=5, ipadx=10, ipady=10)

zero = tk.Button(frame_pulsanti, text="0", command=lambda : scriviNumero(0))
zero.grid(row=3, column=1, padx=5, pady=5, ipadx=10, ipady=10)

uguale = tk.Button(frame_pulsanti, text="=", command=calcolaRisultato)
uguale.grid(row=3, column=2, padx=5, pady=5, ipadx=10, ipady=10)

piu = tk.Button(frame_pulsanti, text="+", command=lambda: operazioneFunzione("+"))
piu.grid(row=0, column=3, padx=5, pady=5, ipadx=10, ipady=10)

meno = tk.Button(frame_pulsanti, text="-", command=lambda: operazioneFunzione("-"))
meno.grid(row=1, column=3, padx=5, pady=5, ipadx=10, ipady=10)

per = tk.Button(frame_pulsanti, text="x", command=lambda: operazioneFunzione("*"))
per.grid(row=2, column=3, padx=5, pady=5, ipadx=10, ipady=10)

diviso = tk.Button(frame_pulsanti, text="/", command=lambda: operazioneFunzione("/"))
diviso.grid(row=3, column=3, padx=5, pady=5, ipadx=10, ipady=10)

root.mainloop()