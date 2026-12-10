# Calculadora de matrices: programa principal con un menú que usa el
# módulo matrices.py.
# Uso: python calculadora.py [archivo con matrices guardadas]

from sys import argv
from os import path
from pickle import dump, load

from matrices import leer_matriz, identidad, aleatoria, diagonal


# Pide un entero por teclado hasta que esté entre minimo y maximo
def pedir_entero(mensaje, minimo, maximo):
    numero = int(input(mensaje))
    while numero < minimo or numero > maximo:
        print('Valor incorrecto, debe estar entre', minimo, 'y', maximo)
        numero = int(input(mensaje))
    return numero


# Pide un entero por teclado hasta que sea como mínimo igual a minimo
def pedir_minimo(mensaje, minimo):
    numero = int(input(mensaje))
    while numero < minimo:
        print('Valor incorrecto, debe ser como mínimo', minimo)
        numero = int(input(mensaje))
    return numero


# Muestra los nombres de las matrices guardadas, pide uno que exista y
# devuelve esa matriz
def elegir_matriz(matrices, mensaje='¿Qué matriz? '):
    texto = 'Matrices disponibles:'
    for nombre in matrices:
        texto += ' ' + nombre
    print(texto)
    nombre = input(mensaje)
    while nombre not in matrices:
        print('No existe ninguna matriz con ese nombre')
        nombre = input(mensaje)
    return matrices[nombre]


# Muestra el resultado de una operación y lo guarda con el nombre que diga
# el usuario. Si el resultado es None, avisa de que la operación no se pudo
# hacer
def guardar_resultado(matrices, resultado):
    if resultado is None:
        print('No se puede realizar esa operación con esas matrices.')
    else:
        print('Resultado:')
        resultado.mostrar()
        nombre = input('Nombre para guardar el resultado (Intro = no guardar): ')
        if nombre != '':
            matrices[nombre] = resultado


# Una función por cada opción del menú. Todas reciben el diccionario con
# las matrices

# Crea una matriz pidiendo sus elementos por teclado
def opcion_leer(matrices):
    guardar_resultado(matrices, leer_matriz())


# Crea una matriz identidad del orden que diga el usuario
def opcion_identidad(matrices):
    n = pedir_minimo('Orden: ', 1)
    guardar_resultado(matrices, identidad(n))


# Crea una matriz aleatoria con el tamaño y los valores que diga el usuario
def opcion_aleatoria(matrices):
    filas = pedir_minimo('Filas: ', 1)
    columnas = pedir_minimo('Columnas: ', 1)
    minimo = int(input('Valor mínimo: '))
    maximo = pedir_minimo('Valor máximo: ', minimo)
    guardar_resultado(matrices, aleatoria(filas, columnas, minimo, maximo))


# Crea una matriz diagonal a partir de un vector escrito en una línea
def opcion_diagonal(matrices):
    texto = input('Elementos del vector separados por espacios: ')
    vector = []
    for trozo in texto.split():
        vector.append(float(trozo))
    if len(vector) == 0:
        print('El vector no puede estar vacío')
    else:
        guardar_resultado(matrices, diagonal(vector))


# Muestra todas las matrices guardadas con su nombre y su tamaño
def opcion_mostrar(matrices):
    for nombre in matrices:
        m = matrices[nombre]
        print('Matriz ' + nombre + ' (' + str(m.filas) + 'x' + str(m.columnas) + '):')
        m.mostrar()


# Cambia el tamaño de una matriz
def opcion_redimensionar(matrices):
    m = elegir_matriz(matrices)
    filas = pedir_minimo('Nuevas filas: ', 1)
    columnas = pedir_minimo('Nuevas columnas: ', 1)
    guardar_resultado(matrices, m.redimensionar(filas, columnas))


# Cambia las dimensiones de una matriz manteniendo sus elementos
def opcion_remodelar(matrices):
    m = elegir_matriz(matrices)
    print('Tiene', m.filas * m.columnas, 'elementos')
    filas = pedir_minimo('Nuevas filas: ', 1)
    columnas = pedir_minimo('Nuevas columnas: ', 1)
    guardar_resultado(matrices, m.remodelar(filas, columnas))


# Dice si una matriz es mágica
def opcion_magica(matrices):
    m = elegir_matriz(matrices)
    if m.es_magica():
        print('La matriz ES mágica')
    else:
        print('La matriz NO es mágica')


# Calcula la traspuesta de una matriz
def opcion_traspuesta(matrices):
    m = elegir_matriz(matrices)
    guardar_resultado(matrices, m.traspuesta())


# Hace una de las tres operaciones elementales sobre filas o columnas
def opcion_elemental(matrices):
    m = elegir_matriz(matrices)
    print('1) Intercambiar dos filas/columnas')
    print('2) Multiplicar una fila/columna por un número distinto de 0')
    print('3) Sumar a una fila/columna otra multiplicada por un número')
    tipo = pedir_entero('Tipo de operación: ', 1, 3)
    sobre = input('¿Filas (f) o columnas (c)? ')
    if sobre == 'c':
        maximo = m.columnas
    else:
        maximo = m.filas
    rango = ' (1-' + str(maximo) + '): '
    # El usuario cuenta desde 1 y las listas desde 0, por eso se resta 1
    i = pedir_entero('Índice' + rango, 1, maximo) - 1
    if tipo == 1:
        j = pedir_entero('Otro índice' + rango, 1, maximo) - 1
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
        j = pedir_entero('Índice de la que se suma' + rango, 1, maximo) - 1
        k = float(input('Número por el que se multiplica: '))
        if sobre == 'c':
            resultado = m.sumar_columna(i, j, k)
        else:
            resultado = m.sumar_fila(i, j, k)
    guardar_resultado(matrices, resultado)


# Voltea una matriz en horizontal o en vertical
def opcion_voltear(matrices):
    m = elegir_matriz(matrices)
    sentido = input('¿Horizontal (h) o vertical (v)? ')
    if sentido == 'v':
        guardar_resultado(matrices, m.voltear_vertical())
    else:
        guardar_resultado(matrices, m.voltear_horizontal())


# Gira una matriz 90º a la derecha de 1 a 3 veces
def opcion_rotar(matrices):
    m = elegir_matriz(matrices)
    giros = pedir_entero('Giros de 90º a la derecha (1-3): ', 1, 3)
    for g in range(giros):
        m = m.rotar()
    guardar_resultado(matrices, m)


# Desplaza de forma circular las filas o las columnas de una matriz
def opcion_desplazar(matrices):
    m = elegir_matriz(matrices)
    sobre = input('¿Filas (f) o columnas (c)? ')
    n = int(input('Posiciones (positivo = abajo/derecha, negativo = arriba/izquierda): '))
    if sobre == 'c':
        guardar_resultado(matrices, m.desplazar_columnas(n))
    else:
        guardar_resultado(matrices, m.desplazar_filas(n))


# Suma dos matrices
def opcion_suma(matrices):
    a = elegir_matriz(matrices, 'Primera matriz: ')
    b = elegir_matriz(matrices, 'Segunda matriz: ')
    guardar_resultado(matrices, a + b)


# Resta dos matrices
def opcion_resta(matrices):
    a = elegir_matriz(matrices, 'Primera matriz: ')
    b = elegir_matriz(matrices, 'Segunda matriz: ')
    guardar_resultado(matrices, a - b)


# Multiplica dos matrices
def opcion_producto(matrices):
    a = elegir_matriz(matrices, 'Primera matriz: ')
    b = elegir_matriz(matrices, 'Segunda matriz: ')
    guardar_resultado(matrices, a * b)


# Borra una matriz de la colección
def opcion_borrar(matrices):
    nombre = input('Nombre de la matriz a borrar: ')
    if nombre in matrices:
        del matrices[nombre]
        print('Matriz borrada')
    else:
        print('No existe ninguna matriz con ese nombre')


# Guarda todas las matrices en un archivo con pickle. Se guarda el
# diccionario entero de una vez para acceder al disco lo mínimo
def guardar_archivo(matrices):
    nombre = input('Nombre del archivo: ')
    fichero = open(nombre, 'wb')
    dump(matrices, fichero)
    fichero.close()
    print('Se han guardado', len(matrices), 'matrices en', nombre)


# Carga las matrices guardadas en un archivo y devuelve el diccionario.
# Si el archivo no existe, devuelve un diccionario vacío
def cargar_archivo(nombre):
    if path.exists(nombre):
        fichero = open(nombre, 'rb')
        matrices = load(fichero)
        fichero.close()
        print('Se han cargado', len(matrices), 'matrices de', nombre)
    else:
        print('El archivo', nombre, 'no existe. Se empieza sin matrices.')
        matrices = {}
    return matrices


# Muestra el menú y devuelve la opción elegida
def menu():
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


# Programa principal

# Las matrices se guardan en un diccionario: nombre -> Matriz.
# Si se pasa un archivo por línea de comandos (argv[1]), se carga
if len(argv) > 1:
    matrices = cargar_archivo(argv[1])
else:
    matrices = {}

opcion = menu()
while opcion != 0:
    # Las opciones 6 a 16 necesitan que exista alguna matriz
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
