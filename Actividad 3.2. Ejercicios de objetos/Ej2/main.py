from Punto import Punto
from Segmento import Segmento

# Puntos (3,4) y (3,-3)
puntoA = Punto(3,4)
puntoB = Punto(3,-3)

# Mostrar Valores
print(f"\n{puntoA}")
print(puntoB)

# Segmento
segmentoAB = Segmento(puntoA,puntoB)

# Mostrar Valores
print(f"\n{segmentoAB}")

# Longitud del segmento
longitud = segmentoAB.longitud()

# Mostrar Valores
print(f"\nLongitud del segmento: {longitud}")