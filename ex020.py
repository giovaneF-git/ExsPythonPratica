import math
cateto1 = float(input('Informe o cateto oposto '))
cateto2 = float(input('Informe o cateto adjacente '))
calc = (cateto1 ** 2) + (cateto2 ** 2)
raiz = math.sqrt(calc)
print('A hipotesuna mede {:.2f}'.format(raiz))