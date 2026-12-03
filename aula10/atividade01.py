def calcula_multa(quantidade):
    peso_excedente = quantidade - LIMITE_DIARIO
    multa = peso_excedente * MULTA
    return(peso_excedente, multa)

LIMITE_DIARIO = 100
MULTA = 4

while True:
    print()
    quantidade = float(input('Informe o peso total pescado no dia (Kg): '))
    print()

    if quantidade > LIMITE_DIARIO:
        peso_excedente, multa = calcula_multa(quantidade)
        print(f'O pescador ultrapassou o limite diário de {LIMITE_DIARIO:.2f} kg')
        print(f'Peso excedente (Kg): {peso_excedente:.2f}')
        print(f'Valor da multa (R$): {multa:.2f}')
    else:
        print(f'O pescador não ultrapassou o limite diário de {LIMITE_DIARIO:.2f} kg')
    
    continua = input("\nDeseja continuar [S/N] ? ").upper()[0]
    if continua == "N":
        print(f'\nPrograma encerrado.')
        break