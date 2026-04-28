a = int(input('Informe o primeiro número \n'))
b = int(input('Informe o segundo número \n'))
c = int(input('Informe o terceiro número \n'))
if a > b and a > c:
    print('O primeiro número ({}) é o maior'.format(a))
elif b > c:
    print('O segundo número ({}) é o maior'.format(b))
else:
    print('O terceiro número ({}) é o maior'.format(c))