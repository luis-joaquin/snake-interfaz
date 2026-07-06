import tkinter as tk
import random

F = 15
C = 25
TAM = 30  
class SnakeGame:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Juego Snake")
        self.canvas = tk.Canvas(
            ventana,
            width=C*TAM,
            height=F*TAM,
            bg="black"
        )
        self.canvas.pack()
        self.lbl = tk.Label(
            ventana,
            text="Puntaje: 0",
            font=("Arial", 14)
        )
        self.lbl.pack()
        self.iniciar()
        ventana.bind("<Up>", lambda e: self.cambiar("Up"))
        ventana.bind("<Down>", lambda e: self.cambiar("Down"))
        ventana.bind("<Left>", lambda e: self.cambiar("Left"))
        ventana.bind("<Right>", lambda e: self.cambiar("Right"))
        self.actualizar()
    def iniciar(self):
        self.serpiente = [(6,4),(6,3),(6,2)]
        self.direccion = "Right"
        self.puntaje = 0
        self.manzana = self.comida()
    def comida(self):
        while True:
            fila = random.randint(1, F-2)
            col = random.randint(1, C-2)
            if (fila,col) not in self.serpiente:
                return (fila,col)
    def cambiar(self, nueva):
        opuestas = {
            "Up":"Down",
            "Down":"Up",
            "Left":"Right",
            "Right":"Left"
        }
        if nueva != opuestas[self.direccion]:
            self.direccion = nueva
    def mover(self):
        f,c = self.serpiente[0]
        if self.direccion=="Up":
            cabeza=(f-1,c)
        elif self.direccion=="Down":
            cabeza=(f+1,c)
        elif self.direccion=="Left":
            cabeza=(f,c-1)
        else:
            cabeza=(f,c+1)
        self.serpiente.insert(0,cabeza)
        if cabeza==self.manzana:
            self.puntaje +=1
            self.lbl.config(text=f"Puntaje: {self.puntaje}")
            self.manzana=self.comida()
        else:
            self.serpiente.pop()
    def chocar(self):
        f,c=self.serpiente[0]
        if f==0 or f==F-1:
            return True
        if c==0 or c==C-1:
            return True
        if self.serpiente[0] in self.serpiente[1:]:
            return True
        return False
    def dibujar(self):
        self.canvas.delete("all")

        self.canvas.create_rectangle(
            0,
            0,
            C*TAM,
            F*TAM,
            outline="white",
            width=2
        )
        f,c=self.manzana
        self.canvas.create_oval(
            c*TAM,
            f*TAM,
            (c+1)*TAM,
            (f+1)*TAM,
            fill="red"
        )
        for i,(f,c) in enumerate(self.serpiente):
            color="lime" if i==0 else "green"
            self.canvas.create_rectangle(
                c*TAM,
                f*TAM,
                (c+1)*TAM,
                (f+1)*TAM,
                fill=color,
                outline="black"
            )
    def actualizar(self):
        self.mover()
        if self.chocar():
            self.canvas.create_text(
                C*TAM//2,
                F*TAM//2,
                text="GAME OVER",
                fill="red",
                font=("Arial",30,"bold")
            )
            self.canvas.create_text(
                C*TAM//2,
                F*TAM//2+40,
                text=f"Puntaje: {self.puntaje}",
                fill="white",
                font=("Arial",18)
            )
            return
        self.dibujar()
        self.ventana.after(150,self.actualizar)
ventana=tk.Tk()
SnakeGame(ventana)
ventana.mainloop()