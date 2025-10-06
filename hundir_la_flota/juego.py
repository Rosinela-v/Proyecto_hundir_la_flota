import random
import numpy as np

def crear_tablero(tamaño=10):
    tablero = np.full((tamaño, tamaño), " ")
    return tablero

def mostrar_tablero(tablero, ocultar=True):
    
    tamaño = len(tablero)
    
    print("   ", end="")

    for i in range(tamaño):
        print(i, end=" ")
    print()
    
    for i in range(tamaño):
        print(f"{i}  ", end="")
        for j in range(tamaño):
            if ocultar and tablero[i][j] == "🚢":
                print(" ", end=" ")
            else:
                print(tablero[i][j], end=" ")
        print()

def crear_barco(eslora, tamaño_tablero):
    while True:
        direccion = random.choice([0, 1])
        
        if direccion == 0: 
            fila = random.choice(range(tamaño_tablero))
            columna = random.choice(range(tamaño_tablero - eslora + 1))
            coords = [(fila, columna + i) for i in range(eslora)]
        else: 
            fila = random.choice(range(tamaño_tablero - eslora + 1))
            columna = random.choice(range(tamaño_tablero))
            coords = [(fila + i, columna) for i in range(eslora)]

        if all(0 <= f < tamaño_tablero and 0 <= c < tamaño_tablero for f, c in coords):
            return coords

def colocar_barco(tablero, coords):
    for fila, columna in coords:
        tablero[fila][columna] = "🚢"

def colocar_barcos(tablero, barcos):
    tamaño = len(tablero)
    barcos_colocados = []
    
    for eslora in barcos:
        while True:
            nuevo_barco = crear_barco(eslora, tamaño)
            
            superposicion = False
            for coord in nuevo_barco:
                if coord in barcos_colocados:
                    superposicion = True
                    break
            
            if not superposicion:
                colocar_barco(tablero, nuevo_barco)
                for coord in nuevo_barco:
                    barcos_colocados.append(coord)
                break

def disparar(tablero, fila, columna):
    if tablero[fila][columna] == "🚢":
        tablero[fila][columna] = "💥"
        return "💥💥Tocado💥💥"
    elif tablero[fila][columna] == " ":
        tablero[fila][columna] = "🌊"
        return "🌊 Agua 🌊"
    else:
        return "Ya has disparado aqui, intenda de nuevo en otro lado"

def todos_barcos_hundidos(tablero):
    return "🚢" not in tablero