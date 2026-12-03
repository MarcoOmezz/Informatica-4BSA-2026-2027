"""Realizza un semplice gioco che mostra un quadrato in centro allo schermo e ogni volta che viene premuto si sposta in una posizione random sullo schermo (usa il posizionamento place)"""

import tkinter as tk
import random 


def cambiaPosizione():
    
    max_x = finestra.winfo_width() - bottone.winfo_reqwidth()  #leggo larghezza finestra - leggo larghezza pulsante = so il limite del bottone anche se dovessi cambiare font e grandezza
    max_y = finestra.winfo_height() - bottone.winfo_reqheight() #leggo altezza finestra - leggo altezza pulsante = so il limite del bottone anche se dovessi cambiare font e grandezza

    numerox = random.uniform(0.0, max(0.0, float(max_x)))  #per avere anche float come valori
    numeroy = random.uniform(0.0, max(0.0, float(max_y)))

    bottone.place(x = numerox, y = numeroy)



finestra = tk.Tk()

finestra.title("Gioco")

finestra.geometry("500x500")


bottone = tk.Button(finestra, text="CLICCA", font=("Arial", 18), command=cambiaPosizione)
bottone.place(x=250, y=250)


finestra.mainloop()