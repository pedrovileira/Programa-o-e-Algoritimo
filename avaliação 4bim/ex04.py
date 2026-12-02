################################################################
# Descrição: Calcula a área individual de cada cômodo de uma   #
#            residência e acumula a área total                 #
# Parâmetros de entrada: Nome, largura, comprimento do cômodo  #
#                        e confirmação para continuar          #
# Valores de saída:      Área de cada cômodo e área total      #
#                        acumulada da residência               #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

area_total = 0.0

while True:
    nome = input("Digite o nome do cômodo: ")
    largura = float(input(f"Digite a largura de {nome} (m): "))
    comprimento = float(input(f"Digite o comprimento de {nome} (m): "))

    area_comodo = largura * comprimento
    area_total += area_comodo

    print(f"Área do(a) {nome}: {area_comodo:.2f} m²\n")

    continuar = input("Deseja continuar calculando novos cômodos? (SIM/NÃO): ").strip().upper()
    if continuar == "NÃO" or continuar == "NAO":
        break

print(f"\nÁrea total acumulada da residência: {area_total:.2f} m²")
