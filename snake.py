import curses
import random
import time
F=15
C=25
def comida(serpiente):
    while True:
        fila=random.randint(1, F-2)
        columna=random.randint(1, C-2)
        if(fila, columna) not in serpiente:
            return(fila, columna)

def tablero(pantalla, serpiente, manzana, puntaje):
    pantalla.clear()
    for i in range(F):
        for j in range(C):
            if i==0 or i==F-1 or j==0 or j==C-1:
                pantalla.addch(i, j, "#")
            elif(i, j)==manzana:
                pantalla.addch(i, j, "*")
            elif(i, j) in serpiente[0]:
                pantalla.addch(i, j, "^")
            elif(i, j) in serpiente:
                pantalla.addch(i, j, "O")
            else:
                pantalla.addch(i, j, " ")
    pantalla.addstr(F, 0, f"Puntaje: {puntaje}")
    pantalla.refresh()
  
def mover(serpiente, direccion):
    cab_fil, cab_col= serpiente[0]
    if direccion==curses.KEY_UP:
        nueva_cab=(cab_fil-1, cab_col)
    elif direccion==curses.KEY_DOWN:
        nueva_cab=(cab_fil+1, cab_col)
    elif direccion==curses.KEY_LEFT:
        nueva_cab=(cab_fil, cab_col-1)
    else: 
        nueva_cab=(cab_fil, cab_col+1)
    serpiente.insert(0, nueva_cab)
    return nueva_cab

def chocar(cabeza, serpiente):
    fil, col= cabeza
    if fil==0 or fil==F-1:
        return True
    if col==0 or col==C-1:
        return True
    if cabeza in serpiente[1:]:
        return True
    return False

def jugar(pantalla):
    curses.curs_set(0)
    pantalla.nodelay(True)
    pantalla.keypad(True)
    serpiente=[(6, 4), (6,3), (6,2)]
    manzana= comida(serpiente)
    puntaje=0
    direccion = curses.KEY_RIGHT
    while True:
        tablero(pantalla, serpiente, manzana, puntaje)
        tecla= pantalla.getch()
        if tecla in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
            direccion=tecla
        cabeza =mover(serpiente, direccion)
        if chocar(cabeza, serpiente):
            pantalla.clear
            pantalla.addstr(5, 5, "GAME OVER")
            pantalla.addstr(6, 5, f"Puntaje: {puntaje}")
            pantalla.refresh()
            time.sleep(3)
            break
        if cabeza == manzana:
            puntaje = puntaje+1
            manzana= comida(serpiente)
        else:
            serpiente.pop()
        time.sleep(0.15)
curses.wrapper(jugar)

