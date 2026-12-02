################################################################
# Descrição: Lê vetores A e B (12 elementos cada) com validação#
#            de divisibilidade e cria vetor C juntando ambos   #
# Parâmetros de entrada: 12 inteiros divisíveis por 2 ou 3 (A) #
#                        e 12 não múltiplos de 5 (B)           #
# Valores de saída:      Elementos da matriz C (24 elementos)  #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

matriz_A = []
matriz_B = []

print("--- Preenchimento da Matriz A (divisíveis por 2 ou 3) ---")
while len(matriz_A) < 12:
    val = int(input(f"Digite o {len(matriz_A) + 1}º valor para A: "))
    if val % 2 == 0 or val % 3 == 0:
        matriz_A.append(val)
    else:
        print("Valor inválido! Deve ser divisível por 2 ou 3.")

print("\n--- Preenchimento da Matriz B (não múltiplos de 5) ---")
while len(matriz_B) < 12:
    val = int(input(f"Digite o {len(matriz_B) + 1}º valor para B: "))
    if val % 5 != 0:
        matriz_B.append(val)
    else:
        print("Valor inválido! Não pode ser múltiplo de 5.")

matriz_C = matriz_A + matriz_B

print("\nElementos da Matriz C:")
for i in range(len(matriz_C)):
    print(f"C[{i}] = {matriz_C[i]}")
