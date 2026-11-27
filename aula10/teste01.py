# Atividade 02 da Aula 08

numeros = []

while True:

    try:
        numero_str = input('\nInforme um número inteiro ou "N" para sair: ')
        numero_int = int(numero_str)
        numeros.append(numero_int)
    except ValueError:
        if numero_str.upper()[0] == 'N':
            print(f'\nPrograma encerrado.')
            break
        else:
            print(f'\nValor inválido.')

quantidade = len(numeros)
soma = sum(numeros)
lista_ordenada = sorted(numeros)

print(f'\nNúmeros computados: {numeros}')
print(f'\nQuantidade de números: {quantidade}')
print(f'\nSomatório dos números: {soma}')
print(f'\nNúmeros ordenados: {lista_ordenada}')