# Función con tipos de datos
def sumatorio(num : int) -> int:
    if num < 0:
        raise ValueError("El número debe ser 0 o superior")
    
    sumatorio = 0
    for i in range(1,num + 1):
        sumatorio += i
    return sumatorio


"""
1. Realizar tests para casos normales o "happy cases" = Función usada con normalidad
2. Casos límite = Cuando la función funciona correctamente, pero está al borde del error
3. Casos de error = Cuando la función lanza una excepcion
"""