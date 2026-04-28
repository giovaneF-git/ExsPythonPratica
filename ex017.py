dias = float(input('-' * 20 + 'Informe quantos dias o carro passou alugado' + '-' * 20 + '\n'))
kmrodado = float(input('-' * 20 + 'Informe quantos quilômetros rodados' + '-' * 28 + '\n'))
valordia = 60
valorkm = 0.15
total = (dias * valordia) + (kmrodado + valorkm)
print('Com o valor do dia de alguel {} e o custo por km {}, você pagará {}'.format(valordia, valorkm, total))