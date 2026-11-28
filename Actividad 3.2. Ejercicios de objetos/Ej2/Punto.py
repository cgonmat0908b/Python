class Punto:
    def __init__(self, x : int = 0, y : int = 0):
        if x > 100 or x < -100:
            raise ValueError("Los valores de x no puede ser mayores que 100 o menores que -100")
        if y > 100 or y < -100:
            raise ValueError("Los valores de y no puede ser mayores que 100 o menores que -100")

        self.x = x
        self.y = y

    def __str__(self):
        return f"CoordenadaX: {self.x}, CoordenadaY: {self.y}"

    def __eq__(self, puntoComparar):
        return self.x == puntoComparar.x and self.y == puntoComparar.y