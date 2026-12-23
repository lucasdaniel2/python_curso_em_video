#Faça um programa que leia um número inteiro e mostre na tela o seu sucessor e seu antecessor

n = int(input('Digite um valor: '))
#sucessor = n + 1
#antecessor = n - 1
print('O sucessor de {} é {} e seu antecessor é {}'.format(n, (n+1), (n-1)))

#Outro modo de fazer é realziar o calculo direto no format entre parenteses - economiza memoria
#Porém se for usar os valores do antecessor e sucessor é preciso guardar em uma variavél