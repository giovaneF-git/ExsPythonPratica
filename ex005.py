n1 = float(input('Informe o primeiro número '))
n2 = float(input('Informe o segundo número '))
print('A soma dos números é {}'.format(n1+n2))

s = n1 + n2
sub = n1 - n2
m = n1 * n2
d = n1 / n2
sobra = n1 % n2
di = n1 // n2
e = n1 ** n2
print('O resultado da soma dos dois números é {} \n a subtração {} \n a multiplicação {} \n e por último, a divisão {:.2f}'.format(s, sub, m, d))
print(', já resultado da sobra é {} \n da divisão por inteiro {} \n e a exponencial {}.'.format(sobra, di, e))