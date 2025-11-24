# Programa 6-7 do Chapman.
# Programador: Ian Evanovich Vogado
#
# Um programa para ler um conjunto de dados do dispositivo de entrada padrão, encontrar o maior e o 
# menor valor e imprime os valores com os valores maiores e menores rotulados. 

# Objetivo: Para encontrar os maiores e menores valores em um conjunto de dados,
# e para imprimir o conjunto de dados com o maior e o menor valores rotulados. 

# Quantidade máxima de valores que podem ser inseridos.
max_size = 10

valuelist = []

# Variáveis.
maior = 0
menor = 0

# Get number of values in data set.
nvals = int(input("Digite o número de valores que serão inseridos: "))

# Is the number <= max_size?
if (nvals <= max_size) :
    # Get input values.
    for c in range (0, nvals):
        valuelist.append(int(input('digite um valor {c}: ')))
        if c == 0:
            maior = menor = valuelist[c]
        else: 
            if valuelist[c] > maior :
                maior = valuelist[c]
            if valuelist[c] < menor :
                menor = valuelist[c]
    
    # Write out list.
    print ('-' * 90)
    print(f'Você digitou os valores {valuelist}')
    # Find the largest value.
    print(f'O maior valor digitado foi {maior} nas posições ', end='')  
    for i, v in enumerate(valuelist):
        if v == maior:
            print(f'{i}. ', end='')
    print()
    # Find the smallest value.
    print(f'O menor valor digitado foi {menor} nas posições ', end='')
    for i, v in enumerate(valuelist):
        if v == menor:
            print(f'{i}. ', end='')
    print()
 
# nvals > max_size. Tell user and quit.
else :
    nvals > max_size
    print('Há valores demais, insira um menor número de dados')
