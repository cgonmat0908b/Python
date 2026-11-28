# Constructor: 
# Capacidad 0 o menos Excepción
# Contenido menor que 0 Excepción
# Contenido superior a capacidad modificar para igualar

class Jarra:
    # Constructor
    def __init__(self,capacidad : int, contenido : int = 0):
        if capacidad <= 0:
            raise ValueError("La capacidad no puede ser 0 o menor")
        if contenido < 0:
            raise ValueError("El contenido no puede ser menor que 0")

        self.capacidad = capacidad
        self.contenido = contenido

        if contenido > capacidad:
            self.contenido = capacidad

    # Metodo llenar
    def llenar(self):
        self.contenido = self.capacidad

    # Metodo vaciar
    def vaciar(self):
        self.contenido = 0

    # Método servir
    def servir(self, cantidadServir):
        if self.contenido < cantidadServir:
            raise ValueError("La cantidad a servir no puede ser mayor de lo que contiene la jarra.")

        self.contenido -= cantidadServir

    # Método llenar_desde
    def llenar_desde(self,Jarra):
        cantidadFaltante = self.capacidad - self.contenido

        if cantidadFaltante > Jarra.contenido:
            self.contenido += Jarra.contenido
            Jarra.contenido = 0
        else:
            self.contenido = self.capacidad
            Jarra.contenido -= cantidadFaltante

    # toString
    def __str__(self):
        return f"Capacidad: {self.capacidad}, Contenido actual: {self.contenido}"
