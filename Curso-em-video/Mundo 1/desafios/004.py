#Faça um programa que leia algo pelo teclado e mostre na tela
#o seu tipo primitivo e todas as informações possíves sobre ele

box = (input('Digite algo:'))
print('O tipo primitivo desse valor é'.format(type(box)))
print('Só tem espaços? {}'.format(box.isspace()))
print('É um número? {}'.format(box.isnumeric()))
print('É alfabético? {}'.format(box.isalpha()))
print('É alfanumérico {}'.format(box.isalnum()))
print('Está em maiúsculas? {}'.format(box.islower()))
print('Está em minúsculas? {}'.format(box.isupper()))
print('Está capitalizada? {}'.format(box.istitle()))
