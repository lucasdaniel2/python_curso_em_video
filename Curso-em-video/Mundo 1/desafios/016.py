#Crie um programa que leia um número Real qualquer pelo teclado e mostre a sua porção inteira
#Ex:
# Digite um número: 6.127
# O número 6.127 tem a parte inteira 6.

'''from math import trunc

num = float(input('Digite um número: '))
print('O número {} tem a parte inteira {}'.format(num, trunc(num)))'''

num = float(input('Digite um valor: '))
print('O valor digitado foi {} e a sua parte inteira é {}'.format(num, int(num)))
