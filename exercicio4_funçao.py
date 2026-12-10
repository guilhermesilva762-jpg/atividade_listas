def numeros_pares(lista):
    pares = []

    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)

    return pares

numeros = []

for i in range(6):
    valor = int(input("Digite um numero: "))
    numeros.append(valor)

resultado = numeros_pares(numeros)

print("Numeros digitados:", numeros)
print("Numeros pares:", resultado)