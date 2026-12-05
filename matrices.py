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

    def copiar(self):
        # Copia profunda: con [:] cada fila es una lista nueva
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            nueva.datos[i] = self.datos[i][:]
        return nueva

    def es_cuadrada(self):
        return self.filas == self.columnas

    def leer(self):
        for i in range(self.filas):
            for j in range(self.columnas):
                texto = 'M(' + str(i + 1) + ',' + str(j + 1) + '): '
                self.datos[i][j] = float(input(texto))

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
        elementos = []
        for fila in self.datos:
            elementos = elementos + fila
        nueva = Matriz(filas, columnas)
        for k in range(len(elementos)):
            nueva.datos[k // columnas][k % columnas] = elementos[k]
        return nueva

    def es_magica(self):
        # Filas, columnas y las dos diagonales deben sumar lo mismo
        if not self.es_cuadrada():
            return False
        n = self.filas
        sumas = []
        for fila in self.datos:
            sumas.append(sum(fila))
        for fila in self.traspuesta().datos:
            sumas.append(sum(fila))
        diagonal = 0
        antidiagonal = 0
        for i in range(n):
            diagonal += self.datos[i][i]
            antidiagonal += self.datos[i][n - 1 - i]
        sumas.append(diagonal)
        sumas.append(antidiagonal)
        for s in sumas:
            if s != sumas[0]:
                return False
        return True

    def traspuesta(self):
        nueva = Matriz(self.columnas, self.filas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[j][i] = self.datos[i][j]
        return nueva

    # Operaciones elementales con filas

    def intercambiar_filas(self, i, j):
        nueva = self.copiar()
        nueva.datos[i], nueva.datos[j] = nueva.datos[j], nueva.datos[i]
        return nueva

    def multiplicar_fila(self, i, k):
        # Multiplicar por 0 no es una operación elemental
        if k == 0:
            return None
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = k * nueva.datos[i][c]
        return nueva

    def sumar_fila(self, i, j, k):
        # Fila i = fila i + k * fila j
        if i == j:
            return None
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = nueva.datos[i][c] + k * nueva.datos[j][c]
        return nueva

    # Con columnas: se traspone, se opera con filas y se vuelve a trasponer

    def intercambiar_columnas(self, i, j):
        return self.traspuesta().intercambiar_filas(i, j).traspuesta()

    def multiplicar_columna(self, i, k):
        resultado = self.traspuesta().multiplicar_fila(i, k)
        if resultado is None:
            return None
        return resultado.traspuesta()

    def sumar_columna(self, i, j, k):
        resultado = self.traspuesta().sumar_fila(i, j, k)
        if resultado is None:
            return None
        return resultado.traspuesta()

    def voltear_horizontal(self):
        # [::-1] invierte una lista
        nueva = self.copiar()
        for i in range(self.filas):
            nueva.datos[i] = nueva.datos[i][::-1]
        return nueva

    def voltear_vertical(self):
        nueva = self.copiar()
        nueva.datos = nueva.datos[::-1]
        return nueva

    def rotar(self, giros=1):
        # Girar 90º a la derecha = trasponer y voltear horizontalmente.
        # Con giros negativos gira a la izquierda (-1 % 4 = 3)
        nueva = self.copiar()
        for g in range(giros % 4):
            nueva = nueva.traspuesta().voltear_horizontal()
        return nueva

    def desplazar_filas(self, n):
        # Desplaza n filas hacia abajo; las que salen entran por arriba
        nueva = self.copiar()
        n = n % self.filas
        nueva.datos = nueva.datos[self.filas - n:] + nueva.datos[:self.filas - n]
        return nueva

    def desplazar_columnas(self, n):
        # Desplaza n columnas hacia la derecha
        return self.traspuesta().desplazar_filas(n).traspuesta()

    # Suma (+), resta (-) y producto (*). Devuelven None si las
    # dimensiones no son compatibles

    def __add__(self, otra):
        return self._sumar_o_restar(otra, 1)

    def __sub__(self, otra):
        return self._sumar_o_restar(otra, -1)

    def _sumar_o_restar(self, otra, signo):
        if self.filas != otra.filas or self.columnas != otra.columnas:
            return None
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][j] = self.datos[i][j] + signo * otra.datos[i][j]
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
    print('A con las columnas desplazadas 1 a la derecha:')
    a.desplazar_columnas(1).mostrar()
    print('A + A:')
    (a + a).mostrar()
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
