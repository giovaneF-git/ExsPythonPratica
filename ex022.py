from random import randint
print('Para sortear um dos alunos, digite o nome de cada um para descobrirmos quem irá limpar o quadro!')
aluno1 = input('Informe o nome do primeiro aluno ')
aluno2 = input('Informe o nome do segundo aluno ')
aluno3 = input('Informe o nome do terceiro aluno ')
aluno4 = input('Informe o nome do quarto aluno ')
aleatorio = (randint(1,4))
if aleatorio == 1:
    print('{} foi sorteado para apagar o quadro'.format(aluno1))
if aleatorio == 2:
    print('{} foi sorteado para apagar o quadro'.format(aluno2))
if aleatorio == 3:
    print('{} foi sorteado para apagar o quadro'.format(aluno3))
if aleatorio == 4:
    print('{} foi sorteado para apagar o quadro'.format(aluno4))