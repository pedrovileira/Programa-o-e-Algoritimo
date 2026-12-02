################################################################
# Descrição: Lê valores numéricos positivos sucessivamente e   #
#            calcula o somatório, a média e o total lido       #
# Parâmetros de entrada: Valores numéricos reais (para ao ler  #
#                        um valor negativo)                    #
# Valores de saída:      Somatório, média e quantidade de      #
#                        valores positivos lidos               #
# Autor:                 Pedro Henrique Silva De Oliveira      #
################################################################

somatorio = 0.0
contador = 0

while True:
    valor = float(input("Digite um valor numérico (negativo para sair): "))
    if valor < 0:
        break
    somatorio += valor
    contador += 1

if contador > 0:
    media = somatorio / contador
    print(f"\nTotal de valores lidos: {contador}")
    print(f"Somatório: {somatorio}")
    print(f"Média: {media:.2f}")
else:
    print("\nNenhum valor positivo foi informado.")
