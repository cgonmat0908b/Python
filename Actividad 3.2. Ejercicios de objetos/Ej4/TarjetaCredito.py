from Tarjeta import Tarjeta

class TarjetaCredito(Tarjeta):
    def __init__(self, limite_credito, titular, saldo = 0,deuda_acumulada : int = 0):
        super().__init__(titular, saldo)
        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def posponer_pago(self,cantidad : float):
        resultado = self.deuda_acumulada - cantidad

        if resultado > self.deuda_acumulada:
            raise ValueError("No se puede acumular más deuda, operación cancelada")

        self.deuda_acumulada = resultado

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("Saldo insuficiente")

        pagar = self.saldo - self.deuda_acumulada
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0