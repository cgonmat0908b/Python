# Casos normales
# 1. Acciones de nvda en euros
# 2. Acciones de nvda en dólares
# 3. Acciones de nvda en libras

from ex import *
import pytest

def test_nvdaEuros(): 

    resultado = convertir_acciones("NVDA",1, "euro")

    assert resultado == 156.2

def test_nvdaDolares():

    resultado = convertir_acciones("NVDA",1, "dolar")
    
    assert resultado == 171.82

def test_nvdaLibras():

    resultado = convertir_acciones("NVDA",1, "libra")
        
    assert resultado == 129.65

def test_sonyEuros():

    resultado = convertir_acciones("SONY",1, "euro")
    
    assert resultado == 24.16

def test_sonyDolares():

    resultado = convertir_acciones("SONY",1, "dolar")
        
    assert resultado == 26.58

def test_sonyLibras():

    resultado = convertir_acciones("SONY",1, "libra")
        
    assert resultado == 20.05

def test_bmwEuros():

    resultado = convertir_acciones("BMW",1, "euro")
            
    assert resultado == 58.12

def test_bmwDolares():

    resultado = convertir_acciones("BMW",1, "dolar")
                
    assert resultado == 63.93


def test_bmwLibras():

    resultado = convertir_acciones("BMW",1, "libra")
                
    assert resultado == 48.24

def test_Tipo_numAcciones():
    with pytest.raises(TypeError):
        convertir_acciones("NVDA","Hola","libra")

def test_Tipo_compania():
    with pytest.raises(TypeError):
        convertir_acciones("NVDA","Hola","libra")

def test_Tipo_numAcciones():
    with pytest.raises(TypeError):
        convertir_acciones("NVDA","Hola","libra")
