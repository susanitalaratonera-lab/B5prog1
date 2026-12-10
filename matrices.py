"""Módulo de propósito general para operar con matrices."""

from random import randint


class Matriz:

    def __init__(self, filas, columnas, valor=0):
        self.filas = filas
        self.columnas = columnas
        # Cada fila se crea por separado para que no compartan la misma lista
        self.datos = []
        for i in range(filas):
            self.datos.append([valor] * columnas)

    def __str__(self):
        cadena = ''
        for fila in self.datos:
            for elemento in fila:
                cadena += str(elemento) + '\t'
            cadena += '\n'
        return cadena

    def mostrar(self):
        print(self)

    def leer(self):
        for i in range(self.filas):
            for j in range(self.columnas):
                texto = 'M(' + str(i + 1) + ',' + str(j + 1) + '): '
                self.datos[i][j] = float(input(texto))

    # Casi todas las operaciones siguen el mismo molde: se crea una matriz
    # nueva, se recorre la original y se coloca cada elemento en su sitio.
    # Así nunca se modifica la matriz original.

    def copiar(self):
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][j] = self.datos[i][j]
        return nueva

    def traspuesta(self):
        nueva = Matriz(self.columnas, self.filas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[j][i] = self.datos[i][j]
        return nueva

    def voltear_horizontal(self):
        # La primera columna pasa a ser la última
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][self.columnas - 1 - j] = self.datos[i][j]
        return nueva

    def voltear_vertical(self):
        # La primera fila pasa a ser la última
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[self.filas - 1 - i][j] = self.datos[i][j]
        return nueva

    def rotar(self):
        # Gira 90º a la derecha: la primera fila pasa a ser la última columna
        nueva = Matriz(self.columnas, self.filas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[j][self.filas - 1 - i] = self.datos[i][j]
        return nueva

    def desplazar_filas(self, n):
        # Desplaza n filas hacia abajo. Con % las que salen por abajo
        # entran por arriba
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[(i + n) % self.filas][j] = self.datos[i][j]
        return nueva

    def desplazar_columnas(self, n):
        # Desplaza n columnas hacia la derecha
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][(j + n) % self.columnas] = self.datos[i][j]
        return nueva

    def redimensionar(self, filas, columnas):
        # Se conservan los elementos que caben y el resto queda a 0
        nueva = Matriz(filas, columnas)
        for i in range(min(filas, self.filas)):
            for j in range(min(columnas, self.columnas)):
                nueva.datos[i][j] = self.datos[i][j]
        return nueva

    def remodelar(self, filas, columnas):
        # Mismos elementos, otras dimensiones. None si no coincide el total
        if filas * columnas != self.filas * self.columnas:
            return None
        nueva = Matriz(filas, columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                k = i * self.columnas + j    # posición del elemento contando por filas
                nueva.datos[k // columnas][k % columnas] = self.datos[i][j]
        return nueva

    def es_magica(self):
        # Filas, columnas y las dos diagonales deben sumar lo mismo
        if self.filas != self.columnas:
            return False
        n = self.filas
        objetivo = sum(self.datos[0])
        for i in range(n):
            suma_fila = 0
            suma_columna = 0
            for j in range(n):
                suma_fila += self.datos[i][j]
                suma_columna += self.datos[j][i]
            if suma_fila != objetivo or suma_columna != objetivo:
                return False
        diagonal = 0
        antidiagonal = 0
        for i in range(n):
            diagonal += self.datos[i][i]
            antidiagonal += self.datos[i][n - 1 - i]
        return diagonal == objetivo and antidiagonal == objetivo

    # Operaciones elementales. Devuelven None si la operación no es válida

    def intercambiar_filas(self, i, j):
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = self.datos[j][c]
            nueva.datos[j][c] = self.datos[i][c]
        return nueva

    def multiplicar_fila(self, i, k):
        # Multiplicar por 0 no es una operación elemental
        if k == 0:
            return None
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = k * self.datos[i][c]
        return nueva

    def sumar_fila(self, i, j, k):
        # Fila i = fila i + k * fila j
        if i == j:
            return None
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = self.datos[i][c] + k * self.datos[j][c]
        return nueva

    def intercambiar_columnas(self, i, j):
        nueva = self.copiar()
        for f in range(self.filas):
            nueva.datos[f][i] = self.datos[f][j]
            nueva.datos[f][j] = self.datos[f][i]
        return nueva

    def multiplicar_columna(self, i, k):
        if k == 0:
            return None
        nueva = self.copiar()
        for f in range(self.filas):
            nueva.datos[f][i] = k * self.datos[f][i]
        return nueva

    def sumar_columna(self, i, j, k):
        # Columna i = columna i + k * columna j
        if i == j:
            return None
        nueva = self.copiar()
        for f in range(self.filas):
            nueva.datos[f][i] = self.datos[f][i] + k * self.datos[f][j]
        return nueva

    # Suma (+), resta (-) y producto (*). Devuelven None si las
    # dimensiones no son compatibles

    def __add__(self, otra):
        if self.filas != otra.filas or self.columnas != otra.columnas:
            return None
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][j] = self.datos[i][j] + otra.datos[i][j]
        return nueva

    def __sub__(self, otra):
        if self.filas != otra.filas or self.columnas != otra.columnas:
            return None
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][j] = self.datos[i][j] - otra.datos[i][j]
        return nueva

    def __mul__(self, otra):
        if self.columnas != otra.filas:
            return None
        nueva = Matriz(self.filas, otra.columnas)
        for i in range(self.filas):
            for j in range(otra.columnas):
                for k in range(self.columnas):
                    nueva.datos[i][j] += self.datos[i][k] * otra.datos[k][j]
        return nueva


# Funciones que crean matrices nuevas

def leer_matriz():
    filas = int(input('¿Filas? '))
    columnas = int(input('¿Columnas? '))
    m = Matriz(filas, columnas)
    m.leer()
    return m


def identidad(n):
    m = Matriz(n, n)
    for i in range(n):
        m.datos[i][i] = 1
    return m


def aleatoria(filas, columnas, minimo=0, maximo=9):
    m = Matriz(filas, columnas)
    for i in range(filas):
        for j in range(columnas):
            m.datos[i][j] = randint(minimo, maximo)
    return m


def diagonal(vector):
    n = len(vector)
    m = Matriz(n, n)
    for i in range(n):
        m.datos[i][i] = vector[i]
    return m


# Prueba del módulo: sólo se ejecuta si se lanza este archivo directamente
if __name__ == '__main__':
    a = Matriz(2, 3)
    a.datos = [[1, 2, 3], [4, 5, 6]]
    print('Matriz A:')
    a.mostrar()
    print('Traspuesta de A:')
    a.traspuesta().mostrar()
    print('A remodelada a 3x2:')
    a.remodelar(3, 2).mostrar()
    print('A girada 90º:')
    a.rotar().mostrar()
    print('A volteada horizontalmente:')
    a.voltear_horizontal().mostrar()
    print('A volteada verticalmente:')
    a.voltear_vertical().mostrar()
    print('A con las columnas desplazadas 1 a la derecha:')
    a.desplazar_columnas(1).mostrar()
    print('A con las filas desplazadas 1 hacia abajo:')
    a.desplazar_filas(1).mostrar()
    print('A con las columnas 1 y 3 intercambiadas:')
    a.intercambiar_columnas(0, 2).mostrar()
    print('A + A:')
    (a + a).mostrar()
    print('A - A:')
    (a - a).mostrar()
    print('A * traspuesta(A):')
    (a * a.traspuesta()).mostrar()
    print('Identidad de orden 3:')
    identidad(3).mostrar()
    print('Diagonal a partir de [7, 8, 9]:')
    diagonal([7, 8, 9]).mostrar()
    print('Aleatoria 2x4:')
    aleatoria(2, 4).mostrar()
    cuadrado = Matriz(3, 3)
    cuadrado.datos = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    print('¿Es mágica [[2,7,6],[9,5,1],[4,3,8]]?', cuadrado.es_magica())
    print('¿Es mágica A?', a.es_magica())
