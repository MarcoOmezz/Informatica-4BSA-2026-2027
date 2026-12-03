import tkinter as tk

giocatore_corrente = "X"

combinazioni = [
    (0,1,2),
    (3,4,5),
    (6,7,8),
    (0,3,6),
    (1,4,7),
    (2,5,8),
    (0,4,8),
    (2,4,6)
]

def controllaVincitore():
    for combinazione in combinazioni:
        a = combinazione[0]
        b = combinazione[1]
        c = combinazione[2]

        if board[a] == board[b] and board[b] == board[c]:
            if board[a] != "":
                return True
        
    return False

def click(i):
    global giocatore_corrente
    if board[i]=="":
        board[i] = giocatore_corrente
        bottoni[i].config(text=giocatore_corrente)

    if giocatore_corrente=="X":
        giocatore_corrente = "O"
    else:
        giocatore_corrente = "X"
    print(board)

    print(controllaVincitore())


root = tk.Tk()
root.title("TicTacToe")
root.geometry("500x500")

board = [""]*9 #creo una lista di 9 elementi tutti uguali
bottoni = [] #lista che contiene tutti i pulsanti del gioco

for i in range(9):
    casella = tk.Button(root, text="", width=5, height=2, font=("Arial", 24), command=lambda i=i: click(i))
    casella.grid(row=i//3, column=i%3)
    bottoni.append(casella)


root.mainloop()