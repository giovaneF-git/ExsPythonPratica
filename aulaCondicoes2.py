nome = input('Qual seu nome? \n')
if nome == 'Giovane':
    print('Que nome lindo você tem!')
else:
    print('Seu nome é tão normal')
print('Bom dia, seja bem-vindo, {}'.format(nome))

#média de nota no modelo simplificado
n1 = float(input('Informe sua primeira nota, {} \n'.format(nome)))
n2 = float(input('Informe sua segunda nota \n'))
media = (n1 + n2) / 2
print(f'Parabéns, sua média ficou {media}' if media >= 7 else f'Sua média,{media} , ficou ruim, estude mais')