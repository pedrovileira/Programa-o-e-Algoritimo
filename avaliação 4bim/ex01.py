################################################################
# Descrição: Calcula e exibe as potências de base 3 variando o #
#            expoente de 0 até 15 sem usar operador de potência#
# Parâmetros de entrada: Não há                                #
# Valores de saída:      Resultados das potências de 3^0 a 3^15#
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

base = 3
potencia = 1

for expoente in range(16):
    if expoente == 0:
        potencia = 1
    else:
        potencia = potencia * base
    print(f"3 elevado a {expoente} = {potencia}")
