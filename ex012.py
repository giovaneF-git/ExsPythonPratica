altura = float(input('Informe a altura da parede para calcular o m2 '))
largura = float(input('Informe a largura da parede para calcular o m2 '))
m2 = altura * largura
print('Com altura {} e largura {}, o m2 total da parede é {}m2, com cada litro de tinta pinta dois m2, você precisará de {} litros de tinta'.format(altura, largura, m2, m2 / 2))