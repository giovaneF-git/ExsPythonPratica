produto = input('Informe o produto ')
preco = float(input('informe o preço inicial do produto '))
desconto = preco - (preco * 5 / 100)
print ('O produto {} fica de R${} por R${}'.format(produto, preco, desconto))