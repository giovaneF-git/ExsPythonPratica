import random
numSorteio = (random.randint(1,5))
numEscolhido = int(input('Informe um número de 1 a 5, se você acertar o número sorteado, ganhará um prêmio! \n'))
if numEscolhido >= 6:
    print('O número precisa ser entre 1 e 5 ')
elif numEscolhido == numSorteio:
    print('Parabéns, você acertou o número do sorteio! {}'.format(numSorteio))
else:
    print('Você não acertou o número, o número sorteado foi {}'.format(numSorteio))