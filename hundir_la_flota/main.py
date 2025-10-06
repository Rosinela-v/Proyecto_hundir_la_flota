import random
import numpy as np
import time
from juego import crear_tablero, colocar_barcos, mostrar_tablero, disparar, todos_barcos_hundidos

def jugar():
    time.sleep(1)
    print("       Batbattleship\n")
    print("""\n   ─────█ █ █─────────
     ───████████───────
     ▀████████████████▀""")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    
    tamaño = 10
    tablero_jugador = crear_tablero(tamaño)
    tablero_maquina = crear_tablero(tamaño)
    barcos = [4, 3, 3, 2, 2, 2]
    colocar_barcos(tablero_jugador, barcos)
    colocar_barcos(tablero_maquina, barcos)
    
    disparos_maquina = set()
    
    while True:
    
        print("\nTU TABLERO:")
        mostrar_tablero(tablero_jugador, ocultar=False)
        
        print("\nTABLERO DE LA MÁQUINA:")
        mostrar_tablero(tablero_maquina, ocultar=True)

        print("\nTU TURNO:")
        while True:
            try:
                fila = int(input("Fila (0-9): "))
                columna = int(input("Columna (0-9): "))
                
                if 0 <= fila < tamaño and 0 <= columna < tamaño:
                    resultado = disparar(tablero_maquina, fila, columna)
                    print(f"Resultado: {resultado}")
                    break
                else:
                    print("Los numeros estan fuera del tablero")
            except ValueError:
                print("Coloca otros numeros")

        if todos_barcos_hundidos(tablero_maquina):
            print("Has Ganado")
            print("Tablero enemigo:")
            mostrar_tablero(tablero_maquina, ocultar=False)
            break

        print("******** TURNO DEL ENEMIGO: ********")
        time.sleep(2)
        while True:
            fila = random.randint(0, tamaño-1)
            columna = random.randint(0, tamaño-1)
            
            if (fila, columna) not in disparos_maquina:
                disparos_maquina.add((fila, columna))
                resultado = disparar(tablero_jugador, fila, columna)
                print(f"El enemigo disparo en ({fila}, {columna}) -> {resultado}")
                break

        if todos_barcos_hundidos(tablero_jugador):
            print("\nHas Perdido")
            print("TU TABLERO FINAL:")
            mostrar_tablero(tablero_jugador, ocultar=False)
            break

if __name__ == "__main__":

    while True:
        print("""\n   ─────█ █ █─────────
     ───████████───────
     ▀████████████████▀""")
        print("       Batbattleship\n")
        print("1 --- Iniciar el juego ---")
        print("2 --- Salir del Juego --- \n")
        
        opcion = input("Elige:\n1-Iniciar\n2- Salir\n")
        
        if opcion == "1":
            jugar()
        elif opcion == "2":
            print("Adios!")
            break