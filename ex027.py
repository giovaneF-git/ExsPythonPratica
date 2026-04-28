cidade = input('Informe o nome da cidade ').strip()
#via if
if cidade.find('Santo') == 0:
    print('A cidade começa pelo nome "Santo"')
else:
    print('A cidade não começa pelo nome "Santo"')
#via sem if
print(cidade[:5].upper() == 'SANTO')