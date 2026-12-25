#Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um
#triângulo retângulo, calcule e mostre o comprimento da hipotenusa.


# Meio matematico importanto só algumas funções da biblioteca math
'''from math import sqrt,pow

cateto_oposto = float(input('Digite o comprimento do cateto oposto: '))
cateto_adjacente = float(input('Digite o comprimento do cateto adjacente: '))
hipotenusa = sqrt(pow(cateto_oposto,2) + pow(cateto_adjacente,2))
print('O comprimento da hipotenusa é de {:.2f}'.format(hipotenusa))'''


#Importanto diretamente do math o calculo direto da hipotenusa

from  math import hypot
cateto_oposto = float(input('Digite o comprimento do cateto oposto: '))
cateto_adjacente = float(input('Digite o comprimento do cateto adjacente: '))
hipotenusa = hypot(cateto_oposto,cateto_adjacente)
print('O comprimento da hipotenusa é igual a {:.2f}'.format(hipotenusa))