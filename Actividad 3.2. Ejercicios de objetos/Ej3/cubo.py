from cuerpoGeometrico import CuerpoGeometrico
import math

class Cubo(CuerpoGeometrico):
    def __init__(self,lado : int = 1):
        self.lado = lado

    def __str__(self):
        return f"Lado = {self.lado}"

    def volumen(self) -> int:
        return int (math.pow(self.lado,3))

    def superficie(self) -> int:
        return int (6 * math.pow(self.lado,2))