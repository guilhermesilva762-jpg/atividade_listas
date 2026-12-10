agenda = {}

while True:
    cpf = input("Digite o CPF (ou 0 para sair): ")

    if cpf == "0":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    telefone = input("Digite o telefone: ")

    agenda[cpf] = [nome, idade, telefone]

print("\nAGENDA:")
for cpf, dados in agenda.items():
    print(f"{cpf}: {dados[0]}-{dados[1]}-{dados[2]}")
