salario = float(input('Informe o seu salário para descobrir o aumento \n'))
if salario >= 3250:
    aumento = salario * 10 / 100
    salarioNovo = salario + aumento
    print('Com o aumento de R${:.2f}, seu novo salário será R${:.2f}'.format(aumento, salarioNovo))
else:
    aumento = salario * 15 / 100
    salarioNovo = salario + aumento
    print('Com o aumento de R${:.2f}, seu novo salário será R${:.2f}'.format(aumento, salarioNovo))