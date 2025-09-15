import time  # Importar el módulo time para usar time.sleep
import numpy as np
from collections import deque

# Crear un ambiente (campo de fútbol)
ambiente = np.array([
    ['I', 'L', 'O', 'S', 'L', 'L'],
    ['L', 'S', 'L', 'O', 'S', 'L'],
    ['S', 'O', 'L', 'L', 'O', 'L'],
    ['L', 'L', 'O', 'S', 'L', 'S'],
    ['O', 'S', 'L', 'L', 'O', 'L'],
    ['L', 'L', 'L', 'S', 'L', 'I']
])

class Agente_Limpieza:

    def __init__(self, ambiente):
        self.ambiente = ambiente
        self.memoria = set()
        self.inicio = (0, 0)
        self.posicion = self.inicio

        # Inicializamos las zonas sucias y obstáculos
        self.sucias_restantes = set(
            (x, y) for x in range(6) for y in range(6) if ambiente[x, y] == 'S'
        )
        self.obstaculos_restantes = set(
            (x, y) for x in range(6) for y in range(6) if ambiente[x, y] == 'O'
        )

        # Inicializamos los contadores en 0
        self.celdas_limpiadas = 0
        self.obstaculos_removidos = 0

    def limpiar(self, posicion):
        """ Limpiar una celda sucia y la marca como limpia """
        if self.ambiente[posicion] == 'S':
            self.ambiente[posicion] = 'L'  # Cambiar 'S' por 'L' (limpiar la celda)
            self.sucias_restantes.remove(posicion)  # Eliminar la posición de las zonas sucias restantes
            self.celdas_limpiadas += 1
            print(f"Limpiando celda: {posicion}")
            self.mostrar_estado()  # Mostrar el estado del campo después de limpiar la celda

    def movimiento_valido(self, x, y):
        """ Verificar si el movimiento es válido dentro del campo """
        return (0 <= x < 6 and 0 <= y < 6 )

    def cola(self, inicio, objetivo):
        """ Implementación de búsqueda en anchura (BFS) """
        cola = deque([[inicio]])  # Cola para almacenar caminos posibles
        visitados = set([inicio])  # Conjunto para almacenar posiciones visitadas
        while cola:
            camino = cola.popleft()  # Extrae el primer camino de la cola
            x, y = camino[-1]  # Obtiene las coordenadas de la última celda del camino
            if (x, y) == objetivo:
                return camino[1:]

            # Explorar las 4 direcciones posibles (arriba, abajo, izquierda, derecha)
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = x + dx, y + dy
                if self.movimiento_valido(nx, ny) and (nx, ny) not in visitados:
                    visitados.add((nx, ny))
                    cola.append(camino + [(nx, ny)])
        return []

    def ejecutar(self):
        """ Ejecutar el agente inteligente limpiando las celdas sucias y obstáculos """
        print("Ejecutando agente inteligente")

        # Limpiar las celdas sucias ('S') primero
        while self.sucias_restantes:
            sucia_cercana = min(self.sucias_restantes, key=lambda s: len(self.cola(self.posicion, s)))
            camino = self.cola(self.posicion, sucia_cercana)
            for paso in camino:
                self.posicion = paso
                print(f"Moviendo al agente a: {paso}")
                self.memoria.add(paso)
            self.limpiar(self.posicion)

        # Limpiar los obstáculos ('O') con retardo
        while self.obstaculos_restantes:
            obstaculo_cercano = min(self.obstaculos_restantes, key=lambda o: len(self.cola(self.posicion, o)))
            camino = self.cola(self.posicion, obstaculo_cercano)
            for paso in camino:
                self.posicion = paso
                print(f"Moviendo al agente a: {paso}")
                self.memoria.add(paso)
            print(f"Esperando 0.5 segundos para quitar el obstáculo en {self.posicion}...")
            time.sleep(0.5)
            self.retirar_obstaculos(self.posicion)

        print("\nTotales después de la ejecución:")
        print(f"Se han limpiado celdas sucias: {self.celdas_limpiadas}")
        print(f"Se han removido obstáculos: {self.obstaculos_removidos}")

    def retirar_obstaculos(self, posicion):
        """ Quitar un obstáculo  """
        if self.ambiente[posicion] == 'O':
            self.ambiente[posicion] = 'L'  # Cambiar 'O' por 'L' (quitar el obstáculo)
            self.obstaculos_restantes.remove(posicion)  # Eliminar la posición de los obstáculos restantes
            self.obstaculos_removidos += 1
            print(f"Quitando obstáculo: {posicion}")
            self.mostrar_estado()  # Mostrar el estado del campo después de quitar el obstáculo

    def mostrar_estado(self):
        """ Mostrar el estado actual del campo después de limpiar una celda """
        print("\nEstado del ambiente:")
        print(self.ambiente)
        print()

# Instanciar el agente y ejecutar la limpieza
agente = Agente_Limpieza(ambiente)
agente.ejecutar()