texto = input("Ingrese un texto: ").lower()

contador = 0

for letra in texto:
    if letra == "a":
        contador += 1

print("Cantidad de 'a':", contador)