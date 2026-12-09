from sum import *
import pytest

def test_sumatorio3():
    # Primer paso: Arrange
    entrada = 3
    salida = 6
    
    # Segundo paso: Act
    resultado = sumatorio(entrada)

    # Tercer paso: Assert
    assert resultado == salida

def test_sumatorio0():
    # Primer paso: Arrange
    entrada = 0 
    salida = 0
    
    # Segundo paso: Act
    resultado = sumatorio(entrada)

    # Tercer paso: Assert
    assert resultado == salida

def test_sumMenos1():
    with pytest.raises(ValueError, match = "El número debe ser 0 o superior"):
        sumatorio(-1)