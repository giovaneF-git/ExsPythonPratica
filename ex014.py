funcionario = input('Informe o nome do funcionário que receberá o aumento ')
salario = float(input('Informe o salário do funcionário '))
aumento = salario + (salario / 100 * 15)
print('O funcionário {} receberá um aumento no salário, de R${} por R${}'.format(funcionario, salario, aumento))