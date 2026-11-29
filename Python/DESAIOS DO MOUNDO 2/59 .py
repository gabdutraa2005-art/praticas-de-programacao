## fazer um programa que leia dois valores e montre um mene na tela
## somar, multiplicar, maior, novos numeros, sair do programa

n1 = int(input("Digite um numero:"))
n2 = int(input("Digite outro numero:"))
itens = ('Somar', 'Multiplicar', "Maior" 'Novo', 'Sair')
print("1- Somar")
print ('2- Multiplicar')
print ('3 - maior')
print ('4 - novos numeros')
print ('5 sair do programa')
escolha = int(input('Digite somente a opção escolhida:'))
while escolha != 5:
    if escolha == 1:
        soma = n1 + n2
        print('A sua soma foi de {}'.format(soma))
        escolha =  int(input('Digite somente a opção escolhida:'))
    elif escolha == 2:
        multiplicar = n1 * n2
        print('A sua multiplicação foi {}'.format(multiplicar))
        escolha =  int(input('Digite somente a opção escolhida:'))
    elif escolha == 3:
        if n1 >= n2:
            maior = n1
        else:
            maior = n2
        print('O maior é {}'.format(maior))
        escolha =  int(input('Digite somente a opção escolhida:'))
    elif escolha == 4:
        n1 = int(input("Digite um numero:"))
        n2 = int(input("Digite outro numero:"))
        escolha =  int(input('Digite somente a opção escolhida:'))
else:
    print('Saindo..')
