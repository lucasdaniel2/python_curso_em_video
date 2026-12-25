#Um professor quer sortear um dos seus quatro alunos para apagar o quadro.Faça um programa que
#ajude ele, lendo o nome deles e escrevendo o nome do escolhido

from random import choice

aluno1_nome = input('Digite o nome do aluno 1: ')
aluno2_nome = input('Digite o nome do aluno 2: ')
aluno3_nome = input('Digite o nome do aluno 3: ')
aluno4_nome = input('Digite o nome do aluno 4: ')
lista = [aluno1_nome, aluno2_nome, aluno3_nome, aluno4_nome]
escolhido = choice(lista)
print('O aluno sorteado para apagar o quadro na lousa é o(a) {} !'.format(escolhido))
