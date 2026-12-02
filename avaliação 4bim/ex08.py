################################################################
# Descrição: Lê 15 elementos reais em A e gera B dividindo por #
#            2 índices pares e multiplicando por 1.5 os ímpares#
# Parâmetros de entrada: 15 valores reais para a matriz A      #
# Valores de saída:      Elementos da matriz B                 #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

matriz_A = []
matriz_B = []

for i in range(15):
    num = float(input(f"Digite o {i + 1}º valor real para A (índice {i}): "))
    matriz_A.append(num)

for i in range(15):
    if i % 2 == 0:
        matriz_B.append(matriz_A[i] / 2)
    else:
        matriz_B.append(matriz_A[i] * 1.5)

print("\nElementos da Matriz B:")
for i in range(15):
    print(f"B[{i}] = {matriz_B[i]:.2f}")
