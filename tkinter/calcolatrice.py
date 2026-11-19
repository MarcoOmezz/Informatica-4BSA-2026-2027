import tkinter as tk

def scriviNumero(n):
    display.config(text=f"{n}")

root = tk.Tk()
root.geometry("500x600")
root.title("Calcolatrice")

frame_display = tk.Frame(root, bg="lightblue")
frame_display.pack()

frame_pulsanti = tk.Frame(root, bg="lightgrey")
frame_pulsanti.pack()

display = tk.Label(frame_display, text="0", font=("Arial", 16))
display.pack(padx=10, pady=10, ipadx=10, ipady=10)


#creo la griglia di numeri e simboli

numero = 1
for i in range(0, 3):
    for j in range(0, 3):
        btn = tk.Button(frame_pulsanti, text=f"{numero}", command=lambda n=numero: scriviNumero(n))
        btn.grid(row=i, column=j, padx=5, pady=5, ipadx=10, ipady=10)
        numero += 1

virgola = tk.Button(frame_pulsanti, text=",")
virgola.grid(row=3, column=0, padx=5, pady=5, ipadx=10, ipady=10)

zero = tk.Button(frame_pulsanti, text="0")
zero.grid(row=3, column=1, padx=5, pady=5, ipadx=10, ipady=10)

uguale = tk.Button(frame_pulsanti, text="=")
uguale.grid(row=3, column=2, padx=5, pady=5, ipadx=10, ipady=10)

piu = tk.Button(frame_pulsanti, text="+")
piu.grid(row=0, column=3, padx=5, pady=5, ipadx=10, ipady=10)

meno = tk.Button(frame_pulsanti, text="-")
meno.grid(row=1, column=3, padx=5, pady=5, ipadx=10, ipady=10)

per = tk.Button(frame_pulsanti, text="x")
per.grid(row=2, column=3, padx=5, pady=5, ipadx=10, ipady=10)

diviso = tk.Button(frame_pulsanti, text="/")
diviso.grid(row=3, column=3, padx=5, pady=5, ipadx=10, ipady=10)

root.mainloop()