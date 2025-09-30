cod = int(input('Informe o código da peça: '))
valor = float(input('Informe o valor: '))
qtdd = int(input('Informe a quantidade: '))

total = valor * qtdd
print(' ')
print(f'{cod} - R$ {total:.2f} reais.')
