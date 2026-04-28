#styles que funcionam melhor para python: 0 = nenhum; 1 = bold(negrito; 4 = underline(sublinhado); 7 = negative(inverte configurações de letra e fundo)
#text altera a cor do texto, 30 branco;31 vermelho;32 verde; 33 amarelo; 34 azul; 35 magenta; 36 ciano; 37 cinza (existem bibliotecas com mais)
#background são as mesmas cores, mas começando com 40 branco, 41 vermelho, 42 verde, 43 amarelo, 44 azul, 45 magenta, 46 ciano, 47 cinza
print('\33[1;30;41mOlá, mundo!\33[m')
print('\33[4;32;44mBem-vindo, {}\33[m')
print('\33[7;33;42mTudo bem?\33[m')
cores = {'limpa':'\33[m',
         'azul':'\33[34m',
         'amarelo':'\33[33m',
         'pretoebranco':'\33[7;30m',
         'vermelhoepreto':'\33[31;40m'}
nome = 'Giovane'
print('Olá, muito \33[31;40mprazer\33[m em te conhecer \33[32m{}\33[m'.format(nome))
print('Olá, muito {}prazer{} em te conhecer {}{}{}{} '.format('\33[31;40m', cores['limpa'], cores['limpa'], nome, cores['pretoebranco'], cores['limpa']))