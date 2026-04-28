carteira = float(input("Quanto você possui na carteira em reais? "))
dolar = 5.18
print('Com cada dolar valendo R${}, você pode comprar U${:.1f} com o dinheiro na sua carteira({}).'.format(dolar, carteira / dolar, carteira ))