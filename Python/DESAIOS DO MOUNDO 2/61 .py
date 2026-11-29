# usar o wilhe no ex 51

a1 = int(input('Qual é o seu primeiro termo?'))
razao = int(input('Qual é a sua razão?'))
termo = a1
cont = 1
while cont <= 10:
    print('{}->'.format(termo), end='')
    termo += razao
    cont += 1
print('Fim')