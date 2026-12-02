################################################################
# Descrição: Calcula o somatório de grãos de trigo em um       #
#            tabuleiro de xadrez (64 quadros), dobrando a cada #
#            quadro                                            #
# Parâmetros de entrada: Não há                                #
# Valores de saída:      Total acumulado de grãos de trigo     #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

graos_no_quadro = 1
total_graos = 0

for quadro in range(1, 65):
    total_graos += graos_no_quadro
    graos_no_quadro *= 2

print(f"O total de grãos de trigo no tabuleiro é: {total_graos}")
