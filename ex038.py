a = int(input('Informe a primeira reta \n'))
b = int(input('Informe a segunda reta \n'))
c = int(input('Informe a terceira reta \n'))
if a < b + c and b < a + c and c < a + b:
    print('Como uma das retas é maior que a soma das outras duras retas, é considerado um triângulo ')
else:
    print('Não cumpre os requisistos para ser um triângulo ')
#segunda forma
if a < b + c and b < a + c and c < a + b:
    print('Forma um triângulo')
else:
    print('Não forma um triângulo')