from ex import *
import pytest

@pytest.mark.parametrize("compania,numAcciones,cambio,resultado_esperado",[
    ("NVDA",10,"euro",1562.0),
    ("NVDA",1, "dolar",171.82),
    ("NVDA",1, "libra",129.65),
    ("SONY",1, "euro",24.16),
    ("SONY",1, "dolar",26.58),
    ("SONY",1, "libra",20.05),
    ("BMW",1, "euro",58.12),
    ("BMW",1, "dolar",63.93),
    ("BMW",1, "libra",48.24)
])

def test_acciones(compania,numAcciones,cambio,resultado_esperado):
    resultado_obtenido = convertir_acciones(compania,numAcciones,cambio)
    assert resultado_obtenido == resultado_esperado

@pytest.mark.parametrize("compania,numAcciones,cambio, error,mensaje", [
    (1,5,"euro",TypeError,"La compania ha de ser un string"),
    ("NVDA","Paco","euro",TypeError,"El numero de acciones ha de ser un entero"),
    ("NVDA",5,10,TypeError,"El tipo de cambio ha de ser un string"),
    ("NVDA",-5,"euro",ValueError,"El numero de acciones no puede ser negativo"),
    ("A",5,"euro",ValueError,"Compania no valida"),
    ("NVDA",5,"A",ValueError,"Moneda no valida")
    
])

def test_error_compania(compania,numAcciones,cambio, error,mensaje):
    with pytest.raises(error,match=mensaje):
        convertir_acciones(compania,numAcciones,cambio)