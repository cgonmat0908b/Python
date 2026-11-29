from cilindro import Cilindro
from cubo import Cubo
from cuerpoGeometrico import CuerpoGeometrico

# Iniciar 1 cilindro
cilindro1 = Cilindro(2,4)
# Mostrar valores
print(f"\nCilindro: {cilindro1}")

# Iniciar un cubo
cubo3 = Cubo(3)
# Mostrar valores
print(f"\nCubo: {cubo3}")

# Mostrar superficie y volumen
print(f"\nSuperficie cubo: {cubo3.superficie()},\nVolumen cubo: {cubo3.volumen()}")

# Mostrar superficie y volumen
print(f"\nSuperficie cilindro: {cilindro1.superficie()},\nVolumen cilindro: {cilindro1.volumen()}")