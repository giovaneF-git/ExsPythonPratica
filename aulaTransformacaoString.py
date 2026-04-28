frase = 'Curso em Video Python'
print(frase[9:21])
print(frase[9:21:2])
print(len(frase))
print(frase.count('a'))
print(frase.find('Python'))
print('Curso' in frase)
frase = frase.replace('Python', 'Android')
print(frase)
print(frase.lower().find('android'))
print(frase.upper())
print(frase.lower())
frase.capitalize() #torna somente a primeira letra da string em maiúsculo
frase.title() #torna cada primeira letra, de cada palavra, em maiúsculo
frase.strip() #remove todos os espaços antes da primeira palavra e depois da última palavra
frase.rstrip() #remove os espaços depois da última palavra
frase.lstrip() #remove todos os espaços antes da primeira palavra
frase.split() #cria uma divisão nos espaços entre as palavras, gerando uma lista com todas as palavras
print('a'.join(frase)) #junta as palavras com o caractere que vier antes do .join
dividido = frase.split()
print(dividido[0]) #o segundo colchete, mostra o caractere na posição, dentro da palavra da lista
print(dividido[1][1])

