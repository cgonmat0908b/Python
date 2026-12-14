def convertir_acciones(compania : str, numAcciones : int, cambio : str) -> float:

    companiasPosibles = [
        "NVDA","SONY","BMW"
    ]
    
    monedas = [
        "euro", "dolar", "libra"
    ]

    if not isinstance(numAcciones,int) or isinstance(numAcciones,bool):
        raise TypeError("El numero de acciones ha de ser un entero")
    if not isinstance(compania,str):
        raise TypeError("La compania ha de ser un string")
    if not isinstance(cambio,str):
        raise TypeError("El tipo de cambio ha de ser un string")

    compania = compania.upper()
    cambio = cambio.lower()

    if numAcciones < 0:
        raise ValueError("El numero de acciones no puede ser negativo")
    if compania not in companiasPosibles:
        raise ValueError("Compania no valida")
    if cambio not in monedas:
        raise ValueError("Moneda no valida")

    valorAcciones = 0 

    if compania == companiasPosibles[0]:
        valorAcciones = numAcciones * 156.2
    elif compania == companiasPosibles[1]:
        valorAcciones = numAcciones * 24.16
    elif compania == companiasPosibles[2]:
        valorAcciones = numAcciones * 58.12

    if cambio == monedas[1]:
        valorAcciones *= 1.1
    elif cambio == monedas[2]:
        valorAcciones *= 0.83
    elif cambio == monedas[0]:
        valorAcciones = valorAcciones

    return round(valorAcciones,2)