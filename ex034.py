kmViagem = int(input('Informe a distância da viagem em km \n'))
if kmViagem <= 200:
    valorTotal = kmViagem * 0.50
    print('Com a viagem de {}km, o valor total da viagem será R${}'.format(kmViagem, valorTotal))
else:
    valorTotal = kmViagem * 0.45
    print('Com a viagem de {}km, o valor total da viagem será R${}'.format(kmViagem, valorTotal))