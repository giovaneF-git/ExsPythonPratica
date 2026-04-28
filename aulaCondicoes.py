ano = int(input('-'* 20 + 'Informe quanto tempo tem seu carro ' + '-' * 20 +'\n'))
if (ano >= 5):
    print('Seu carro já tem bem velhinho, hora de trocar!')
else:
    print('Seu carro tem um bom tempo de uso')
print('*' * 20 + 'Fim' + '*' * 20)

#versão reduzida

print('Carro velho' if ano >= 5 else 'Carro novo')