import tkinter as tk
import random
FILAS = 15
COLUMNAS = 25
TAM = 30
BARRERAS = [
    (4,8),(5,8),(6,8),(7,8),(8,8),
    (4,16),(5,16),(6,16),(7,16),(8,16),
    (10,5),(10,6),(10,7),(10,8),
    (3,18),(3,19),(3,20)]
class Snake:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("🐍 Snake")
        self.puntaje = tk.Label(
            ventana,
            text="Puntaje: 0",
            font=("Arial",16,"bold")
        )
        self.puntaje.pack()
        self.canvas = tk.Canvas(
            ventana,
            width=COLUMNAS*TAM,
            height=FILAS*TAM,
            bg="black"
        )
        self.canvas.pack()
        boton = tk.Button(
            ventana,
            text="Reiniciar",
            command=self.reiniciar,
            font=("Arial",12)
        )
        boton.pack(pady=10)
        self.ventana.bind("<Up>", lambda e:self.cambiar("Up"))
        self.ventana.bind("<Down>", lambda e:self.cambiar("Down"))
        self.ventana.bind("<Left>", lambda e:self.cambiar("Left"))
        self.ventana.bind("<Right>", lambda e:self.cambiar("Right"))
        self.reiniciar()
    def reiniciar(self):
        self.serpiente = [(6,4),(6,3),(6,2)]
        self.direccion = "Right"
        self.score = 0
        self.comida = self.nueva_comida()
        self.jugando = True
        self.actualizar()
    def nueva_comida(self):
        while True:
            f = random.randint(1,FILAS-2)
            c = random.randint(1,COLUMNAS-2)
            if (f,c) not in self.serpiente and (f,c) not in BARRERAS:
                return (f,c)
    def cambiar(self,d):
        opuestas = {
            "Up":"Down",
            "Down":"Up",
            "Left":"Right",
            "Right":"Left"
        }
        if d != opuestas[self.direccion]:
            self.direccion = d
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
        if cabeza==self.comida:
            self.score +=1
            self.puntaje.config(text=f"Puntaje: {self.score}")
            self.comida=self.nueva_comida()
        else:
            self.serpiente.pop()
    def choque(self):
        f,c=self.serpiente[0]
        if f==0 or f==FILAS-1:
            return True
        if c==0 or c==COLUMNAS-1:
            return True
        if self.serpiente[0] in self.serpiente[1:]:
            return True
        if self.serpiente[0] in BARRERAS:
            return True
        return False
    def dibujar(self):
        self.canvas.delete("all")
        for i in range(FILAS):
            for j in range(COLUMNAS):
                color="#202020"
                if i==0 or i==FILAS-1 or j==0 or j==COLUMNAS-1:
                    color="gray"
                self.canvas.create_rectangle(
                    j*TAM,
                    i*TAM,
                    (j+1)*TAM,
                    (i+1)*TAM,
                    fill=color,
                    outline="black"
                )
        for f,c in BARRERAS:
            self.canvas.create_rectangle(
                c*TAM,
                f*TAM,
                (c+1)*TAM,
                (f+1)*TAM,
                fill="dim gray",
                outline="white",
                width=2
            )
        f,c=self.comida
        self.canvas.create_oval(
            c*TAM+5,
            f*TAM+5,
            (c+1)*TAM-5,
            (f+1)*TAM-5,
            fill="red"
        )
        for i,(f,c) in enumerate(self.serpiente):
            color="lime" if i==0 else "green"
            self.canvas.create_rectangle(
                c*TAM+2,
                f*TAM+2,
                (c+1)*TAM-2,
                (f+1)*TAM-2,
                fill=color,
                outline="white"
            )
    def actualizar(self):
        if not self.jugando:
            return
        self.mover()
        if self.choque():
            self.jugando=False
            self.dibujar()
            self.canvas.create_text(
                COLUMNAS*TAM//2,
                FILAS*TAM//2,
                text="GAME OVER",
                fill="red",
                font=("Arial",30,"bold")
            )
            return
        self.dibujar()
        self.ventana.after(150,self.actualizar)
root = tk.Tk()
Snake(root)
root.mainloop()