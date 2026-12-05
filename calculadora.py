"""
calculadora.py
==============
Módulo PRINCIPAL (de propósito específico): una calculadora de matrices
con menú que usa el módulo de propósito general 'matrices.py'.

Cómo se cumplen los requisitos del enunciado:
  1. Colección de matrices en memoria -> un DICCIONARIO (tema 7) en el que
     la clave es el nombre que el usuario le da a la matriz ('A', 'B'...)
     y el valor es el objeto Matriz. Puede crecer todo lo que se quiera.
  2. Guardar en disco -> SERIALIZACIÓN con pickle (tema 8). Se guarda el
     diccionario ENTERO de una sola vez con dump(), y sólo cuando el
     usuario lo pide: así se accede al disco lo mínimo posible.
  3. Línea de comandos -> argv (tema 8). Si se ejecuta
         python calculadora.py misdatos.dat
     se cargan con load() las matrices guardadas en ese archivo.

Para ejecutarlo:  python calculadora.py   (o con un archivo, como arriba)
"""

from sys import argv
from os import path
from pickle import dump, load

# Importamos nuestro módulo propio (tema 6, "Módulos")
from matrices import leer_matriz, identidad, aleatoria, diagonal


# ======================================================================
# Funciones para pedir datos al usuario
# ======================================================================

def pedir_entero(mensaje, minimo, maximo):
    """Pide un entero entre minimo y maximo, repitiendo hasta que sea
    válido."""
    numero = int(input(mensaje))
    while numero < minimo or numero > maximo:
        print('Valor incorrecto, debe estar entre', minimo, 'y', maximo)
        numero = int(input(mensaje))
    return numero


def elegir_matriz(matrices, mensaje='¿Qué matriz? '):
    """Muestra los nombres de las matrices guardadas y pide uno válido."""
    print('Matrices disponibles:', ', '.join(matrices.keys()))
    nombre = input(mensaje)
    while nombre not in matrices:
        print('No existe ninguna matriz con ese nombre')
        nombre = input(mensaje)
    return matrices[nombre]


def guardar_resultado(matrices, resultado):
    """Muestra el resultado de una operación y lo guarda en la colección
    con el nombre que diga el usuario. Si el resultado es None, es que la
    operación no se podía hacer."""
    if resultado is None:
        print('No se puede realizar esa operación con esas matrices.')
    else:
        print('Resultado:')
        resultado.mostrar()
        nombre = input('Nombre para guardar el resultado (Intro = no guardar): ')
        if nombre != '':
            matrices[nombre] = resultado


# ======================================================================
# Una función para cada opción del menú (diseño descendente, tema 6)
# ======================================================================

def opcion_leer(matrices):
    guardar_resultado(matrices, leer_matriz())


def opcion_identidad(matrices):
    n = pedir_entero('Orden: ', 1, 100)
    guardar_resultado(matrices, identidad(n))


def opcion_aleatoria(matrices):
    filas = pedir_entero('Filas: ', 1, 100)
    columnas = pedir_entero('Columnas: ', 1, 100)
    minimo = int(input('Valor mínimo: '))
    maximo = pedir_entero('Valor máximo: ', minimo, minimo + 1000000)
    guardar_resultado(matrices, aleatoria(filas, columnas, minimo, maximo))


def opcion_diagonal(matrices):
    # El vector se escribe en una línea separado por espacios: 1 2 3
    texto = input('Elementos del vector separados por espacios: ')
    vector = []
    for trozo in texto.split():
        vector.append(float(trozo))
    if len(vector) == 0:
        print('El vector no puede estar vacío')
    else:
        guardar_resultado(matrices, diagonal(vector))


def opcion_mostrar(matrices):
    for nombre in matrices:
        print('Matriz', nombre, '({0}x{1}):'.format(matrices[nombre].filas,
                                                    matrices[nombre].columnas))
        matrices[nombre].mostrar()


def opcion_redimensionar(matrices):
    m = elegir_matriz(matrices)
    filas = pedir_entero('Nuevas filas: ', 1, 100)
    columnas = pedir_entero('Nuevas columnas: ', 1, 100)
    guardar_resultado(matrices, m.redimensionar(filas, columnas))


def opcion_remodelar(matrices):
    m = elegir_matriz(matrices)
    print('Tiene', m.filas * m.columnas, 'elementos')
    filas = pedir_entero('Nuevas filas: ', 1, 10000)
    columnas = pedir_entero('Nuevas columnas: ', 1, 10000)
    guardar_resultado(matrices, m.remodelar(filas, columnas))


def opcion_magica(matrices):
    m = elegir_matriz(matrices)
    if m.es_magica():
        print('La matriz ES mágica')
    else:
        print('La matriz NO es mágica')


def opcion_traspuesta(matrices):
    m = elegir_matriz(matrices)
    guardar_resultado(matrices, m.traspuesta())


def opcion_elemental(matrices):
    m = elegir_matriz(matrices)
    print('1) Intercambiar dos filas/columnas')
    print('2) Multiplicar una fila/columna por un número distinto de 0')
    print('3) Sumar a una fila/columna otra multiplicada por un número')
    tipo = pedir_entero('Tipo de operación: ', 1, 3)
    sobre = input('¿Filas (f) o columnas (c)? ')
    # Según la elección, el máximo índice es el nº de filas o de columnas
    if sobre == 'c':
        maximo = m.columnas
    else:
        maximo = m.filas
    # El usuario cuenta desde 1 y el módulo desde 0: por eso restamos 1
    i = pedir_entero('Índice (1-{0}): '.format(maximo), 1, maximo) - 1
    if tipo == 1:
        j = pedir_entero('Otro índice (1-{0}): '.format(maximo), 1, maximo) - 1
        if sobre == 'c':
            resultado = m.intercambiar_columnas(i, j)
        else:
            resultado = m.intercambiar_filas(i, j)
    elif tipo == 2:
        k = float(input('Número por el que multiplicar: '))
        if sobre == 'c':
            resultado = m.multiplicar_columna(i, k)
        else:
            resultado = m.multiplicar_fila(i, k)
    else:
        j = pedir_entero('Índice de la que se suma (1-{0}): '.format(maximo),
                         1, maximo) - 1
        k = float(input('Número por el que se multiplica: '))
        if sobre == 'c':
            resultado = m.sumar_columna(i, j, k)
        else:
            resultado = m.sumar_fila(i, j, k)
    guardar_resultado(matrices, resultado)


def opcion_voltear(matrices):
    m = elegir_matriz(matrices)
    sentido = input('¿Horizontal (h) o vertical (v)? ')
    if sentido == 'v':
        guardar_resultado(matrices, m.voltear_vertical())
    else:
        guardar_resultado(matrices, m.voltear_horizontal())


def opcion_rotar(matrices):
    m = elegir_matriz(matrices)
    giros = int(input('Giros de 90º (positivo = horario, negativo = antihorario): '))
    guardar_resultado(matrices, m.rotar(giros))


def opcion_desplazar(matrices):
    m = elegir_matriz(matrices)
    sobre = input('¿Filas (f) o columnas (c)? ')
    n = int(input('Posiciones (positivo = abajo/derecha, negativo = arriba/izquierda): '))
    if sobre == 'c':
        guardar_resultado(matrices, m.desplazar_columnas(n))
    else:
        guardar_resultado(matrices, m.desplazar_filas(n))


def opcion_suma(matrices):
    a = elegir_matriz(matrices, 'Primera matriz: ')
    b = elegir_matriz(matrices, 'Segunda matriz: ')
    guardar_resultado(matrices, a + b)       # llama a __add__


def opcion_resta(matrices):
    a = elegir_matriz(matrices, 'Primera matriz: ')
    b = elegir_matriz(matrices, 'Segunda matriz: ')
    guardar_resultado(matrices, a - b)       # llama a __sub__


def opcion_producto(matrices):
    a = elegir_matriz(matrices, 'Primera matriz: ')
    b = elegir_matriz(matrices, 'Segunda matriz: ')
    guardar_resultado(matrices, a * b)       # llama a __mul__


def opcion_borrar(matrices):
    nombre = input('Nombre de la matriz a borrar: ')
    if nombre in matrices:
        del matrices[nombre]
        print('Matriz borrada')
    else:
        print('No existe ninguna matriz con ese nombre')


# ======================================================================
# Serialización (tema 8): guardar y cargar TODA la colección de golpe
# ======================================================================

def guardar_archivo(matrices):
    """Guarda el diccionario completo en un archivo binario con pickle."""
    nombre = input('Nombre del archivo: ')
    fichero = open(nombre, 'wb')     # 'wb': escritura en modo binario
    dump(matrices, fichero)
    fichero.close()
    print('Se han guardado', len(matrices), 'matrices en', nombre)


def cargar_archivo(nombre):
    """Devuelve el diccionario guardado en el archivo 'nombre'. Si el
    archivo no existe, devuelve un diccionario vacío."""
    if path.exists(nombre):          # comprobamos antes de abrir (tema 8)
        fichero = open(nombre, 'rb')     # 'rb': lectura en modo binario
        matrices = load(fichero)
        fichero.close()
        print('Se han cargado', len(matrices), 'matrices de', nombre)
    else:
        print('El archivo', nombre, 'no existe. Se empieza sin matrices.')
        matrices = {}
    return matrices


# ======================================================================
# Menú (mismo esquema que "Gestión de menús" del tema 6)
# ======================================================================

def menu():
    """Muestra el menú y devuelve la opción elegida (entero de 0 a 19)."""
    print()
    print('========== CALCULADORA DE MATRICES ==========')
    print(' 1) Introducir matriz por teclado')
    print(' 2) Crear matriz identidad')
    print(' 3) Crear matriz aleatoria')
    print(' 4) Crear matriz diagonal a partir de un vector')
    print(' 5) Mostrar todas las matrices')
    print(' 6) Redimensionar')
    print(' 7) Cambiar dimensiones (mismo nº de elementos)')
    print(' 8) Comprobar si es mágica')
    print(' 9) Traspuesta')
    print('10) Operación elemental (filas o columnas)')
    print('11) Voltear (horizontal o vertical)')
    print('12) Rotar 90º')
    print('13) Desplazamiento circular (filas o columnas)')
    print('14) Suma')
    print('15) Resta')
    print('16) Producto')
    print('17) Borrar una matriz')
    print('18) Guardar las matrices en un archivo')
    print(' 0) Salir')
    return pedir_entero('Opción: ', 0, 18)


# ======================================================================
# Programa principal
# ======================================================================

# Requisito 3: si nos pasan un archivo por línea de comandos, lo cargamos.
# argv[0] es el nombre del programa y argv[1] el primer parámetro.
if len(argv) > 1:
    matrices = cargar_archivo(argv[1])
else:
    matrices = {}

opcion = menu()
while opcion != 0:
    # Las opciones 6 a 16 necesitan alguna matriz ya creada
    if 6 <= opcion <= 16 and len(matrices) == 0:
        print('Primero tienes que crear alguna matriz')
    elif opcion == 1:
        opcion_leer(matrices)
    elif opcion == 2:
        opcion_identidad(matrices)
    elif opcion == 3:
        opcion_aleatoria(matrices)
    elif opcion == 4:
        opcion_diagonal(matrices)
    elif opcion == 5:
        opcion_mostrar(matrices)
    elif opcion == 6:
        opcion_redimensionar(matrices)
    elif opcion == 7:
        opcion_remodelar(matrices)
    elif opcion == 8:
        opcion_magica(matrices)
    elif opcion == 9:
        opcion_traspuesta(matrices)
    elif opcion == 10:
        opcion_elemental(matrices)
    elif opcion == 11:
        opcion_voltear(matrices)
    elif opcion == 12:
        opcion_rotar(matrices)
    elif opcion == 13:
        opcion_desplazar(matrices)
    elif opcion == 14:
        opcion_suma(matrices)
    elif opcion == 15:
        opcion_resta(matrices)
    elif opcion == 16:
        opcion_producto(matrices)
    elif opcion == 17:
        opcion_borrar(matrices)
    elif opcion == 18:
        guardar_archivo(matrices)
    opcion = menu()

print('¡Hasta luego!')
