#Crie um algoritmo que leia um número e mostre o seu dobro, triplo e raiz quadrada.
import raiz

n = int(input('Digite um valor:' ))
#dobro = n * 2
#triplo = n * 3
#raiz_quadrada = n ** (1/2)
#(n**(1/2) - uma das maneiras de fazer raiz quadrada
print('O dobro do número {} é {}. \nSeu triplo é {}. \nSua raiz quadrada é {:.2f}'.format(n, (n*2), (n*3), pow(n, (1/2))))