def calcula_area_circulo():
    raio = float(input("Digite o raio: "))
    return 3.14 * raio * raio

def calcula_area_triangulo():
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))
    return base * altura / 2

def calcula_area_retangulo():
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))
    return base * altura

print("1 - Círculo")
print("2 - Triângulo")
print("3 - Retângulo")

opcao = int(input("Escolha uma opcao: "))

if opcao == 1:
    print(calcula_area_circulo())
elif opcao == 2:
    print(calcula_area_triangulo())
elif opcao == 3:
    print(calcula_area_retangulo())
else:
    print("Opção inválida")