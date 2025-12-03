"""
Seccion logica
"""


def palindromo(palabra):
    """
    EJERCICIO A: Validar si una cadena es palíndromo
    👉 "Escribe una función que determine si una palabra es palíndroma."
    """
    texto = palabra.replace(" ", " ").lower()
    texto_inverso = texto[::-1]
    return texto == texto_inverso


def ejercicio_b(lista):
    """
    Contar elementos repetidos en una lista
    Ej.: [1,2,2,3,4,4,4] → retornar: {1:1,2:2,3:1,4:3}
    """
    diccionario = {}
    for num in lista:
        if num in diccionario:
            diccionario[num] += 1
        else:
            diccionario[num] = 1
    return diccionario


def ejercicio_c(lista):
    """
    EJERCICIO C: Encontrar el número mayor y menor de una lista sin usar funciones.
    """
    numero_mayor = lista[0]
    numero_menor = lista[0]
    for num in lista:
        if numero_mayor < num:
            numero_mayor = num
        if numero_menor > num:
            numero_menor = num

    return {"Mayor": numero_mayor, "menor": numero_menor}


def ejercicio_d():
    """
    EJERCICIO D: FizzBuzz
    De 1 a 100:
        - Si es múltiplo de 3 → "Fizz"
        - Si es múltiplo de 5 → "Buzz"
        - Si es múltiplo de ambos → "FizzBuzz"
    """
    for num in range(1, 101):
        if num % 3 == 0 and num % 5 == 0:
            print("FizzBuzz")
        elif num % 3 == 0:
            print("Fizz")
        elif num % 5 == 0:
            print("Buzz")
        else:
            print(num)


def ejercicio_e(numero):
    """
    EJERCICIO E: Dado un número, generar todas las potencias de 2 hasta ese número
    """
    iterador = 0
    while True:
        valor_actual = 2 ** iterador
        if valor_actual > numero:
            break
        print(valor_actual)
        iterador += 1


def ejercicio_f(palabra):
    """
    EJERCICIO F: Invertir un string o lista manualmente. Sin usar reverse().
    """
    # opcion 1
    texto = palabra[::-1]
    print("Opcion 1:", texto)
    # opcion 2
    invertido = ""
    for letra in palabra:
        invertido = letra + invertido

    print("Opcion 2: ", invertido)


def ejercicio_g():
    """
    Imprimir números pares del 1 al 50
    Escribe un programa que imprima todos los números pares del 1 al 50.
    """
    for item in range(1, 51):
        if item % 2 == 0:
            print(item)


def ejercicio_h(palabra):
    """
    Contar vocales en una cadena
    Dada una cadena, contar cuántas vocales tiene.
    """
    cont = 0
    vocales = "aeiou"
    palabra = palabra.lower()
    for letra in palabra:
        if letra in vocales:
            cont += 1

    print("Hay ", cont, " vocacles")


def ejercicio_i(lista):
    """
    3. Máximo en una lista
    Dada una lista de números, 
    retorna el número mayor sin usar funciones como max().
    """
    num_mayor = lista[0]
    for num in lista:
        if num_mayor < num:
            num_mayor = num

    return num_mayor


def ejercicio_j(lista):
    """
    4. Suma de números impares en una lista
    Recibe una lista y retorna la suma de todos los impares.
    """
    suma = 0
    for item in lista:
        if item % 2 != 0:
            suma += item
    return suma


def ejercicio_k(numero):
    """
    Reciba un número del usuario Si es mayor a 0, genere una lista desde 1 hasta ese número 
    Devuelva cuántos números son pares y cuántos son impares 
    Devuelva la suma total
    """
    cont_pares = 0
    suma = 0
    cont_impares = 0
    lista = list(range(1, numero+1))
    for item in lista:
        suma += item
        if item % 2 == 0:
            cont_pares += 1
        else:
            cont_impares += 1

    return {
        "Numeros pares": cont_pares,
        "Numero impares:": cont_impares,
        "Suma total: ": suma}


def ejercicio_z(lista):
    """
    Ejercicio 1: Manipulación de Arrays (Fácil)
    Dado un array de números, escribe una función que:

    Elimine los duplicados
    Ordene los números de menor a mayor
    Retorne solo los números pares
    """
    resultado = []
    sin_duplicados = list(set(lista))
    sin_duplicados.sort()
    for item in sin_duplicados:
        if item % 2 == 0:
            resultado.append(item)

    return resultado


print(ejercicio_z([1, 2, 2, 3, 3, 4, 4, 5, 6,]))
