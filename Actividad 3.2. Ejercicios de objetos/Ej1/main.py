from Jarra import Jarra

# 2 Jarras vacias con 500 y 1000 de capacidad
jarra500 = Jarra(500)
jarra1000 = Jarra(1000)

# Mostrar los valores
print("Jarras con 500 y 1000 de capacidad: ")
print(jarra500)
print(jarra1000)

# Llenar las 2 jarras
jarra500.llenar()
jarra1000.llenar()

# Mostrar los valores
print("\nTras llenar ambas")
print(jarra500)
print(jarra1000)

# Servir 200 de la primera a la segunda
jarra500.servir(200)

# Mostrar los valores
print("\nValores primera jarra tras servir 200")
print(jarra500)

# Llenar segunda jarra desde la primera
jarra1000.llenar_desde(jarra500)

# Mostrar los valores
print("\nValores primera y segunda jarra tras llenar desde la primera")
print(jarra500)
print(jarra1000)
