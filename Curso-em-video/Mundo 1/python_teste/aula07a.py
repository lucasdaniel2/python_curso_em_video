n1 = int(input('Um valor: '))
n2 = int(input('Outro valor: '))
s = n1 + n2
m = n1 * n2
d = n1/ n2
di = n1 // n2
e = n1 ** n2
r = n1 % n2
print('A soma vale {}, o produto é {} e a  divisão é {:.3f}'.format(s, m, d), end=' >>> ') #:.3f numero de casas decimais
print('Divisão inteira {} e potência {}'.format(di, e))

#\n Fazer quebra de linha (evita usar varios prints
# end='' Juntar uma linha com outra sem fazer a quebra