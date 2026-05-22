import random
import tkinter as tk
from tkinter import messagebox

# CONFIGURACIÓN
FILAS = 10
COLUMNAS = 10
MINAS = 15

class Buscaminas:
    def __init__(self, root):
        self.root = root
        self.root.title("Buscaminas")

        self.botones = []
        self.tablero = []
        self.descubiertos = set()
        self.marcadas = set()

        self.crear_tablero()
        self.colocar_minas()
        self.calcular_numeros()
        self.crear_interfaz()

    def crear_tablero(self):
        self.tablero = [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]

    def colocar_minas(self):
        minas_colocadas = 0

        while minas_colocadas < MINAS:
            fila = random.randint(0, FILAS - 1)
            col = random.randint(0, COLUMNAS - 1)

            if self.tablero[fila][col] != "M":
                self.tablero[fila][col] = "M"
                minas_colocadas += 1

    def calcular_numeros(self):
        for fila in range(FILAS):
            for col in range(COLUMNAS):

                if self.tablero[fila][col] == "M":
                    continue

                minas_vecinas = 0

                for i in range(-1, 2):
                    for j in range(-1, 2):
                        nf = fila + i
                        nc = col + j

                        if 0 <= nf < FILAS and 0 <= nc < COLUMNAS:
                            if self.tablero[nf][nc] == "M":
                                minas_vecinas += 1

                self.tablero[fila][col] = minas_vecinas

    def crear_interfaz(self):
        for fila in range(FILAS):
            fila_botones = []

            for col in range(COLUMNAS):
                boton = tk.Button(
                    self.root,
                    width=4,
                    height=2,
                    command=lambda f=fila, c=col: self.descubrir(f, c)
                )

                boton.bind(
                    "<Button-3>",
                    lambda event, f=fila, c=col: self.marcar(f, c)
                )

                boton.grid(row=fila, column=col)

                fila_botones.append(boton)

            self.botones.append(fila_botones)

    def descubrir(self, fila, col):

        if (fila, col) in self.marcadas:
            return

        if (fila, col) in self.descubiertos:
            return

        self.descubiertos.add((fila, col))

        valor = self.tablero[fila][col]
        boton = self.botones[fila][col]

        if valor == "M":
            boton.config(text="💣", bg="red")
            self.fin_juego(False)
            return

        boton.config(text=str(valor) if valor != 0 else "", relief=tk.SUNKEN)

        if valor == 0:
            for i in range(-1, 2):
                for j in range(-1, 2):
                    nf = fila + i
                    nc = col + j

                    if 0 <= nf < FILAS and 0 <= nc < COLUMNAS:
                        self.descubrir(nf, nc)

        if self.verificar_victoria():
            self.fin_juego(True)

    def marcar(self, fila, col):

        if (fila, col) in self.descubiertos:
            return

        boton = self.botones[fila][col]

        if (fila, col) in self.marcadas:
            boton.config(text="")
            self.marcadas.remove((fila, col))
        else:
            boton.config(text="🚩")
            self.marcadas.add((fila, col))

    def verificar_victoria(self):
        return len(self.descubiertos) == FILAS * COLUMNAS - MINAS

    def fin_juego(self, victoria):

        for fila in range(FILAS):
            for col in range(COLUMNAS):

                if self.tablero[fila][col] == "M":
                    self.botones[fila][col].config(text="💣")

                self.botones[fila][col]["state"] = "disabled"

        if victoria:
            messagebox.showinfo("Buscaminas", "¡Ganaste!")
        else:
            messagebox.showerror("Buscaminas", "Perdiste")

# EJECUCIÓN
root = tk.Tk()
juego = Buscaminas(root)
root.mainloop()