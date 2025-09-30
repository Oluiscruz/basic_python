n1 = int(input(f'\ndigite uma nota: '))
n2 = int(input(f'digite outra nota: '))
med = (n1 + n2) / 2

if med >= 9:
    print(f'\nAluno aprovado com {med} pontos. Nota A!')
elif med >= 6 and med < 9:
    print(f'\nAluno aprovado com {med} pontos. Nota B!')
else:
    print(f'\nAluno reprovado com {med} pontos. Nota C!')