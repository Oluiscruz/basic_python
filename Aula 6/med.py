n1 = float(input('Digite sua primeira nota: '))
n2 = float(input('Digite sua segunda nota: '))
n3 = float(input('Digite sua terceira nota: '))
n4 = float(input('Digite sua quarta nota: '))
med = (n1 + n2 + n3 + n4) / 4
if med >= 6:
    print(f'\nAluno aprovado com {med} pontos')
elif med >=4 and med <=5:
    print(f'\nAluno está de recuperação com {round(med)} pontos')
else:
    print(f'\nAluno reprovado com {med} pontos')