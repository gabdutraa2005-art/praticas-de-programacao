# preciso fazer uma programa aonde a pessoa digita o sexo so que somente com M ou F.
sexo = str(input('Digite o seu Sexo:')).strip().upper()[0]
while sexo not in 'MmFf':
    sexo = str(input('Dados Invalidos')).strip().upper()[0]
print('Sexo {} resgistrado'.format(sexo))
