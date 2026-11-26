def calcula_bonus(v, s):
    bonus = v * 0.1
    salario_bonificado = s + bonus
    return(bonus, salario_bonificado)


META = 12000    # inicia o código

venda = float(input('Informe o valor de vendas do vendedor (R$): '))
salario = float(input('Informe o valor do salário do vendedor (R$): '))
print()

if venda >= META:
    bonus, salario_bonificado = calcula_bonus(venda, salario)    # Invoca a função para bônus de 10%
    print(f'O vendedor atingiu a meta de R$ {META:.2f}')
    print(f'O vendedor tem direito a um bônus de R$ {bonus:.2f}')
    print(f'Salário bonificado (R$): {salario_bonificado:.2f}')
else:
    print(f'O vendedor não atingiu a meta de R$ {META:.2f}')
    print(f'Salário (R$): {salario:.2f}')