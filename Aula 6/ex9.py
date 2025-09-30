ano = int(input('\nDigite o ano: '))

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'É bissexto')
else:
    print(f'Não é bissexto')