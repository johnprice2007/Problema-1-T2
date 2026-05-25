
import random

def definirArreglo(tamano):
   
    return [random.randint(10, 9999) for _ in range(tamano)]


def multiploTres(numero):
  
    return numero % 3 == 0


def encMaximo(arr, indice=0, maximo=None):
  
    if indice >= len(arr):
        return maximo
    
    valor = arr[indice]
    
    if multiploTres(valor):
        if maximo is None or valor > maximo:
            maximo = valor
    
    return encMaximo(arr, indice + 1, maximo)


def encMinimo(arr, indice=0, minimo=None):

    if indice >= len(arr):
        return minimo
    
    valor = arr[indice]
    
    if multiploTres(valor):
        if minimo is None or valor < minimo:
            minimo = valor
    
    return encMinimo(arr, indice + 1, minimo)


def calPromedio(arr):

    maximo = encMaximo(arr)
    minimo = encMinimo(arr)
    
    if maximo is None or minimo is None:
        return None
    
    return (maximo + minimo) / 2


tamano = int(input("Ingrese el tamaño del arreglo: "))

arreglo = definirArreglo(tamano)

print("\nArreglo generado:", arreglo)

resultado = calPromedio(arreglo)

print("\nResultado: ", resultado)
