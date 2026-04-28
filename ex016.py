print('-' * 20 + 'Conversão de Celsius para Fahrenheit' + '-' * 20 )
c = float(input('Informe a temperatura em C para descobrirmos a conversão para F '))
f = (c * 9 / 5) + 32
print('{}Cº convertido para F, se torna {}Fº'.format(c, f))