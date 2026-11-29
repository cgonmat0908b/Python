from cuerpoGeometrico import CuerpoGeometrico
import math

class Cilindro(CuerpoGeometrico):
    def __init__(self,radio : int = 1, altura: int = 1):
        self.radio = radio
        self.altura = altura

    def __str__(self):
        return f"Radio = {self.radio}, Altura = {self.altura}"

    def volumen(self) -> float:
        return float (math.pi * math.pow(self.radio,2) * self.altura)

    def superficie(self) -> float:
        return float ((2 * math.pi * math.pow(self.radio,2) + (2 * math.pi * self.radio * self.altura)))