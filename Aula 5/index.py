import time
inicio = time.time()

x = 1000000
for i in range(1, x + 1):
    print(f'{i}\n')

fim = time.time()
tempo = fim - inicio
print(f'Tempo: {tempo:.2f} segundos')
