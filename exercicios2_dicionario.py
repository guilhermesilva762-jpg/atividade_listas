principal = {}
backup = {}

while True:
    chave = input("Digite a chave (ou 0 para sair): ")

    if chave == "0":
        break

    valor = input("Digite o valor: ")

    principal[chave] = valor
    backup[chave] = valor

    if len(principal) == 5:
        print("\nDados do dicionário principal:")
        print(principal)

        principal.clear()

print("\nDicionário de backup:")
print(backup)

