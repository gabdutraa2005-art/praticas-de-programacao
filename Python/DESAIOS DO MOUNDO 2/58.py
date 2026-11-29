# Vou ter que melhorar o Ex 28 do mundo 1
# Agora ele vai ter que pensar em um numero de 0 e 10, a grande diferença e que o jogador vai ter que tentar ate acertar o numero escolhido
# Logo apos vai monstrar quantas tentativas ele teve ate acertar

from random import randint
n = int(input("Qual numero eu estou pensando?"))
computador = randint(0, 10) # vai gerar os numero de 0 a 10
print(computador)
tentativa = 1 # variavel criada para ir pulando de 1 + 1 para a tentativo
while n != computador: # != az com os dois números e no que ele responde
        print('Errou tente de novo.')
        n = int(input("Qual numero eu estou pensando?"))
        tentativa = tentativa + 1 # aqui funciona a variavel de linha 9
else:
    print('Você acertou')
    print ('Teve que fazer {} tentativas'.format(tentativa))