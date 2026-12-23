#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento

salario = float(input('Digite o salário do funcinário: '))
valor_atualizado= salario + (salario * 15/100)
print('O salário antigo era de R$ {:.2f} porém com o aumento de 15%, o valor reajustado do salário é de R$ {:.2f}'.format(salario, valor_atualizado))