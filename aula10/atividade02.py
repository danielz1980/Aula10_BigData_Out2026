def soma(x, y):
    r = x + y
    return r

def subtracao(x, y):
    r = x - y
    return r

def multiplicacao(x, y):
    r = x * y
    return r

def divisao(x, y):
    r = x / y
    return r

while True:
    print()
    num1 = float(input('Informe o primeiro número: '))
    num2 = float(input('Informe o segundo número: '))
    print()

    print('''''
    Operações matemáticas disponíveis:
    1 - Soma
    2 - Subtração
    3 - Multiplicação
    4 - Divisão
    ''''')

    opcao = int(input('Informe a opção: '))

    match opcao:
        case 1:
            resultado = soma(num1, num2)
        case 2:
            resultado = subtracao(num1, num2)
        case 3:
            resultado = multiplicacao(num1, num2)
        case 4:
            if num2 != 0:
                resultado = divisao(num1, num2)
            else:
                resultado = 'Div0'
        case _:
            resultado = 'OpInv'

    if resultado == 'OpInv':
        print(f'\nOpção inválida')
    elif resultado == 'Div0':
        print(f'\nPara operação de divisão, o segundo número informado não pode ser igual a zero.')
    else:
        print(f'\nResultado: {resultado}')

    continua = input("\nDeseja continuar [S/N] ? ").upper()[0]
    if continua == "N":
        print(f'\nPrograma encerrado.')
        break