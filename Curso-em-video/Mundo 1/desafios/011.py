#Faça um programa que leia a largura e a altura de uma parede em metros
#,calcule a sua área e a quantidade de tinta necessária para pintá-la,
#sabendo que cada litro de tinta, pinta uma área de 2 m2

l = float(input('Qual é a largura da parede:'))
a = float(input('Qual é a altura da parede: '))
area = l * a
rendimento_litros = area / 2
print('A área da parede é de {} m2'.format(area))
print('A quantidade necessaria de tinta  para pintá-la é {} litros'.format(rendimento_litros))
