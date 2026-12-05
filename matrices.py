"""
matrices.py
===========
Módulo de PROPÓSITO GENERAL (reutilizable) para trabajar con matrices de
dimensiones arbitrarias.

Idea básica (tema 5 de los apuntes): una matriz se guarda como una
"lista de listas", donde cada lista interna es una fila.
    M = [[1, 2, 3],
         [4, 5, 6]]      -> 2 filas x 3 columnas, el elemento M(1,2) es M[0][1]

Toda esa lista de listas se mete dentro de una CLASE llamada Matriz
(tema 7), y las operaciones se programan como MÉTODOS de la clase.

Criterio que seguimos en todo el módulo:
  * Las operaciones NO modifican la matriz original: devuelven una matriz
    NUEVA con el resultado. Así se evitan sorpresas con las referencias
    (tema 7, "Copia de objetos").
  * Si una operación no se puede hacer (por ejemplo, sumar matrices de
    distinto tamaño), el método devuelve None. El programa que use el
    módulo es quien decide qué mensaje mostrar.
  * Los índices de filas y columnas empiezan en 0, como en las listas de
    Python. (El programa principal se encarga de pedirlos empezando en 1.)

Sólo se usa la biblioteca estándar de Python (módulo random).
"""

from random import randint


class Matriz:
    """Matriz de 'filas' x 'columnas' guardada como una lista de listas."""

    # ------------------------------------------------------------------
    # Constructor y métodos básicos
    # ------------------------------------------------------------------

    def __init__(self, filas, columnas, valor=0):
        """Crea una matriz de filas x columnas con todos los elementos
        iguales a 'valor' (por defecto, la matriz nula)."""
        self.filas = filas
        self.columnas = columnas
        # Creamos las filas UNA A UNA con append. Si hiciéramos
        # [[0] * columnas] * filas, todas las filas serían la misma
        # lista (se copia la referencia) -> error típico del tema 5.
        self.datos = []
        for i in range(filas):
            self.datos.append([valor] * columnas)

    def __str__(self):
        """Devuelve la matriz como texto, fila a fila, para poder hacer
        print(m). El formato 'g' muestra 1 en vez de 1.0 y redondea
        decimales feos como 0.30000000000000004."""
        cadena = ''
        for fila in self.datos:
            for elemento in fila:
                cadena += '{0:>9g}'.format(elemento)
            cadena += '\n'
        return cadena

    def mostrar(self):
        """(2) Presenta la matriz en pantalla."""
        print(self)

    def copiar(self):
        """Devuelve una copia PROFUNDA de la matriz: se copia cada fila
        con [:] para que la copia y el original no compartan listas."""
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            nueva.datos[i] = self.datos[i][:]
        return nueva

    def es_cuadrada(self):
        """Devuelve True si la matriz tiene tantas filas como columnas."""
        return self.filas == self.columnas

    # ------------------------------------------------------------------
    # (1) Lectura por teclado
    # ------------------------------------------------------------------

    def leer(self):
        """(1) Rellena la matriz pidiendo cada elemento por teclado
        (mismo esquema que en el tema 5)."""
        for i in range(self.filas):
            for j in range(self.columnas):
                texto = 'M({0},{1}): '.format(i + 1, j + 1)
                self.datos[i][j] = float(input(texto))

    # ------------------------------------------------------------------
    # (6) y (7) Cambios de tamaño
    # ------------------------------------------------------------------

    def redimensionar(self, filas, columnas):
        """(6) Devuelve una matriz de filas x columnas. Se conservan los
        elementos que caben en el nuevo tamaño; si la nueva matriz es más
        grande, los huecos se rellenan con ceros."""
        nueva = Matriz(filas, columnas)
        # Sólo recorremos la zona común a las dos matrices
        for i in range(min(filas, self.filas)):
            for j in range(min(columnas, self.columnas)):
                nueva.datos[i][j] = self.datos[i][j]
        return nueva

    def remodelar(self, filas, columnas):
        """(7) Transforma la matriz en otra con el MISMO número de
        elementos (cardinal) pero distintas dimensiones. Los elementos se
        leen y se colocan recorriendo por filas.
        Ejemplo: 2x3 -> 3x2,  [[1,2,3],[4,5,6]] -> [[1,2],[3,4],[5,6]]
        Devuelve None si filas * columnas no coincide."""
        if filas * columnas != self.filas * self.columnas:
            return None
        # 1) Ponemos todos los elementos seguidos en una sola lista
        elementos = []
        for fila in self.datos:
            elementos = elementos + fila
        # 2) El elemento número k va a la fila k // columnas y a la
        #    columna k % columnas de la nueva matriz
        nueva = Matriz(filas, columnas)
        for k in range(len(elementos)):
            nueva.datos[k // columnas][k % columnas] = elementos[k]
        return nueva

    # ------------------------------------------------------------------
    # (8) Matriz mágica
    # ------------------------------------------------------------------

    def es_magica(self):
        """(8) Una matriz es mágica si es cuadrada y TODAS sus filas, sus
        columnas y sus dos diagonales suman lo mismo."""
        if not self.es_cuadrada():
            return False
        n = self.filas
        # Guardamos en una lista todas las sumas que hay que comparar
        sumas = []
        for fila in self.datos:                     # sumas de las filas
            sumas.append(sum(fila))
        for fila in self.traspuesta().datos:        # columnas = filas de
            sumas.append(sum(fila))                 # la traspuesta
        diagonal = 0
        antidiagonal = 0
        for i in range(n):
            diagonal += self.datos[i][i]
            antidiagonal += self.datos[i][n - 1 - i]
        sumas.append(diagonal)
        sumas.append(antidiagonal)
        # Es mágica si todas las sumas son iguales a la primera
        for s in sumas:
            if s != sumas[0]:
                return False
        return True

    # ------------------------------------------------------------------
    # (9) Traspuesta
    # ------------------------------------------------------------------

    def traspuesta(self):
        """(9) Devuelve la traspuesta: la fila i pasa a ser la columna i."""
        nueva = Matriz(self.columnas, self.filas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[j][i] = self.datos[i][j]
        return nueva

    # ------------------------------------------------------------------
    # (10) Operaciones elementales
    # Se programan para FILAS. Para COLUMNAS reutilizamos lo anterior:
    # trasponer, hacer la operación con filas y volver a trasponer.
    # ------------------------------------------------------------------

    def intercambiar_filas(self, i, j):
        """(10a) Intercambia las filas i y j:  Fi <-> Fj."""
        nueva = self.copiar()
        nueva.datos[i], nueva.datos[j] = nueva.datos[j], nueva.datos[i]
        return nueva

    def multiplicar_fila(self, i, k):
        """(10b) Multiplica la fila i por un número k distinto de 0:
        Fi <- k * Fi. Devuelve None si k es 0 (no sería elemental)."""
        if k == 0:
            return None
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = k * nueva.datos[i][c]
        return nueva

    def sumar_fila(self, i, j, k):
        """(10c) Suma a la fila i la fila j multiplicada por k:
        Fi <- Fi + k * Fj  (i y j deben ser distintas)."""
        if i == j:
            return None
        nueva = self.copiar()
        for c in range(self.columnas):
            nueva.datos[i][c] = nueva.datos[i][c] + k * nueva.datos[j][c]
        return nueva

    def intercambiar_columnas(self, i, j):
        """(10a) Intercambia las columnas i y j:  Ci <-> Cj."""
        return self.traspuesta().intercambiar_filas(i, j).traspuesta()

    def multiplicar_columna(self, i, k):
        """(10b) Ci <- k * Ci  (devuelve None si k es 0)."""
        resultado = self.traspuesta().multiplicar_fila(i, k)
        if resultado is None:
            return None
        return resultado.traspuesta()

    def sumar_columna(self, i, j, k):
        """(10c) Ci <- Ci + k * Cj  (devuelve None si i == j)."""
        resultado = self.traspuesta().sumar_fila(i, j, k)
        if resultado is None:
            return None
        return resultado.traspuesta()

    # ------------------------------------------------------------------
    # (11) Volteos
    # ------------------------------------------------------------------

    def voltear_horizontal(self):
        """(11) Volteo horizontal (efecto espejo izquierda-derecha):
        se invierte el orden de los elementos de cada fila."""
        nueva = self.copiar()
        for i in range(self.filas):
            nueva.datos[i] = nueva.datos[i][::-1]   # [::-1] invierte la lista
        return nueva

    def voltear_vertical(self):
        """(11) Volteo vertical (arriba-abajo): se invierte el orden de
        las filas."""
        nueva = self.copiar()
        nueva.datos = nueva.datos[::-1]
        return nueva

    # ------------------------------------------------------------------
    # (12) Rotación
    # ------------------------------------------------------------------

    def rotar(self, giros=1):
        """(12) Gira la matriz 90º en sentido horario 'giros' veces.
        Truco: girar 90º a la derecha = trasponer + voltear horizontal.
        Con giros negativos gira en sentido antihorario (-1 equivale a 3
        giros horarios, porque -1 % 4 vale 3)."""
        nueva = self.copiar()
        for g in range(giros % 4):      # 4 giros dejan la matriz igual
            nueva = nueva.traspuesta().voltear_horizontal()
        return nueva

    # ------------------------------------------------------------------
    # (13) Desplazamiento circular
    # ------------------------------------------------------------------

    def desplazar_filas(self, n):
        """(13) Desplaza las filas n posiciones hacia abajo de forma
        circular: las que se salen por abajo entran por arriba.
        Con n negativo se desplazan hacia arriba."""
        nueva = self.copiar()
        n = n % self.filas
        # Las n últimas filas pasan delante del resto
        nueva.datos = nueva.datos[self.filas - n:] + nueva.datos[:self.filas - n]
        return nueva

    def desplazar_columnas(self, n):
        """(13) Desplaza las columnas n posiciones hacia la derecha de forma
        circular (reutilizamos desplazar_filas con la traspuesta)."""
        return self.traspuesta().desplazar_filas(n).traspuesta()

    # ------------------------------------------------------------------
    # (14) y (15) Suma, resta y producto
    # Usamos los métodos especiales del tema 7 para poder escribir
    # A + B, A - B y A * B directamente.
    # ------------------------------------------------------------------

    def __add__(self, otra):
        """(14) Suma: A + B. Devuelve None si las dimensiones no coinciden."""
        return self._sumar_o_restar(otra, 1)

    def __sub__(self, otra):
        """(14) Resta: A - B. Devuelve None si las dimensiones no coinciden."""
        return self._sumar_o_restar(otra, -1)

    def _sumar_o_restar(self, otra, signo):
        """Método auxiliar para no repetir código: la resta es una suma
        en la que los elementos de la otra matriz llevan signo -1."""
        if self.filas != otra.filas or self.columnas != otra.columnas:
            return None
        nueva = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                nueva.datos[i][j] = self.datos[i][j] + signo * otra.datos[i][j]
        return nueva

    def __mul__(self, otra):
        """(15) Producto A * B (A de p x q, B de q x r -> resultado p x r).
        Devuelve None si las columnas de A no coinciden con las filas de B."""
        if self.columnas != otra.filas:
            return None
        nueva = Matriz(self.filas, otra.columnas)
        for i in range(self.filas):
            for j in range(otra.columnas):
                for k in range(self.columnas):
                    nueva.datos[i][j] += self.datos[i][k] * otra.datos[k][j]
        return nueva


# ======================================================================
# Funciones auxiliares que CREAN matrices nuevas.
# Son funciones (y no métodos) porque, cuando se llaman, todavía no existe
# ninguna matriz sobre la que aplicar un método.
# ======================================================================

def leer_matriz():
    """(1) Pide por teclado las dimensiones y los elementos de una matriz."""
    filas = int(input('¿Filas? '))
    columnas = int(input('¿Columnas? '))
    m = Matriz(filas, columnas)
    m.leer()
    return m


def identidad(n):
    """(3) Matriz identidad de orden n: unos en la diagonal, ceros fuera."""
    m = Matriz(n, n)
    for i in range(n):
        m.datos[i][i] = 1
    return m


def aleatoria(filas, columnas, minimo=0, maximo=9):
    """(4) Matriz de filas x columnas con números enteros al azar entre
    minimo y maximo (ambos incluidos)."""
    m = Matriz(filas, columnas)
    for i in range(filas):
        for j in range(columnas):
            m.datos[i][j] = randint(minimo, maximo)
    return m


def diagonal(vector):
    """(5) Matriz diagonal cuya diagonal principal son los elementos del
    vector (una lista). Ejemplo: [1, 2, 3] -> 3x3 con 1, 2, 3 en la
    diagonal y ceros en el resto."""
    n = len(vector)
    m = Matriz(n, n)
    for i in range(n):
        m.datos[i][i] = vector[i]
    return m


# ======================================================================
# Programa principal POR DEFECTO: sólo se ejecuta si lanzamos este
# archivo directamente (python matrices.py), no cuando se importa desde
# otro módulo (tema 6, "Prueba de los módulos"). Es una pequeña prueba,
# sin apenas condicionales ni bucles.
# ======================================================================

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
