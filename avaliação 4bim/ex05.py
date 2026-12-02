################################################################
# Descrição: Calcula o quociente inteiro da divisão entre dois #
#            números usando laço de repetição (sem operador //)#
# Parâmetros de entrada: Dividendo e divisor (inteiros)        #
# Valores de saída:      Quociente inteiro da divisão          #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

dividendo = int(input("Digite o dividendo (positivo): "))
divisor = int(input("Digite o divisor (maior que zero): "))

if divisor <= 0 or dividendo < 0:
    print("Por favor, informe valores válidos (dividendo >= 0 e divisor > 0).")
else:
    quociente = 0
    acumulador = dividendo

    while acumulador >= divisor:
        acumulador -= divisor
        quociente += 1

    print(f"O resultado inteiro da divisão de {dividendo} por {divisor} é: {quociente}")
