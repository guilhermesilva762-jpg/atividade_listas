def maior_numero(*args):
    maior = args[0]

    for numero in args:
        if numero > maior:
            maior = numero

    return maior

n1 = int(input("Digite um numero: "))
n2 = int(input("Digite outro numero: "))
n3 = int(input("Digite mais um numero: "))
n4 = int(input("Digite outro numero: "))

resultado = maior_numero(n1, n2, n3, n4)

print("O maior numero digitado foi:", resultado)