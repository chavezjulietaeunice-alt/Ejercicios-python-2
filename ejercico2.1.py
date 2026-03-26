suma = 0

while True:
    num = int(input("Ingrese un número positivo (negativo para terminar): "))
    
    if num < 0:
        break
    
    suma += num

print("La suma total es:", suma)