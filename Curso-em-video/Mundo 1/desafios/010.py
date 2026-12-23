#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira
#e mostre quantos Dólares ela pode comprar
#Considere US$1,00 = R$5,56 (cotação do dia 22/12/26)

dinheiro_real = float(input('Quando de dinheiro você tem na sua carteira? R$'))
dolar = dinheiro_real / 5.56
euro = dinheiro_real / 6.06
iene = dinheiro_real / 0.035
print('Total em  R$: {:.2f}'.format(dinheiro_real))
print('Total em US$: {:.2f}'.format(dolar))
print('Total em \u20ac: {:.2f}'.format(euro))
print('Total em \u00a5: {:.2f}'.format(iene))
