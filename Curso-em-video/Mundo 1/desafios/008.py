#Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros

valor = float(input('Digite o valor em metros:'))
dm = valor * 10
cm = valor * 100
mm = valor * 1000
km = valor / 1000
hm = valor / 100
dam = valor / 10
print('O valor convertido em quilômetros é {} km'.format(km))
print('O valor convertido em hectômetro e {} hm'.format(hm))
print('O valor cnvertido em decâmetro é {} dam'.format(dam))
print('O valor convertido em decímetro é {} dm'.format(dm))
print('O valor convertido em centímetros é {} cm'.format(cm))
print('O valor convertido em milimetros é {} mm'.format(mm))