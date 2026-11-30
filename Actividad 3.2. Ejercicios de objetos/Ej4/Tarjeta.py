class Tarjeta:
    def __init__(self, titular : str, saldo : int = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad : float):
        if cantidad > self.saldo:
            raise ValueError("La cuenta no se puede quedar en negativo")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad : float):
        self.saldo += cantidad