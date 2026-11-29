# usar o wilhe no ex 51 melhorado

a1 = int(input('Qual é o seu primeiro termo?'))
razao = int(input('Qual é a sua razão?'))
termo = a1
cont = 1
total = 0
mais = 10
while mais != 0:
    total = total +  mais
    while cont <= total:
        print('{}->'.format(termo), end='')
        termo += razao
        cont += 1
    print('Pausa')
    mais = int(input('Quantos termos novos?'))
print('Tentativas {}'.format(total))

