# fazer um programa que leia um numero e montra o seu factorial

n = int(input('Digite um numero:'))
visor = 1
while n > 0:
    visor = visor * n
    n = n - 1
print('o seu resultado factorial foi de {}'.format(visor))

