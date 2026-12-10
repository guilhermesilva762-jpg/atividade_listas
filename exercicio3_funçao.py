def soma_imposto(taxa, custo):
    imposto = custo * taxa / 100
    valor_final = custo + imposto

    return valor_final

produto = input("Digite o nome do produto: ")
custo = float(input("Digite o valor do produto: "))
taxa = float(input("Digite a porcentagem do imposto: "))

resultado = soma_imposto(taxa, custo)

print("Produto:", produto)
print("Valor original:", custo)
print("Imposto:", custo * taxa / 100)
print("Valor final com imposto:", resultado)