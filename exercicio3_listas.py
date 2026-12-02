palavras = []

quantidade = int(input("Quantas palavras deseja digitar? "))

for i in range(quantidade):
    palavra = input("Digite uma palavra: ")
    palavras.append(palavra)

maior = max(palavras, key=len)

print("Palavra com mais caracteres:", maior)