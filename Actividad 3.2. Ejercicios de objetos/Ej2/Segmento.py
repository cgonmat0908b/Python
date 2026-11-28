from Punto import Punto
import math

class Segmento:
    def __init__(self, puntoA : Punto | None = None, puntoB : Punto | None = None):
        if puntoA is None:
            puntoA = Punto()
        if puntoB is None:
            puntoB = Punto()
        
        self.puntoA = puntoA
        self.puntoB = puntoB

    def __str__(self):
        return f"[PuntoA: {self.puntoA}, PuntoB: {self.puntoB}]"

    def longitud(self) -> float:
        return math.sqrt(math.pow((self.puntoB.x - self.puntoA.x),2) + math.pow((self.puntoB.y - self.puntoA.y),2))

    def __eq__(self, segmentoComparar):
        return self.puntoA == segmentoComparar.puntoA and self.puntoB == segmentoComparar.puntoB