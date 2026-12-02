from abc import ABC, abstractmethod


class Empleado(ABC):
    """Clase abstracta base."""

    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self) -> float:
        pass

    @abstractmethod
    def obtener_rol(self) -> str:
        pass

    def __str__(self) -> str:
        return (f"[{self.id_empleado}] {self.nombre} | "
                f"Rol: {self.obtener_rol()} | "
                f"Salario: {self.calcular_salario()}")

    def __gt__(self, otro: "Empleado") -> bool:
        return self.calcular_salario() > otro.calcular_salario()


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_empleado: int, nombre: str,salario_base: float = 0, bono_fijo: float = 100):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo

    def calcular_salario(self) -> float:
        return float(self.salario_base + self.bono_fijo)

    def obtener_rol(self) -> str:
        return "Tiempo Completo"


class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_empleado: int, nombre: str, horas: int, salario_hora: float):
        # No se incluye el salario base en el constructor
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self) -> float:
        return float(self.horas * self.salario_hora)

    def obtener_rol(self) -> str:
        return "Tiempo Parcial"


class Gerente(Empleado):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0, empleados_a_cargo: int = 0, comision_por_empleado: float = 0):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self) -> float:
        return float(self.salario_base
                     + self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self) -> str:
        return "Gerente"

pikachu = EmpleadoTiempoCompleto(1, "Pikachu", 1000, 200)
charizard = EmpleadoTiempoParcial(2, "Charizard", 40, 7.5)
bulbasaur = Gerente(3, "Bulbasaur", 1500, 10, 50)

for empleado in (pikachu, charizard, bulbasaur):
    print(empleado)
