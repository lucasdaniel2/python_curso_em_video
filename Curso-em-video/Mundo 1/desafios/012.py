#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto

#10*5/100

preco = float(input('Digite o valor do produto que você gostaria de verificar R$'))
novo = preco - (preco * 5 / 100)
print('O valor do produto é de R$ {:.2f} porém com 5% de desconto o valor reajustado é de R$ {:.2f}'.format(preco, novo))
