import random   # números aleatórios
import subprocess   # processos
from auxiliar.funcoes import dobro, triplo, quadrado

subprocess.run('cls', shell=True)

num = random.randint(1,10)
print(f'Número gerado aleatoriamente: {num}')

print('''
Operações matemáticas disponíveis:
2 - Dobro
3 - Triplo
4 - Quadrado
''''')

opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(num)
    case 3:
        resultado = triplo(num)
    case 4:
        resultado = quadrado(num)
    case _:
        resultado = 'Opção inválida'

if resultado == 'Opção inválida':
    print(f'\nOpção inválida')
else:
    print(f'\nResultado: {resultado}')