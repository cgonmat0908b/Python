from abc import ABC,abstractmethod
import math

class CuerpoGeometrico(ABC):

    @abstractmethod
    def superficie(self):
        pass

    @abstractmethod
    def volumen(self):
        pass