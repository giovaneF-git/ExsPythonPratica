nome = input("Informe seu nome completo e descubra se possui o nome premiado ")
if ('Silva' in nome) == True:
    print('O nome sorteado é Silva, seu nome possui Silva!')
else:
    print('Você não possui o sobrenome sorteado :(')
#forma sem if
print('Seu nome tem Silva? {}'.format('silva' in nome.lower()))