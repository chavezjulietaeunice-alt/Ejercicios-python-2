nombres = []

while True:
    nombre = input("Ingrese un nombre (fin para terminar): ")
    
    if nombre.lower() == "fin":
        break
    
    nombres.append(nombre)

# Ordenar lista
nombres.sort()

print("Lista ordenada:", nombres)

# Contar nombres con A o E
contador = 0
for n in nombres:
    if n.lower().startswith("a") or n.lower().startswith("e"):
        contador += 1

print("Cantidad de nombres que empiezan con A o E:", contador)

# Buscar nombre
buscar = input("Ingrese un nombre a buscar: ")

if buscar in nombres:
    print("El nombre está en la lista")
else:
    print("El nombre NO está en la lista")