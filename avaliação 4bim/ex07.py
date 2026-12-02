################################################################
# Descrição: Lê um vetor A com 20 inteiros e constrói vetor B  #
#            onde cada elemento é o somatório de 1 até A[i]    #
# Parâmetros de entrada: 20 números inteiros para a matriz A   #
# Valores de saída:      Elementos da matriz B                 #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

matriz_A = []
matriz_B = []

for i in range(20):
    num = int(input(f"Digite o {i + 1}º valor inteiro para A: "))
    matriz_A.append(num)

for valor in matriz_A:
    soma = 0
    for k in range(1, valor + 1):
        soma += k
    matriz_B.append(soma)

print("\nElementos da Matriz B:")
for i in range(20):
    print(f"B[{i}] = {matriz_B[i]}")
