nomes = []
for i in range(5):
    nome = input("Digite um nome: ")
    nomes.append(nome)

try:
    indice = int(input("Digite o índice que deseja acessar: "))
    print("O nome no índice é:", nomes[indice])

except IndexError:
    print("Erro: índice não existe na lista.")

except ValueError:
    print("Erro: você deve digitar um número inteiro.")