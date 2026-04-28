n1 = float(input('Informe a primeira nota do aluno '))
n2 = float(input('Informe a segunda nota do aluno '))
n3 = float(input('Informe a terceira nota do aluno '))
print('A média das três notas do aluno é {:.1f}'.format((n1+n2+n3)/3))

if((n1+n2+n3)/3 >= 7):
    print('O aluno passou acima da média')
else:
    print('O aluno reprovou')