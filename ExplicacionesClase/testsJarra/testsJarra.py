from testsJarra import Jarra
import pytest


def test_capacidad_negativa():
    with pytest.raises(ValueError,match="La capacidad no puede ser 0 o menor"):
        Jarra(-5)