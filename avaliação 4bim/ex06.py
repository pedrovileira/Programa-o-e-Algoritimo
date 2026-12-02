################################################################
# Descrição: Lê 20 temperaturas em graus Celsius para um vetor #
#            e exibe a menor, a maior e a média                #
# Parâmetros de entrada: 20 valores reais (temperaturas)       #
# Valores de saída:      Menor, maior e média das temperaturas #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

matriz_A = []

for i in range(20):
    temp = float(input(f"Digite a {i + 1}ª temperatura (°C): "))
    matriz_A.append(temp)

menor = min(matriz_A)
maior = max(matriz_A)
media = sum(matriz_A) / len(matriz_A)

print(f"\nMenor temperatura: {menor:.2f} °C")
print(f"Maior temperatura: {maior:.2f} °C")
print(f"Média das temperaturas: {media:.2f} °C")
