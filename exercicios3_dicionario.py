pessoas = {}
menores = {}

while True:
    cpf = input("Digite o CPF (ou 0 para sair): ")

    if cpf == "0":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    pessoas[cpf] = [nome, idade]

for cpf, dados in list(pessoas.items()):
    if dados[1] < 18:
        menores[cpf] = pessoas.pop(cpf)

print("\nMaiores de idade:")
print(pessoas)

print("\nMenores de idade:")
print(menores)