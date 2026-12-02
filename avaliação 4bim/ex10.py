################################################################
# Descrição: Lê 10 inteiros em uma matriz A e exibe o total e  #
#            o percentual de números ímpares                   #
# Parâmetros de entrada: 10 valores numéricos inteiros         #
# Valores de saída:      Quantidade e percentual de ímpares    #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

matriz_A = []
total_impares = 0

for i in range(10):
    num = int(input(f"Digite o {i + 1}º número inteiro: "))
    matriz_A.append(num)
    if num % 2 != 0:
        total_impares += 1

percentual_impares = (total_impares / len(matriz_A)) * 100

print(f"\nTotal de elementos ímpares: {total_impares}")
print(f"Percentual de ímpares: {percentual_impares:.1f}%")
