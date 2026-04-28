print('-' * 20 + 'Calculadora de multa por excesso de velocidade' + '-' * 20)
kmPermitido = int(input('Informe o limite de velocidade da via \n'))
velocidade = int(input('Informe agora a velocidade em que seu carro estava \n'))
if velocidade > kmPermitido:
    multa = (velocidade - kmPermitido) * 14
    print('Você estava com a velocidade acima da permitida pra via, sua multa será R${}'.format(multa))
else:
    print('Você estava dentro da velocidade permitida da via, não será necessário pagar multa!')